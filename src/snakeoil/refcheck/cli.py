"""Command line of the reference check (N-5)."""

import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Any, TextIO

from snakeoil.refcheck.check import FAILED, check_file, combined_code
from snakeoil.refcheck.corpus import run_corpus
from snakeoil.refcheck.fetch import UrlDownloader, fetch_examples
from snakeoil.refcheck.pins import read_pins
from snakeoil.refcheck.runner import ContainerRunner


def main(
    argv: Sequence[str],
    *,
    runner: Any = None,
    downloader: Any = None,
    root: Path | None = None,
    stdout: TextIO | None = None,
) -> int:
    """Run `check FILE...`, `fetch` or `corpus LIST` and return the exit code."""
    out = stdout or sys.stdout
    project = root or Path.cwd()
    command, *arguments = argv
    pilot = runner or ContainerRunner(project)
    if command == "check":
        pins = read_pins(project)
        codes = [check_file(Path(a), pilot, pins.pilot_tag, out) for a in arguments]
        return combined_code(codes)
    if command == "corpus":
        return run_corpus(Path(arguments[0]), project, pilot, out)
    if command == "fetch":
        return fetch_examples(project, downloader or UrlDownloader(), out)
    print(f"unknown or unfinished command: {command}", file=out)
    return FAILED
