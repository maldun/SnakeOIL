# SPDX-License-Identifier: MPL-2.0
"""The overlay command: run a model, write `<name>.pure.pyoil` beside it.

Exit code 0: written, or the model is plain already. 1: refused, nothing is written.
2: bad call or a file that cannot be read or written.

The plain model is written only if the core accepts it.
"""

import io
import itertools
from collections.abc import Sequence
from dataclasses import dataclass, replace
from pathlib import Path
from typing import TextIO

from snakeoil.constants import SUFFIX
from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model_set import ImportProblem, ImportStopped, ModelSet, UnreadableFile
from snakeoil.overlay import sandbox
from snakeoil.overlay.constants import DEBUG, NO_BOX, NORMAL, QUIET, USAGE
from snakeoil.overlay.plain import Plain
from snakeoil.overlay.problems import ForbiddenError, PlainModelError, report
from snakeoil.support.constants import HEADER_START, PURE
from snakeoil.support.stamp import edited, sign
from snakeoil.translate import (
    FAILED,
    MODEL_ERROR,
    OK,
    read_file,
    say_notes,
    write_file,
)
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
    say_notes([f.path for f in files.files.values() if f.path != target], stderr)
    shown = [_in_the_model(p, plain, path, target) for p in diagnostics.problems]
    # one rule of the model can stand in many built classes: say each thing once
    for line in dict.fromkeys(_told(diagnostics, p) for p in shown):
        print(line, file=stderr)
    return not diagnostics.has_errors


def _refused_to_write(target: Path) -> str | None:
    """Why the target must not be written; None if it is new or the overlay's own."""
    if target.is_symlink():
        return "is a link"
    if not target.exists():
        return None
    text = target.read_text(encoding="utf-8-sig")
    if not text.startswith(HEADER_START):
        return "was not made by the overlay"
    return edited(text) and f"cannot be replaced, {edited(text)} (delete it to go on)"


def _write(
    plain: Plain, inputs: list[str], path: Path, target: Path, stderr: TextIO
) -> int:
    reason = _refused_to_write(target)
    if reason:
        print(f"{target} {reason}: it is not overwritten", file=stderr)
        return MODEL_ERROR
    text = sign(plain.text, path.parent, inputs)
    if not check(replace(plain, text=text), path, target, stderr):
        print("nothing was written", file=stderr)
        return MODEL_ERROR
    write_file(target, text.encode("utf-8"))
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


def _lines(value: object) -> list[int] | None:
    if isinstance(value, list) and value and all(type(n) is int for n in value):
        return value
    return None


def _given(result: dict[str, object]) -> tuple[Plain, list[str]] | None:
    """The result of the box, which is not trusted; None if it cannot be used."""
    if result.get("status") != OK:
        return None
    text, origins = result.get("text"), _lines(result.get("origins"))
    changed, inputs = result.get("changed"), result.get("inputs")
    warnings = result.get("warnings")
    if not isinstance(text, str) or origins is None or not isinstance(changed, bool):
        return None
    if not isinstance(inputs, list) or not isinstance(warnings, list):
        return None
    if changed and not text.startswith(HEADER_START):
        return None
    said = [(w[0], w[1]) for w in warnings if _is_warning(w)]
    names = [n for n in inputs if isinstance(n, str) and n.isprintable()]
    return Plain(text, origins, changed, said), names


def _is_warning(value: object) -> bool:
    return (
        isinstance(value, list)
        and len(value) == 2
        and type(value[0]) is int
        and isinstance(value[1], str)
        and value[1].isprintable()
    )


@dataclass
class _Call:
    """One call of the overlay."""

    bwrap: str
    path: Path
    stderr: TextIO
    stdin: int | None

    def boxed(self, mode: str) -> tuple[int, tuple[Plain, list[str]] | None]:
        """Run the model in a box: the exit code so far and what the run gave."""
        quiet = mode == QUIET  # the second run is silent and takes no input
        out = io.StringIO() if quiet else self.stderr
        stdin = None if quiet else self.stdin
        result = sandbox.run(self.bwrap, self.path, mode, out, stdin)
        if result and result.get("status") == MODEL_ERROR:
            print("nothing was written", file=self.stderr)
            return MODEL_ERROR, None
        given = _given(result) if result else None
        if given:
            return OK, given
        self.no_result(out.getvalue() if isinstance(out, io.StringIO) else "")
        return FAILED, None

    def no_result(self, unseen: str) -> None:
        """Say so, after what a silent run had printed."""
        reason = "the run of the model gave no result: nothing was written"
        print(f"{unseen}{reason}", file=self.stderr)


def _differs(first: Plain, second: Plain, path: Path) -> str:
    """Where two runs of the same model part, at the line of the model (rule 4)."""
    pairs = itertools.zip_longest(first.text.split("\n"), second.text.split("\n"))
    index = next(i for i, (a, b) in enumerate(pairs) if a != b)
    line = first.origins[min(index, len(first.origins) - 1)]
    reason = (
        "two runs of the model gave different plain models: something in it changes "
        "from run to run, such as time, chance or the address of an object (rule 4)"
    )
    return report(ForbiddenError(str(path), line, reason))


def _process(call: _Call, debug: bool) -> int:
    code, given = call.boxed(DEBUG if debug else NORMAL)
    if given is None:
        return code
    plain, inputs = given
    path = call.path
    for line, warning in plain.warnings:
        print(f"{path}:{line}: warning: {warning}", file=call.stderr)
    if not plain.changed:
        return _plain_already(path, call.stderr)
    code, again = call.boxed(QUIET)
    if again is None:
        return code
    if again[0].text != plain.text:
        print(_differs(plain, again[0], path), file=call.stderr)
        print("nothing was written", file=call.stderr)
        return MODEL_ERROR
    target = path.with_name(f"{path.stem}{PURE}{SUFFIX}")
    return _write(plain, inputs, path, target, call.stderr)


def _number(stdin: TextIO | None) -> int | None:
    """The file number of the input, if it has one."""
    try:
        return stdin.fileno() if stdin else None
    except (OSError, ValueError):
        return None


def main(argv: Sequence[str], *, stderr: TextIO, stdin: TextIO | None = None) -> int:
    arguments = _arguments(argv)
    if arguments is None:
        print(USAGE, file=stderr)
        return FAILED
    path, debug = arguments
    bwrap = sandbox.separator()
    if bwrap is None:
        print(NO_BOX, file=stderr)
        return FAILED
    try:
        if not path.is_file():
            raise FileNotFoundError(f"no such model file: {path}")
        return _process(_Call(bwrap, path, stderr, _number(stdin)), debug)
    except (OSError, UnicodeError) as error:
        print(f"cannot read or write: {error}", file=stderr)
    except (RecursionError, MemoryError):
        print(f"{path}: the model is too large or too deeply nested", file=stderr)
    except (ImportProblem, UnreadableFile) as error:
        print(f"cannot read the model set: {error}", file=stderr)
    return FAILED
