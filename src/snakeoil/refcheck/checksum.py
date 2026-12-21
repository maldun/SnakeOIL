# SPDX-License-Identifier: MPL-2.0
"""SHA-256 checks of downloaded files (REQ-CHK-013, REQ-CHK-014).

The expected values stand in `tools/pins.toml`. A pin file without a value
checks nothing (the committed file has both, TC-CHK-013 and TC-CHK-014).
"""

import gzip
import hashlib
from pathlib import Path

from snakeoil.refcheck.constants import HASH_BLOCK_BYTES
from snakeoil.refcheck.errors import DownloadError


def sha256_of(path: Path, decompress: bool = False) -> str:
    """The SHA-256 of a file, or of its gzip-decompressed content."""
    digest = hashlib.sha256()
    with gzip.open(path, "rb") if decompress else path.open("rb") as handle:
        for block in iter(lambda: handle.read(HASH_BLOCK_BYTES), b""):
            digest.update(block)
    return digest.hexdigest()


def verify_sha256(
    path: Path, expected: str, what: str, decompress: bool = False
) -> None:
    """Raise DownloadError if the file does not have the pinned SHA-256."""
    if not expected:
        return
    try:
        actual = sha256_of(path, decompress)
    except (OSError, EOFError) as problem:
        raise DownloadError(f"{what} could not be read: {problem}") from problem
    if actual != expected:
        raise DownloadError(
            f"{what} has SHA-256 {actual}, the pin in tools/pins.toml is {expected}; "
            "nothing was unpacked. If the release changed on purpose, change the pin "
            "together with the tag."
        )
