# SPDX-License-Identifier: MPL-2.0
"""Checking a list of files (REQ-CHK-009, REQ-CHK-010)."""

from pathlib import Path
from typing import TextIO

from snakeoil.refcheck.check import ACCEPTED, FAILED, check_file, combined_code
from snakeoil.refcheck.pins import read_pins
from snakeoil.refcheck.runner import PilotRunner


def run_corpus(listing: Path, root: Path, runner: PilotRunner, out: TextIO) -> int:
    """Check every file named in the list; end with the counts."""
    tag = read_pins(root).pilot_tag
    try:
        lines = listing.read_text().splitlines()
    except OSError as problem:
        print(f"cannot read the list {listing}: {problem}", file=out)
        return FAILED
    names = [line.strip() for line in lines if line.strip()]
    codes = [check_file(Path(name), runner, tag, out) for name in names]
    accepted = codes.count(ACCEPTED)
    failed = codes.count(FAILED)
    rejected = len(codes) - accepted - failed
    summary = f"{accepted} accepted, {rejected} rejected"
    print(summary + (f", {failed} failed" if failed else ""), file=out)
    return combined_code(codes)
