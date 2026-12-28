# SPDX-License-Identifier: MPL-2.0
"""The translate command: model file in, SysML v2 text out (REQ-TRN-001 to 003).

A model that imports other files of its folder gives one result per file (FR-14): the
results of the imported files go next to the output file, as `<module>.sysml`. Without
`-o` only the result of the named file is printed.

    python -m snakeoil translate MODEL.pyoil [-o OUT.sysml]
        [--max-parts N] [--recursion-limit N]

The two limits can also stand in the file, as `limits(...)`; the option goes first (A-78).

Exit code 0: no error. 1: the model has an error, nothing is written.
2: the translator itself failed (missing or unreadable file, bad call).
"""

import contextlib
import os
import sys
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import TextIO

from snakeoil.constants import HIGHEST_LIMIT, MAX_PARTS, USAGE
from snakeoil.diagnostics import Diagnostics
from snakeoil.file_limits import Limits, allowed, recursion_limit_kept
from snakeoil.model import RequirementModel, StructureModel
from snakeoil.model_set import (
    ImportProblem,
    ImportStopped,
    ModelFile,
    ModelSet,
    UnreadableFile,
)
from snakeoil.reader import read_requirements, read_source
from snakeoil.support.imports import ParsedFile
from snakeoil.support.source import module_name
from snakeoil.support.stamp import notes
from snakeoil.writer import write_structure

OK, MODEL_ERROR, FAILED = 0, 1, 2


@dataclass(frozen=True)
class Call:
    """What the command line says."""

    path: Path
    output: Path | None
    limits: Limits


class _BadCall(Exception):
    pass


def _take(arguments: list[str], option: str) -> str | None:
    """Take an option and its value out of the arguments; None if it is not there."""
    if option not in arguments:
        return None
    index = arguments.index(option)
    if index + 1 >= len(arguments):
        raise _BadCall
    value = arguments[index + 1]
    del arguments[index : index + 2]
    return value


def _take_limit(arguments: list[str], option: str, name: str) -> int | None:
    """Take a limit; a _BadCall if it is given twice or is not allowed (REQ-TRN-013)."""
    text = _take(arguments, option)
    if text is None:
        return None
    short = len(text) <= len(str(HIGHEST_LIMIT))
    whole = short and text.isascii() and text.isdigit()
    if not whole or not allowed(name, int(text)) or option in arguments:
        raise _BadCall
    return int(text)


def parse(argv: Sequence[str]) -> Call | None:
    """The call; None for a bad one."""
    arguments = list(argv)
    try:
        output = _take(arguments, "-o")
        limits = Limits(
            _take_limit(arguments, "--max-parts", "max_parts"),
            _take_limit(arguments, "--recursion-limit", "recursion"),
        )
    except _BadCall:
        return None
    if len(arguments) != 1:
        return None
    return Call(
        Path(arguments[0]), Path(output) if output is not None else None, limits
    )


def write_file(output: Path, data: bytes) -> None:
    """Write the data into the output; a failed write puts the old content back.

    The output is written into, never replaced, so it keeps its owner, group, mode,
    access lists and links. A process that is killed while writing can still leave a
    part of the text.
    """
    existed = output.exists()
    old = None
    if output.is_file():
        with contextlib.suppress(OSError):  # a file that may be written, but not read
            old = output.read_bytes()
    try:
        output.write_bytes(data)
    except OSError as error:
        if not existed and output.is_file():
            os.unlink(os.path.realpath(output))  # the part of a new file
        elif old is not None and not _put_back(output, old):
            message = f"{error}; the old content could not be put back"
            raise OSError(message) from error
        raise


def _put_back(output: Path, old: bytes) -> bool:
    """True if the file holds its old content again."""
    try:
        if output.read_bytes() != old:
            output.write_bytes(old)
    except OSError:
        return False
    return True


def read_file(
    source: str,
    file: str,
    parsed: ParsedFile | None,
    diagnostics: Diagnostics,
    max_parts: int = MAX_PARTS,
) -> tuple[StructureModel, RequirementModel]:
    """Read one file of the set: its structure, then its requirements."""
    model = read_source(source, file, diagnostics, parsed=parsed, max_parts=max_parts)
    requirements = read_requirements(
        source, file, model, diagnostics, parsed=parsed, max_parts=max_parts
    )
    return model, requirements


def load(
    path: Path, diagnostics: Diagnostics, stderr: TextIO, limits: Limits
) -> list[ModelFile]:
    """The file after the files it imports; empty after an error in the diagnostics."""
    files = ModelSet(path.parent, read_file, diagnostics, limits)
    try:
        files.load(path)
    except ImportProblem as stop:
        diagnostics.report(stop.problem)
    except ImportStopped as stop:
        print(f"stopped at an error in an imported file{stop.chain}", file=stderr)
    except RecursionError:
        # a file that was not read stays the last step
        raise _too_deep(files.steps[-1].path, path, files.chain()) from None
    say_notes([f.path for f in files.files.values()] or [path], stderr)
    return [] if diagnostics.has_errors else list(files.files.values())


def say_notes(paths: list[Path], stderr: TextIO) -> None:
    """Warn about a plain model that is outdated or was edited (rules 5 and 6)."""
    for path in paths:
        for note in notes(path):
            print(f"{path}: warning: {note}", file=stderr)


def _too_deep(file: Path, named: Path, chain: str) -> UnreadableFile:
    """The recursion limit was reached in `file` while `named` was translated.

    `chain` tells who imports the file; "" for the named one.
    Requirements: REQ-TRN-011, REQ-IMP-015
    """
    reason = (
        f"it{chain} is nested too deeply for the recursion limit of Python "
        f"({sys.getrecursionlimit()}); change the limit with --recursion-limit N "
        "or limits(recursion=N)"
    )
    if file != named:
        reason += f" in {named}"  # only the limit of the translated file counts
    return UnreadableFile(file, reason, "")


def _write(
    file: ModelFile, diagnostics: Diagnostics, named: Path, stderr: TextIO
) -> str:
    """The SysML text of one file of the set that `named` begins.

    The writer finds errors of its own; for an imported file the message says who
    imports it (REQ-IMP-015).
    """
    before = len(diagnostics.problems)
    try:
        text = write_structure(
            file.model, diagnostics, file.requirements, str(file.path)
        )
    except RecursionError:
        raise _too_deep(file.path, named, file.chain) from None
    found = diagnostics.problems[before:]
    if file.chain and any(problem.kind == "error" for problem in found):
        print(f"error in the imported file {file.path}{file.chain}", file=stderr)
    return text


def read_and_write_set(
    path: Path,
    diagnostics: Diagnostics,
    stderr: TextIO,
    limits: Limits | None = None,
) -> list[tuple[ModelFile, str]] | None:
    """The SysML text of each file, the named one last; None after a message when a
    file cannot be read. The recursion limit of Python is the old one afterwards."""
    with recursion_limit_kept():
        return _read_and_write_set(path, diagnostics, stderr, limits or Limits())


def _read_and_write_set(
    path: Path, diagnostics: Diagnostics, stderr: TextIO, limits: Limits
) -> list[tuple[ModelFile, str]] | None:
    try:
        if limits.recursion:
            sys.setrecursionlimit(limits.recursion)
        return [
            (f, _write(f, diagnostics, path, stderr))
            for f in load(path, diagnostics, stderr, limits)
        ]
    except UnreadableFile as error:
        print(f"cannot read {error.path}: {error.reason}{error.chain}", file=stderr)
    except MemoryError:
        print(f"cannot read {path}: it is too large for the memory", file=stderr)
    return None


def read_and_write(path: Path, diagnostics: Diagnostics, stderr: TextIO) -> str | None:
    """The SysML text of the named file alone, "" after an error in the model."""
    results = read_and_write_set(path, diagnostics, stderr)
    if results is None:
        return None
    return results[-1][1] if results else ""


def usable(path: Path, output: Path | None, stderr: TextIO) -> bool:
    """The model file exists and is not the file the output would overwrite."""
    if not path.exists():
        print(f"model file not found: {path}", file=stderr)
        return False
    if output is not None and output.exists() and output.samefile(path):
        print(f"the output is the same file as the model: {path}", file=stderr)
        return False
    return True


def emit(text: str, output: Path | None, stdout: TextIO, stderr: TextIO) -> bool:
    """Write the text to the standard output or to a file; False after a message."""
    try:
        data = text.encode("utf-8")
        if output is None:
            stdout.write(text)
            stdout.flush()  # a full disk or a closed pipe shows here, not at exit
        else:
            write_file(output, data)
    except (OSError, UnicodeError) as error:
        print(f"cannot write the output: {error}", file=stderr)
        return False
    return True


def targets(
    results: list[tuple[ModelFile, str]], output: Path | None, stderr: TextIO
) -> list[tuple[Path | None, str]] | None:
    """Where each result goes, the named file last; None after a message."""
    *imported, (_, text) = results
    if output is None:
        if imported:
            names = ", ".join(str(f.path) for f, _ in imported)
            message = f"only the result of the named file is shown; use -o to write those of {names} too"
            print(message, file=stderr)
        return [(None, text)]
    places: list[tuple[Path | None, str]] = [
        (output.parent / f"{module_name(str(f.path))}.sysml", t) for f, t in imported
    ]
    if output in [place for place, _ in places]:
        message = f"the output {output} is also the result of an imported file"
        print(message, file=stderr)
        return None
    if not all(usable(f.path, output, stderr) for f, _ in imported):
        return None
    return [*places, (output, text)]


def emit_all(
    results: list[tuple[ModelFile, str]],
    output: Path | None,
    stdout: TextIO,
    stderr: TextIO,
) -> bool:
    """Write every result; the names of the files are told when there are several."""
    places = targets(results, output, stderr)
    if places is None:
        return False
    for place, text in places:
        if not emit(text, place, stdout, stderr):
            return False
        if len(places) > 1:
            print(f"wrote {place}", file=stderr)
    return True


def main(argv: Sequence[str], *, stdout: TextIO, stderr: TextIO) -> int:
    """Translate one model file; problems go to stderr, the text to stdout or a file."""
    call = parse(argv)
    if call is None:
        print(USAGE, file=stderr)
        return FAILED
    path, output = call.path, call.output
    if not usable(path, output, stderr):
        return FAILED
    diagnostics = Diagnostics()
    results = read_and_write_set(path, diagnostics, stderr, call.limits)
    if results is None:
        return FAILED
    for problem in diagnostics.problems:
        print(diagnostics.format(problem), file=stderr)
    if diagnostics.has_errors:
        return MODEL_ERROR
    return OK if emit_all(results, output, stdout, stderr) else FAILED
