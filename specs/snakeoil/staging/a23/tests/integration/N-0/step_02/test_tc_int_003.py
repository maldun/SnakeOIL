"""N-0 step 2: the real reference check joins the chain (TC-INT-003; makes IF-003, IF-005 real)."""

import io
from pathlib import Path

import pytest
from tests.helpers.fake_pilot import FakeRunner, transcript
from tests.helpers.mocks import if_005_check_report as stand_in
from tests.helpers.mocks.if_003_sysml_text import ReplayedText

from snakeoil.refcheck.check import check_file
from snakeoil.refcheck.report import parse_transcript


@pytest.mark.req("IF-003")
@pytest.mark.req("IF-005")
@pytest.mark.parametrize(
    ("recorded", "expected", "code"),
    [
        ("accepted_clean.txt", stand_in.accepted_report, 0),
        ("rejected_broken.txt", stand_in.rejected_report, 1),
    ],
)
def test_tc_int_003_the_real_check_agrees_with_the_report_stand_in(
    recorded: str, expected, code: int, tmp_path: Path
) -> None:
    """TC-INT-003: same verdict and messages as the stand-in.

    Example: the rejected run lists its 5 messages.
    """
    # Given the replayed text in a file and a recorded pilot run
    target = tmp_path / "model.sysml"
    target.write_text(ReplayedText().translate("thermostat_structure"))
    runner = FakeRunner(transcript(recorded))
    out = io.StringIO()

    # When the real check runs
    result = check_file(target, runner, "T1", out)

    # Then report, verdict and printed messages equal the stand-in's
    report = parse_transcript(transcript(recorded))
    assert report == expected()
    assert result == code
    assert out.getvalue().splitlines()[1:] == [m.format() for m in expected().messages]
