# SPDX-License-Identifier: MPL-2.0
"""Checking files that import each other, in one session of the pilot (R-14, round 04).

The pilot keeps the earlier files of a session, so an imported file has to come first.
The order is found from the import lines, whatever the order of the arguments.
"""

import re
from collections.abc import Sequence
from graphlib import CycleError, TopologicalSorter
from pathlib import Path
from typing import Protocol, TextIO

from snakeoil.refcheck.check import ACCEPTED, FAILED, REJECTED, combined_code
from snakeoil.refcheck.errors import PilotUnavailable
from snakeoil.refcheck.report import parse_transcript

_NAME = r"(?:'(?:[^'\\]|\\.)*'|\w+)"
_PACKAGE = re.compile(rf"^package ({_NAME})", re.MULTILINE)
_IMPORT = re.compile(rf"^\s*(?:private |public )?import ({_NAME})::", re.MULTILINE)
_VERDICT = re.compile(r"^(?=== .* -> (?:ACCEPTED|REJECTED)\s*$)", re.MULTILINE)


class SetRunner(Protocol):
    """Runs the pilot on several files in one session; returns its transcript."""

    def run_set(self, paths: Sequence[Path], tag: str) -> str: ...


def dependency_order(files: Sequence[Path]) -> list[Path]:
    """The files, every file after those it imports; raises CycleError."""
    texts = {f: f.read_text(encoding="utf-8") for f in files}
    owner = {p: f for f, text in texts.items() for p in _PACKAGE.findall(text)}
    sorter: TopologicalSorter[Path] = TopologicalSorter()
    for file, text in texts.items():
        sorter.add(file, *(owner[p] for p in _IMPORT.findall(text) if p in owner))
    return list(sorter.static_order())


def _problem(files: Sequence[Path]) -> str | None:
    if not files:
        return "no file is given"
    for file in files:
        if not file.is_file():
            return f"{file}: file not found"
    names = [f.name for f in files]
    if len(set(names)) != len(names):
        return "two of the files have the same name"
    return None


def check_together(
    files: Sequence[Path], runner: SetRunner, tag: str, out: TextIO
) -> int:
    """Check the files as one set, print a verdict for each, return the exit code."""
    problem = _problem(files)
    if problem is not None:
        print(problem, file=out)
        return FAILED
    try:
        ordered = dependency_order(files)
        parts = _VERDICT.split(runner.run_set(ordered, tag))[1:]
    except CycleError:
        print("the files import each other in a cycle", file=out)
        return FAILED
    except (PilotUnavailable, OSError, UnicodeError) as error:
        print(f"pilot failed to run: {error}", file=out)
        return FAILED
    if len(parts) != len(ordered):
        print("pilot failed to run: a verdict is missing", file=out)
        return FAILED
    pairs = zip(ordered, parts, strict=True)
    return combined_code([_verdict(file, part, out) for file, part in pairs])


def _verdict(file: Path, transcript: str, out: TextIO) -> int:
    report = parse_transcript(transcript)
    print(f"{file}: {'ACCEPTED' if report.accepted else 'REJECTED'}", file=out)
    for message in report.messages:
        print(message.format(), file=out)
    return ACCEPTED if report.accepted else REJECTED
