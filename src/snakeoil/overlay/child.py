# SPDX-License-Identifier: MPL-2.0
"""The part of the overlay that runs inside the box: it runs the model.

    python -m snakeoil.overlay.child RESULT_FD MODE SEED RULES MODEL.pyoil

It writes nothing but its messages and, to the file number RESULT_FD, the text of the
plain model. The process outside does not trust that text.
"""

import json
import pdb  # noqa: T100 - behind --pdb and breakpoint() (maldun)
import random
import sys
from collections.abc import Sequence
from pathlib import Path
from types import TracebackType

from snakeoil.overlay.constants import DEBUG, SEEDED, STRICT
from snakeoil.overlay.guard import Guard
from snakeoil.overlay.plain import Plain, plain_model
from snakeoil.overlay.problems import ModelCodeError, OverlayError, report
from snakeoil.overlay.run import Run, new_name, parse, run_steps, running
from snakeoil.translate import FAILED, MODEL_ERROR, OK


def make(path: Path, guard: Guard) -> Plain:
    """Run the model, watched, and give its plain model."""
    source = path.read_text(encoding="utf-8-sig")
    with guard.watching():
        tree = parse(path, source)
        with running(path, new_name()) as namespace:
            run = Run(path, source, tree, namespace)
            run_steps(run)
            return plain_model(run)


def _inside(error: OverlayError) -> TracebackType | None:
    """The traceback for the debugger, from the first frame in the model's folder.

    A failure of the model keeps its frames below, also those of libraries; a refusal
    keeps only the frames of the model, not those of the overlay.
    """
    failed = isinstance(error, ModelCodeError)
    source = error.__cause__ if failed else error
    step = source.__traceback__ if source else None
    folder = Path(error.file).parent
    frames: list[TracebackType] = []
    while step:
        own = Path(step.tb_frame.f_code.co_filename).parent == folder
        if own or (failed and frames):
            frames.append(step)
        step = step.tb_next
    chain: TracebackType | None = None
    for frame in reversed(frames):
        chain = TracebackType(chain, frame.tb_frame, frame.tb_lasti, frame.tb_lineno)
    return chain


def _debugger() -> pdb.Pdb:
    return pdb.Pdb(readrc=False, nosigint=True)


def at_breakpoint() -> None:
    """What `breakpoint()` in a model calls (PYTHONBREAKPOINT of the box)."""
    _debugger().set_trace(sys._getframe(1))


def _refused(error: OverlayError, debug: bool) -> None:
    print(report(error), file=sys.stderr)
    if not debug:
        return
    frames = _inside(error)
    if frames is None:
        print("--pdb: no model code was running at this error", file=sys.stderr)
        return
    debugger = _debugger()
    debugger.reset()
    debugger.interaction(None, frames)


def _result(path: Path, mode: str, seed: str, rules: str) -> dict[str, object]:
    words = rules.split(",")
    guard = Guard(str(path.parent), path.name, STRICT in words, SEEDED in words)
    random.seed(int(seed))
    try:
        plain = make(path, guard)
    except OverlayError as error:
        _refused(error, mode == DEBUG)
        return {"status": MODEL_ERROR}
    except (OSError, UnicodeError) as error:
        print(f"cannot read: {error}", file=sys.stderr)
    except (RecursionError, MemoryError):
        print(f"{path}: the model is too large or too deeply nested", file=sys.stderr)
    else:
        return {
            "status": OK,
            "text": plain.text,
            "origins": plain.origins,
            "changed": plain.changed,
            "warnings": plain.warnings,
            "inputs": list(guard.inputs),
            "used": sorted(guard.used),
        }
    return {"status": FAILED}


def main(argv: Sequence[str]) -> None:
    number, mode, seed, rules, model = argv
    with open(int(number), "w", encoding="utf-8") as channel:
        json.dump(_result(Path(model), mode, seed, rules), channel)


if __name__ == "__main__":
    main(sys.argv[1:])
