# SPDX-License-Identifier: MPL-2.0
"""The exceptions of the overlay, shown as Python shows its own (NFR-3, FR-13).

A failure of the code of the model keeps its Python traceback. What the overlay refuses
is shown like a SyntaxError: the file, the line, its text and the reason.
"""

import linecache
import traceback
from pathlib import Path


class OverlayError(Exception):
    """The model cannot become a plain model; nothing is written."""

    def __init__(self, file: str, line: int, reason: str) -> None:
        super().__init__(f'File "{file}", line {line}: {reason}')
        self.file, self.line, self.reason = file, line, reason


class ModelCodeError(OverlayError):
    """The code of the model raised; the exception of the model is the cause."""


class RuleError(OverlayError):
    """A rule cannot be read back from the running model."""


class DefinitionError(OverlayError):
    """What the code built has no place in a plain model."""


class PlainModelError(OverlayError):
    """The core does not accept the plain model."""


def _refusal(error: OverlayError) -> str:
    linecache.checkcache(error.file)
    text = linecache.getline(error.file, error.line).strip()
    lines = [f'  File "{error.file}", line {error.line}']
    if text:
        lines.append(f"    {text}")
    lines.append(f"{type(error).__name__}: {error.reason}")
    return "\n".join(lines)


def _python(error: BaseException, folder: Path) -> str:
    """The traceback of Python without the frames above the model."""
    shown = traceback.TracebackException.from_exception(error)
    frames = list(shown.stack)
    for index, frame in enumerate(frames):
        if Path(frame.filename).parent == folder:
            frames = frames[index:]
            break
    else:
        frames = []
    shown.stack = traceback.StackSummary.from_list(frames)
    return "".join(shown.format()).rstrip("\n")


def _calls(error: OverlayError) -> str:
    """Where the model was when the overlay refused: its own frames, or nothing."""
    folder = Path(error.file).parent
    frames = [
        f
        for f in traceback.extract_tb(error.__traceback__)
        if Path(f.filename).parent == folder
    ]
    if not frames:
        return ""
    return "Traceback (most recent call last):\n" + "".join(
        traceback.format_list(frames)
    )


def report(error: OverlayError) -> str:
    """The error as it is printed."""
    cause = error.__cause__
    if isinstance(error, ModelCodeError) and cause is not None:
        return _python(cause, Path(error.file).parent)
    return _calls(error) + _refusal(error)


class ForbiddenError(OverlayError):
    """The code of the model tried what the rules do not allow (NFR-13)."""
