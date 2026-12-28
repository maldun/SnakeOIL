# SPDX-License-Identifier: MPL-2.0
"""What a plain model of the overlay says it was made from (rules 5 and 6).

The end of the file names every file of the model's folder that was read, with a
fingerprint, and a fingerprint of the plain model before these lines. The overlay writes it;
the core and the overlay read it to tell an outdated or a hand-edited plain model.
Reading it runs nothing. It tells of changes; it is no protection against a person who
rewrites these lines.
"""

import hashlib
from pathlib import Path

from snakeoil.support.constants import (
    BODY_LINE,
    DIGEST_LENGTH,
    HEADER_START,
    INPUT_LINE,
    LISTING,
    PURE,
)


def _digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()[:DIGEST_LENGTH]


def _fingerprint(folder: Path, name: str) -> str | None:
    """Of a file below the folder, or of the list of its files; None if not there."""
    if name == LISTING:
        made = (PURE, ".sysml", "__pycache__")  # what the tools put there
        names = sorted(p.name for p in folder.iterdir())
        kept = [n for n in names if not any(m in n for m in made)]
        return _digest("\n".join(kept).encode("utf-8", "surrogateescape"))
    file = (folder / name).resolve()
    if not file.is_relative_to(folder.resolve()) or not file.is_file():
        return None
    return _digest(file.read_bytes())


def sign(text: str, folder: Path, inputs: list[str]) -> str:
    """The text, which ends with a line break, followed by its fingerprints."""
    lines = []
    for name in inputs:
        found = _fingerprint(folder, name)
        if found is not None:
            lines.append(f"{INPUT_LINE}{found} {name}\n")
    lines.append(f"{BODY_LINE}{_digest(text.encode('utf-8'))}\n")
    return text + "".join(lines)


def _parts(text: str) -> tuple[list[tuple[str, str]], str | None, str]:
    """The inputs, the fingerprint of the body, and the body."""
    lines = text.split("\n")
    if len(lines) < 2 or lines[-1] or not lines[-2].startswith(BODY_LINE):
        return [], None, text
    start = len(lines) - 2
    inputs: list[tuple[str, str]] = []
    while start and lines[start - 1].startswith(INPUT_LINE):
        start -= 1
        found, _, name = lines[start].removeprefix(INPUT_LINE).partition(" ")
        inputs.insert(0, (name, found))
    body = "".join(f"{line}\n" for line in lines[:start])
    return inputs, lines[-2].removeprefix(BODY_LINE), body


def edited(text: str) -> str | None:
    """Why the text is not what the overlay wrote; None if it is."""
    _, expected, body = _parts(text)
    if expected is None:
        return "it has no fingerprint at its end, so a change by hand cannot be told"
    if _digest(body.encode("utf-8")) != expected:
        return "it was edited by hand"
    return None


def outdated(text: str, folder: Path) -> list[str]:
    """The files that have changed since the plain model was made."""
    return [n for n, found in _parts(text)[0] if _fingerprint(folder, n) != found]


def notes(path: Path) -> list[str]:
    """What is to be said about a model file before it is used; nothing for a
    file that the overlay did not make."""
    try:
        text = path.read_text(encoding="utf-8-sig")
        if not text.startswith(HEADER_START):
            return []
        said = [w for w in [edited(text)] if w]
        for name in outdated(text, path.parent):
            what = "the list of files in the folder" if name == LISTING else f"'{name}'"
            said.append(f"outdated: {what} has changed since; run the overlay again")
    except (OSError, UnicodeError, ValueError) as error:
        return [f"cannot tell whether it is outdated: {error}"]
    return said
