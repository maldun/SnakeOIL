# SPDX-License-Identifier: MPL-2.0
"""The overlay command: run a model, write `<name>.pure.pyoil` beside it.

Exit code 0: written, or the model is plain already. 1: refused, nothing is written.
2: bad call or a file that cannot be read or written.

The plain model is written only if the core accepts it.
"""

from collections.abc import Sequence
from dataclasses import replace
from pathlib import Path
from typing import TextIO

from snakeoil.constants import SUFFIX
from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model_set import ImportProblem, ImportStopped, ModelSet, UnreadableFile
from snakeoil.overlay.constants import HEADER_START, USAGE
from snakeoil.overlay.plain import Plain, plain_model
from snakeoil.overlay.problems import Refused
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
    for line in dict.fromkeys(diagnostics.format(p) for p in shown):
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
    as_written = Plain(text, list(range(1, text.count("\n") + 2)), changed=False)
    if not check(as_written, path, path, stderr):
        print("nothing was written", file=stderr)
        return MODEL_ERROR
    print(f"{path} is plain already: translate it as it is", file=stderr)
    return OK


def _usable(argv: Sequence[str]) -> Path | None:
    if len(argv) != 1:
        return None
    path = Path(argv[0]).resolve()
    plain = path.name.endswith(f"{PURE}{SUFFIX}")
    return path if path.suffix == SUFFIX and not plain else None


def main(argv: Sequence[str], *, stderr: TextIO) -> int:
    path = _usable(argv)
    if path is None:
        print(USAGE, file=stderr)
        return FAILED
    target = path.with_name(f"{path.stem}{PURE}{SUFFIX}")
    try:
        plain = make(path, path.read_text(encoding="utf-8-sig"))
        if not plain.changed:
            return _plain_already(path, stderr)
        return _write(plain, path, target, stderr)
    except Refused as refusal:
        print(f"{refusal}\nnothing was written", file=stderr)
        return MODEL_ERROR
    except (OSError, UnicodeError) as error:
        print(f"cannot read or write: {error}", file=stderr)
    except (RecursionError, MemoryError):
        print(f"{path}: the model is too large or too deeply nested", file=stderr)
    except (ImportProblem, UnreadableFile) as error:
        print(f"cannot read the model set: {error}", file=stderr)
    return FAILED
