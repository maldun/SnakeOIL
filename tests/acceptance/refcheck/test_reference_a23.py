"""A-23: the top-level reference check requirements with fakes (REQ-REF-001 to 003)."""

import io
from pathlib import Path

import pytest

from snakeoil.refcheck.check import check_file
from snakeoil.refcheck.corpus import run_corpus
from snakeoil.refcheck.fetch import fetch_examples
from tests.helpers.fake_pilot import FakeDownloader, FakeRunner, transcript

ROOT = Path(__file__).resolve().parents[3]


@pytest.mark.req("REQ-REF-001")
@pytest.mark.parametrize(
    ("recorded", "verdict", "code", "errors"),
    [
        ("accepted_clean.txt", "ACCEPTED", 0, 0),
        ("rejected_broken.txt", "REJECTED", 1, 5),
    ],
)
def test_tc_ref_001_a_file_is_checked_and_reported(
    recorded: str, verdict: str, code: int, errors: int, sysml_file: Path
) -> None:
    """TC-REF-001: the pilot runs on the file; verdict and messages are reported.

    Example: the rejected transcript has 5 errors.
    """
    # Given a file and a fake runner with a recorded transcript
    runner = FakeRunner(transcript(recorded))
    out = io.StringIO()

    # When the file is checked
    result = check_file(sysml_file, runner, "T1", out)

    # Then the runner got the file
    assert runner.calls == [(sysml_file, "T1")]
    # And verdict, exit code and messages are reported
    lines = out.getvalue().splitlines()
    assert lines[0] == f"{sysml_file}: {verdict}"
    assert result == code
    assert len([x for x in lines if x.startswith("  ERROR")]) == errors


@pytest.mark.req("REQ-REF-002")
def test_tc_ref_002_the_examples_are_fetched_into_an_untracked_folder(
    root: Path,
) -> None:
    """TC-REF-002: the examples land under third_party, which git ignores.

    Example: release T1.
    """
    # Given a project root and a fake downloader / When the examples are fetched
    code = fetch_examples(root, FakeDownloader("T1"), io.StringIO())

    # Then the example lies under the untracked folder
    assert code == 0
    assert list((root / "third_party" / "omg-examples" / "T1").rglob("*.sysml"))
    # And the repository ignores that folder
    assert "/third_party/" in (ROOT / ".gitignore").read_text().splitlines()


@pytest.mark.req("REQ-REF-003")
def test_tc_ref_003_the_corpus_run_reports_each_file(root: Path) -> None:
    """TC-REF-003: one verdict per file, then the counts.

    Example: `1 accepted, 1 rejected`.
    """
    # Given a list of two files
    files = [root / "a.sysml", root / "b.sysml"]
    for path in files:
        path.write_text("package P {}\n")
    listing = root / "list.txt"
    listing.write_text("".join(f"{p}\n" for p in files))
    runner = FakeRunner(
        transcript("accepted_clean.txt"), transcript("rejected_broken.txt")
    )
    out = io.StringIO()

    # When the corpus is checked
    code = run_corpus(listing, root, runner, out)

    # Then each file has its verdict and the last line the counts
    lines = out.getvalue().splitlines()
    assert f"{files[0]}: ACCEPTED" in lines
    assert f"{files[1]}: REJECTED" in lines
    assert lines[-1] == "1 accepted, 1 rejected"
    assert code == 1
