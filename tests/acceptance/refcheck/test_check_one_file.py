"""Checks of `check` for one file (N-5, stage 1)."""

import io
import re
from pathlib import Path

import pytest

from snakeoil.refcheck.cli import main
from tests.acceptance.refcheck.conftest import write_pins
from tests.helpers.fake_pilot import FakeRunner, transcript


def run_check(root: Path, runner: FakeRunner, *files: Path) -> tuple[int, str]:
    out = io.StringIO()
    code = main(["check", *map(str, files)], runner=runner, root=root, stdout=out)
    return code, out.getvalue()


@pytest.mark.req("REQ-CHK-001")
def test_tc_chk_001_runs_pilot_once_on_the_file(root: Path, sysml_file: Path) -> None:
    """TC-CHK-001: the pilot runner is called once with the file.

    Example: check a.sysml calls the runner with a.sysml.
    """
    # Given a recording fake runner and the file a.sysml
    runner = FakeRunner(transcript("accepted_clean.txt"))

    # When check a.sysml is run
    run_check(root, runner, sysml_file)

    # Then the runner was called once with the path of a.sysml
    assert [call[0] for call in runner.calls] == [sysml_file]


@pytest.mark.req("REQ-CHK-002")
@pytest.mark.parametrize(
    ("name", "verdict"),
    [
        ("accepted_clean.txt", "ACCEPTED"),
        ("accepted_with_warning.txt", "ACCEPTED"),
        ("rejected_broken.txt", "REJECTED"),
    ],
)
def test_tc_chk_002_verdict_follows_errors_not_warnings(
    root: Path, sysml_file: Path, name: str, verdict: str
) -> None:
    """TC-CHK-002: accepted unless the pilot found an error.

    Example: a transcript with one warning and no error is ACCEPTED.
    """
    # Given a recorded real pilot transcript
    runner = FakeRunner(transcript(name))

    # When check is run
    _, output = run_check(root, runner, sysml_file)

    # Then the verdict is the expected one
    assert f"{sysml_file}: {verdict}" in output


@pytest.mark.req("REQ-CHK-003")
def test_tc_chk_003_every_message_has_line_and_column(
    root: Path, sysml_file: Path
) -> None:
    """TC-CHK-003: all messages are listed with severity, line and column.

    Example: `ERROR line 3 column 20` for the first error of the transcript.
    """
    # Given the transcript with five errors, the first at line 3 column 20
    text = transcript("rejected_broken.txt")
    expected = re.findall(r"line : (\d+) column : (\d+)", text)
    assert len(expected) == 5

    # When check is run
    _, output = run_check(root, FakeRunner(text), sysml_file)

    # Then all five messages are listed with severity, line and column
    for line, column in expected:
        assert f"ERROR line {line} column {column}" in output
    # And the first one reads ERROR line 3 column 20
    assert "ERROR line 3 column 20" in output


@pytest.mark.req("REQ-CHK-004")
def test_tc_chk_004_exit_codes(root: Path, sysml_file: Path) -> None:
    """TC-CHK-004: exit code 0 accepted, 1 rejected, 2 pilot failed to run.

    Example: a runner that raises PilotUnavailable gives exit code 2.
    """
    # Given fake runners for accepted, rejected and a failing pilot
    accepted = FakeRunner(transcript("accepted_clean.txt"))
    rejected = FakeRunner(transcript("rejected_broken.txt"))
    failing = FakeRunner(fail=True)

    # When check is run with each
    # Then the exit codes are 0, 1 and 2 (exact numbers, TR-CHK-004)
    assert run_check(root, accepted, sysml_file)[0] == 0
    assert run_check(root, rejected, sysml_file)[0] == 1
    assert run_check(root, failing, sysml_file)[0] == 2


@pytest.mark.req("REQ-CHK-005")
def test_tc_chk_005_missing_file_is_reported(root: Path) -> None:
    """TC-CHK-005: a missing file is named; exit 2; the pilot is not run.

    Example: check nope.sysml prints the path nope.sysml.
    """
    # Given no file nope.sysml
    missing = root / "nope.sysml"
    runner = FakeRunner(transcript("accepted_clean.txt"))

    # When check nope.sysml is run
    code, output = run_check(root, runner, missing)

    # Then the output names the missing path
    assert "nope.sysml" in output
    # And the exit code is 2
    assert code == 2
    # And the runner was never called
    assert runner.calls == []


@pytest.mark.req("REQ-CHK-011")
def test_tc_chk_011_runner_gets_the_pinned_pilot_tag(
    root: Path, sysml_file: Path
) -> None:
    """TC-CHK-011: the runner receives the tag of the pin file.

    Example: pilot_tag = "T1" gives the runner tag T1.
    """
    # Given a pin file with pilot_tag = "T1" and a recording runner
    write_pins(root, pilot_tag="T1")
    runner = FakeRunner(transcript("accepted_clean.txt"))

    # When check is run
    run_check(root, runner, sysml_file)

    # Then the runner receives the tag T1
    assert [call[1] for call in runner.calls] == ["T1"]
