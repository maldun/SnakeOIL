# SPDX-License-Identifier: LGPL-3.0-or-later
"""The translate command: model file in, SysML v2 text out (REQ-TRN-001 to 003).

    python -m snakeoil translate MODEL.pyio [-o OUT.sysml]

Exit code 0: no error. 1: the model has an error, nothing is written.
2: the translator itself failed (missing or unreadable file, bad call).
"""

import os
import secrets
import stat
from collections.abc import Sequence
from pathlib import Path
from typing import TextIO

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_requirements, read_source
from snakeoil.writer import write_structure

USAGE = "usage: python -m snakeoil translate MODEL.pyio [-o OUT.sysml]"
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
    """Write the data in one step: a failure leaves an existing file as it is.

    The data goes into a new file beside the output, which then replaces it. A link
    stays a link and the file keeps its mode. A device or pipe is written into.
    """
    if output.exists() and not output.is_file():
        output.write_bytes(data)
        return
    target = output.resolve()
    mode = stat.S_IMODE(target.stat().st_mode) if target.exists() else None
    if mode is not None and not os.access(target, os.W_OK):
        raise PermissionError(f"not writable: '{output}'")
    new = target.with_name(f".snakeoil-{secrets.token_hex()}.tmp")
    try:
        # created with 0o666 less the umask, as a plain write creates a file
        with open(os.open(new, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o666), "wb") as f:
            f.write(data)
        if mode is not None:
            new.chmod(mode)
        new.replace(target)
    finally:
        new.unlink(missing_ok=True)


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


def main(argv: Sequence[str], *, stdout: TextIO, stderr: TextIO) -> int:
    """Translate one model file; problems go to stderr, the text to stdout or a file."""
    call = parse(argv)
    if call is None:
        print(USAGE, file=stderr)
        return FAILED
    path, output = call
    if not path.exists():
        print(f"model file not found: {path}", file=stderr)
        return FAILED
    if output is not None and output.exists() and output.samefile(path):
        print(f"the output is the same file as the model: {path}", file=stderr)
        return FAILED
    diagnostics = Diagnostics()
    text = read_and_write(path, diagnostics, stderr)
    if text is None:
        return FAILED
    for problem in diagnostics.problems:
        print(diagnostics.format(problem), file=stderr)
    if diagnostics.has_errors:
        return MODEL_ERROR
    try:
        data = text.encode("utf-8")
        if output is None:
            stdout.write(text)
            stdout.flush()  # a full disk or a closed pipe shows here, not at exit
        else:
            write_file(output, data)
    except (OSError, UnicodeError) as error:
        print(f"cannot write the output: {error}", file=stderr)
        return FAILED
    return OK
