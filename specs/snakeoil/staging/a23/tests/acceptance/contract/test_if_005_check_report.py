"""Contract suite of IF-005: the mock reports and the real reader of transcripts agree."""

import pytest

from snakeoil.refcheck.report import Report, parse_transcript
from tests.helpers.fake_pilot import transcript
from tests.helpers.mocks import if_005_check_report as stand_in

CASES = {
    "accepted_clean": (stand_in.accepted_report, True),
    "accepted_with_warning": (stand_in.warning_report, True),
    "rejected_broken": (stand_in.rejected_report, False),
}


def provide(provider: str, case: str) -> Report:
    if provider == "mock":
        return CASES[case][0]()
    return parse_transcript(transcript(f"{case}.txt"))


@pytest.mark.req("IF-005")
@pytest.mark.parametrize("provider", ["mock", "real"])
@pytest.mark.parametrize("case", CASES)
def test_tc_ifc_005_both_reports_obey_the_contract(provider: str, case: str) -> None:
    """TC-IFC-005: verdict and messages with severity, text, line and column.

    Example: the rejected run is not accepted.
    """
    # Given the report of a case from a provider
    report = provide(provider, case)

    # Then the verdict is the expected one and follows from the messages
    assert report.accepted is CASES[case][1]
    assert report.accepted is all(m.severity != "ERROR" for m in report.messages)
    # And each message is complete
    for message in report.messages:
        assert message.severity in ("ERROR", "WARNING") and message.text
        assert (message.line is None) == (message.column is None)
    # And the real reader gives what the stand-in promises
    assert report == provide("mock", case)
