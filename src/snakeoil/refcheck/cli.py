"""Command line of the reference check (stub; real code comes with task T-04)."""

from collections.abc import Sequence
from pathlib import Path
from typing import Any, TextIO


def main(
    argv: Sequence[str],
    *,
    runner: Any = None,
    downloader: Any = None,
    root: Path | None = None,
    stdout: TextIO | None = None,
) -> int:
    """Run the reference check; stub returns a wrong code on purpose."""
    return 99
