"""Checks of the joint check of files that import each other (G-IMPORT.PAIR, stage 1).

The stand-in for the pilot answers in the form of the recorded transcripts (TR-IMP-005).
"""

import io
from collections.abc import Sequence
from itertools import permutations
from pathlib import Path

import pytest

from snakeoil.refcheck.cli import main

ROOT = Path(__file__).resolve().parents[3]

FILES = {
    "engine.sysml": "package engine {\n    part def Engine;\n}\n",
    "gearbox.sysml": "package gearbox {\n    private import engine::Engine;\n}\n",
    "car.sysml": (
        "package car {\n"
        "    private import engine::Engine;\n"
        "    private import gearbox::Gearbox;\n"
        "}\n"
    ),
}


class Session:
    """Stands in for the pilot: records each session, rejects the files it is told."""

    def __init__(self, *rejected: str) -> None:
        self.rejected = rejected
        self.sessions: list[list[str]] = []

    def run_set(self, paths: Sequence[Path], tag: str) -> str:
        self.sessions.append([p.name for p in paths])
        return "".join(self.verdict(p.name) for p in paths)

    def verdict(self, name: str) -> str:
        """One verdict in the form of `accepted_clean.txt` and `rejected_broken.txt`."""
        if name not in self.rejected:
            return f"== in/{name} -> ACCEPTED\n"
        reason = "ERROR:Couldn't resolve reference to Type 'Engine'."
        return f"== in/{name} -> REJECTED\n{reason} (1.sysml line : 2 column : 5)\n"


def write(folder: Path, names: Sequence[str]) -> list[str]:
    """Write the files; their paths as the command takes them."""
    for name in names:
        (folder / name).write_text(FILES[name])
    return [str(folder / name) for name in names]


@pytest.mark.req("REQ-IMP-023")
@pytest.mark.parametrize("order", list(permutations(FILES)), ids="-".join)
def test_tc_imp_023_the_order_of_the_check(
    tmp_path: Path, order: tuple[str, ...]
) -> None:
    """TC-IMP-023: one session, every file after those it imports.

    Example: `check --together car.sysml engine.sysml` runs the engine first.
    """
    # Given the three results in one order of the arguments
    session = Session()
    paths = write(tmp_path, order)

    # When they are checked together
    argv = ["check", "--together", *paths]
    code = main(argv, runner=session, root=ROOT, stdout=io.StringIO())

    # Then there is one session: the only order in which each import comes first
    assert code == 0
    assert session.sessions == [["engine.sysml", "gearbox.sysml", "car.sysml"]]


@pytest.mark.req("REQ-IMP-024")
def test_tc_imp_024_a_verdict_for_each_file(tmp_path: Path) -> None:
    """TC-IMP-024: every file has its own verdict.

    Example: `engine.sysml: ACCEPTED` and `car.sysml: REJECTED`, exit code 1.
    """
    # Given a pilot that rejects only the car
    session, out = Session("car.sysml"), io.StringIO()
    paths = write(tmp_path, ["car.sysml", "engine.sysml"])

    # When both are checked together
    code = main(["check", "--together", *paths], runner=session, root=ROOT, stdout=out)

    # Then there is one verdict for each, and the exit code of a rejected file (1)
    verdicts = [x for x in out.getvalue().splitlines() if x.endswith("ED")]
    assert sorted(Path(x).name for x in verdicts) == [
        "car.sysml: REJECTED",
        "engine.sysml: ACCEPTED",
    ]
    assert code == 1
