"""Command line of the reference check (N-5)."""
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Any, TextIO

from snakeoil.refcheck.errors import PilotUnavailable
from snakeoil.refcheck.fetch import UrlDownloader, fetch_examples
from snakeoil.refcheck.pins import read_pins
from snakeoil.refcheck.report import parse_transcript
from snakeoil.refcheck.runner import ContainerRunner, PilotRunner

ACCEPTED, REJECTED, FAILED = 0, 1, 2  # exit codes (REQ-CHK-004)


def check_file(path: Path, runner: PilotRunner, tag: str, out: TextIO) -> int:
    """Check one file with the pilot, print the verdict, return the exit code."""
    if not path.is_file():
        print(f"{path}: file not found", file=out)
        return FAILED
    try:
        report = parse_transcript(runner.run(path, tag))
    except PilotUnavailable as problem:
        print(f"{path}: pilot failed to run: {problem}", file=out)
        return FAILED
    print(f"{path}: {'ACCEPTED' if report.accepted else 'REJECTED'}", file=out)
    for message in report.messages:
        print(message.format(), file=out)
    return ACCEPTED if report.accepted else REJECTED


def combined_code(codes: Sequence[int]) -> int:
    """One exit code for several files: a failure wins over a rejection."""
    if FAILED in codes:
        return FAILED
    return REJECTED if REJECTED in codes else ACCEPTED


def main(
    argv: Sequence[str],
    *,
    runner: Any = None,
    downloader: Any = None,
    root: Path | None = None,
    stdout: TextIO | None = None,
) -> int:
    """Run `check FILE...` or `fetch`; corpus follows with task T-05."""
    out = stdout or sys.stdout
    project = root or Path.cwd()
    command, *arguments = argv
    if command == "check":
        pins = read_pins(project)
        pilot = runner or ContainerRunner()
        codes = [check_file(Path(a), pilot, pins.pilot_tag, out) for a in arguments]
        return combined_code(codes)
    if command == "fetch":
        return fetch_examples(project, downloader or UrlDownloader(), out)
    print(f"unknown or unfinished command: {command}", file=out)
    return FAILED
