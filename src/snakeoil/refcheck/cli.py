# SPDX-License-Identifier: MPL-2.0
"""Command line of the reference check (N-5)."""

import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Any, TextIO

from snakeoil.refcheck.check import FAILED, check_file, combined_code
from snakeoil.refcheck.constants import USAGE
from snakeoil.refcheck.corpus import run_corpus
from snakeoil.refcheck.fetch import UrlDownloader, fetch_examples
from snakeoil.refcheck.pins import read_pins
from snakeoil.refcheck.runner import ContainerRunner
from snakeoil.refcheck.together import check_together


def pins_problem(project: Path, out: TextIO) -> bool:
    """Print a message and return True if the pin file cannot be read."""
    try:
        read_pins(project)
    except (OSError, KeyError, ValueError) as problem:
        print(f"cannot read tools/pins.toml in {project}: {problem!r}", file=out)
        return True
    return False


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
    pilot = runner or ContainerRunner(project)
    match list(argv):
        case ["check", *files] if files:
            return _check(files, project, pilot, out)
        case ["corpus", listing]:
            if pins_problem(project, out):
                return FAILED
            return run_corpus(Path(listing), project, pilot, out)
        case ["fetch"]:
            return _fetch(project, downloader, out)
        case _:
            print(USAGE, file=out)
            return FAILED


def _check(files: Sequence[str], project: Path, pilot: Any, out: TextIO) -> int:
    """The command `check`: each file alone, or all in one session."""
    if pins_problem(project, out):
        return FAILED
    tag = read_pins(project).pilot_tag
    if files[0] == "--together":
        return check_together([Path(f) for f in files[1:]], pilot, tag, out)
    return combined_code([check_file(Path(f), pilot, tag, out) for f in files])


def _fetch(project: Path, downloader: Any, out: TextIO) -> int:
    """The command `fetch`: the OMG examples into third_party/."""
    if pins_problem(project, out):
        return FAILED
    return fetch_examples(project, downloader or UrlDownloader(), out)
