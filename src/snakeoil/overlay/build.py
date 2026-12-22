# SPDX-License-Identifier: MPL-2.0
"""The overlay command: run a model, write `<name>.pure.pyoil` beside it.

Exit code 0: written, or the model is plain already. 1: refused, nothing is written.
2: bad call or a file that cannot be read or written.

The plain model is written only if the core accepts it.
"""

import pdb  # noqa: T100 - the debugger behind --pdb (approved by maldun, 2026-12-22)
from collections.abc import Callable, Sequence
from dataclasses import replace
from pathlib import Path
from types import TracebackType
from typing import TextIO

from snakeoil.constants import SUFFIX
from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model_set import ImportProblem, ImportStopped, ModelSet, UnreadableFile
from snakeoil.overlay.constants import HEADER_START, USAGE
from snakeoil.overlay.plain import Plain, plain_model
from snakeoil.overlay.problems import (
    ModelCodeError,
    OverlayError,
    PlainModelError,
    report,
)
from snakeoil.overlay.run import Run, new_name, parse, run_steps, running
from snakeoil.support.constants import PURE
from snakeoil.translate import FAILED, MODEL_ERROR, OK, read_file, write_file
from snakeoil.writer import write_structure


class _Unwritten(ModelSet):
    """The set in which one file is a text that is not written yet."""

    def __init__(self, target: Path, text: str, diagnostics: Diagnostics) -> None:
        super().__init__(target.parent, read_file, diagnostics)
        self.target, self.text = target, text

    def source(self, path: Path) -> str:
        return self.text if path == self.target else super().source(path)


def _in_the_model(problem: Problem, plain: Plain, path: Path, target: Path) -> Problem:
    """The problem at the place in the model that the programmer wrote (FR-13)."""
    if problem.file != str(target):
        return problem
    index = min(max(problem.line, 1), len(plain.origins)) - 1
    return replace(problem, file=str(path), line=plain.origins[index], column=1)


def _told(diagnostics: Diagnostics, problem: Problem) -> str:
    """An error as an exception of the overlay, a warning as the core writes it."""
    if problem.kind != "error":
        return diagnostics.format(problem)
    error = PlainModelError(problem.file, problem.line, problem.message)
    return report(error)


def check(plain: Plain, path: Path, target: Path, stderr: TextIO) -> bool:
    """The core accepts the plain model; its problems are told at the model."""
    diagnostics = Diagnostics()
    files = _Unwritten(target, plain.text, diagnostics)
    try:
        loaded = files.load(target)
        if loaded is not None:
            write_structure(loaded.model, diagnostics, loaded.requirements, str(target))
    except ImportProblem as stop:
        diagnostics.report(stop.problem)
    except ImportStopped as stop:
        print(f"stopped at an error in an imported file{stop.chain}", file=stderr)
    shown = [_in_the_model(p, plain, path, target) for p in diagnostics.problems]
    # one rule of the model can stand in many built classes: say each thing once
    for line in dict.fromkeys(_told(diagnostics, p) for p in shown):
        print(line, file=stderr)
    return not diagnostics.has_errors


def make(path: Path, source: str) -> Plain:
    """Run the model and give its plain model."""
    tree = parse(path, source)
    with running(path, new_name()) as namespace:
        run = Run(path, source, tree, namespace)
        run_steps(run)
        return plain_model(run)


def _own(target: Path) -> bool:
    """The target may be written: it is new or the overlay made it."""
    if not target.exists():
        return True
    return target.read_text(encoding="utf-8-sig").startswith(HEADER_START)


def _write(plain: Plain, path: Path, target: Path, stderr: TextIO) -> int:
    if not _own(target):
        print(
            f"{target} was not made by the overlay: it is not overwritten", file=stderr
        )
        return MODEL_ERROR
    if not check(plain, path, target, stderr):
        print("nothing was written", file=stderr)
        return MODEL_ERROR
    write_file(target, plain.text.encode("utf-8"))
    print(f"wrote {target}", file=stderr)
    return OK


def _plain_already(path: Path, stderr: TextIO) -> int:
    """Nothing to write; said only if the core accepts the model as it is."""
    text = path.read_text(encoding="utf-8-sig")
    lines = list(range(1, text.count("\n") + 2))
    as_written = Plain(text, lines, changed=False, warnings=[])
    if not check(as_written, path, path, stderr):
        print("nothing was written", file=stderr)
        return MODEL_ERROR
    print(f"{path} is plain already: translate it as it is", file=stderr)
    return OK


def _arguments(argv: Sequence[str]) -> tuple[Path, bool] | None:
    """The model and whether to debug; None for a bad call."""
    names = [a for a in argv if a != "--pdb"]
    if len(names) != 1:
        return None
    path = Path(names[0]).resolve()
    plain = path.name.endswith(f"{PURE}{SUFFIX}")
    if path.suffix != SUFFIX or plain:
        return None
    return path, len(names) != len(argv)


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


def _refused(
    error: OverlayError,
    debug: bool,
    post_mortem: Callable[[TracebackType], None],
    stderr: TextIO,
) -> int:
    print(f"{report(error)}\nnothing was written", file=stderr)
    if debug:
        frames = _inside(error)
        if frames is None:
            print("--pdb: no model code was running at this error", file=stderr)
        else:
            stderr.flush()
            post_mortem(frames)
    return MODEL_ERROR


def _process(path: Path, stderr: TextIO) -> int:
    plain = make(path, path.read_text(encoding="utf-8-sig"))
    for line, warning in plain.warnings:
        print(f"{path}:{line}: warning: {warning}", file=stderr)
    if not plain.changed:
        return _plain_already(path, stderr)
    target = path.with_name(f"{path.stem}{PURE}{SUFFIX}")
    return _write(plain, path, target, stderr)


def main(
    argv: Sequence[str],
    *,
    stderr: TextIO,
    post_mortem: Callable[[TracebackType], None] = pdb.post_mortem,
) -> int:
    arguments = _arguments(argv)
    if arguments is None:
        print(USAGE, file=stderr)
        return FAILED
    path, debug = arguments
    try:
        return _process(path, stderr)
    except OverlayError as error:
        return _refused(error, debug, post_mortem, stderr)
    except (OSError, UnicodeError) as error:
        print(f"cannot read or write: {error}", file=stderr)
    except (RecursionError, MemoryError):
        print(f"{path}: the model is too large or too deeply nested", file=stderr)
    except (ImportProblem, UnreadableFile) as error:
        print(f"cannot read the model set: {error}", file=stderr)
    return FAILED
