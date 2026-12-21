# SPDX-License-Identifier: MPL-2.0
"""The translate command: model file in, SysML v2 text out (REQ-TRN-001 to 003).

    python -m snakeoil translate MODEL.pyoil [-o OUT.sysml]

Exit code 0: no error. 1: the model has an error, nothing is written.
2: the translator itself failed (missing or unreadable file, bad call).
"""

import contextlib
import os
from collections.abc import Sequence
from pathlib import Path
from typing import TextIO

from snakeoil.constants import USAGE
from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_requirements, read_source
from snakeoil.writer import write_structure

OK, MODEL_ERROR, FAILED = 0, 1, 2


def parse(argv: Sequence[str]) -> tuple[Path, Path | None] | None:
    """The model path and the optional output path; None for a bad call."""
    arguments = list(argv)
    output: Path | None = None
    if "-o" in arguments:
        index = arguments.index("-o")
        if index + 1 >= len(arguments):
            return None
        output = Path(arguments[index + 1])
        del arguments[index : index + 2]
    if len(arguments) != 1:
        return None
    return Path(arguments[0]), output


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


def read_and_write(path: Path, diagnostics: Diagnostics, stderr: TextIO) -> str | None:
    """The SysML text of the model, or None after a message when it cannot be read."""
    try:
        source = path.read_text(encoding="utf-8-sig")
        model = read_source(source, str(path), diagnostics)
        requirements = read_requirements(source, str(path), model, diagnostics)
        if diagnostics.has_errors:
            return ""
        return write_structure(model, diagnostics, requirements, str(path))
    except UnicodeDecodeError as error:
        reason = f"the file is not valid UTF-8 ({error.reason})"
    except (RecursionError, MemoryError):
        reason = "the model is too large or too deeply nested"
    except OSError as error:
        reason = str(error)
    print(f"cannot read {path}: {reason}", file=stderr)
    return None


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


def main(argv: Sequence[str], *, stdout: TextIO, stderr: TextIO) -> int:
    """Translate one model file; problems go to stderr, the text to stdout or a file."""
    call = parse(argv)
    if call is None:
        print(USAGE, file=stderr)
        return FAILED
    path, output = call
    if not usable(path, output, stderr):
        return FAILED
    diagnostics = Diagnostics()
    text = read_and_write(path, diagnostics, stderr)
    if text is None:
        return FAILED
    for problem in diagnostics.problems:
        print(diagnostics.format(problem), file=stderr)
    if diagnostics.has_errors:
        return MODEL_ERROR
    return OK if emit(text, output, stdout, stderr) else FAILED
