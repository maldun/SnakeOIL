"""Checks of `corpus` (N-5, stage 1)."""

import io
from pathlib import Path

import pytest

from snakeoil.refcheck.cli import main
from tests.helpers.fake_pilot import FakeRunner, transcript


def make_list(root: Path, count: int) -> Path:
    names = []
    for index in range(count):
        path = root / f"f{index}.sysml"
        path.write_text("package P {}\n")
        names.append(str(path))
    listing = root / "corpus.txt"
    listing.write_text("\n".join(names) + ("\n" if names else ""))
    return listing


def run_corpus(root: Path, listing: Path, runner: FakeRunner) -> tuple[int, str]:
    out = io.StringIO()
    code = main(["corpus", str(listing)], runner=runner, root=root, stdout=out)
    return code, out.getvalue()


def three_file_runner() -> FakeRunner:
    return FakeRunner(
        transcript("accepted_clean.txt"),
        transcript("rejected_broken.txt"),
        transcript("accepted_clean.txt"),
    )


@pytest.mark.req("REQ-CHK-009")
def test_tc_chk_009_one_verdict_per_file_in_list_order(root: Path) -> None:
    """TC-CHK-009: each file of the list gets a verdict, in list order.

    Example: accepted, rejected, accepted for f0, f1, f2.
    """
    # Given a list of three files and a runner accepting 1 and 3, rejecting 2
    listing = make_list(root, 3)

    # When corpus is run
    _, output = run_corpus(root, listing, three_file_runner())

    # Then the verdict lines appear in list order
    verdicts = [
        x.split(": ")[1]
        for x in output.splitlines()
        if ": " in x and x.split(": ")[1] in ("ACCEPTED", "REJECTED")
    ]
    assert verdicts == ["ACCEPTED", "REJECTED", "ACCEPTED"]


@pytest.mark.req("REQ-CHK-010")
def test_tc_chk_010_last_line_counts_verdicts(root: Path) -> None:
    """TC-CHK-010: the last line reports the numbers of accepted and rejected.

    Example: `2 accepted, 1 rejected`; an empty list gives `0 accepted, 0 rejected`.
    """
    # Given the three-file corpus run
    listing = make_list(root, 3)

    # When the output is read
    _, output = run_corpus(root, listing, three_file_runner())

    # Then the last line is the summary
    assert output.strip().splitlines()[-1] == "2 accepted, 1 rejected"

    # And an empty list gives zero counts and exit code 0
    empty = make_list(root, 0)
    code, empty_output = run_corpus(root, empty, FakeRunner())
    assert empty_output.strip().splitlines()[-1] == "0 accepted, 0 rejected"
    assert code == 0
