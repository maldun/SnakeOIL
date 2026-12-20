# SPDX-License-Identifier: MPL-2.0
"""Checking one file with the pilot (REQ-CHK-001 to REQ-CHK-005)."""

from collections.abc import Sequence
from pathlib import Path
from typing import TextIO

from snakeoil.refcheck.errors import PilotUnavailable
from snakeoil.refcheck.report import parse_transcript
from snakeoil.refcheck.runner import PilotRunner

ACCEPTED, REJECTED, FAILED = 0, 1, 2  # exit codes (REQ-CHK-004)


def check_file(path: Path, runner: PilotRunner, tag: str, out: TextIO) -> int:
    """Check one file with the pilot, print the verdict, return the exit code."""
    if not path.is_file():
        print(f"{path}: file not found", file=out)
        return FAILED
    try:
        report = parse_transcript(runner.run(path, tag))
    except (PilotUnavailable, OSError) as problem:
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
