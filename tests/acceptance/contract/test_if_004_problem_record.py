"""Contract suite of IF-004: the stand-in sink and the real Diagnostics obey the same rules."""

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from tests.helpers.mocks.if_004_problem_record import FakeDiagnostics


@pytest.mark.req("IF-004")
@pytest.mark.parametrize(
    "sink_type", [FakeDiagnostics, Diagnostics], ids=["stand-in", "real"]
)
def test_tc_ifc_004_both_sinks_obey_the_contract(sink_type: type) -> None:
    """TC-IFC-004: order, kinds, error flag and format are the same for both.

    Example: reported B then A is listed B then A.
    """
    # Given a sink of the given type
    sink = sink_type()

    # When two problems are reported
    sink.report(Problem("f.pyoil", 9, 2, "B", "warning", "m"))
    sink.report(Problem("f.pyoil", 3, 1, "A", "error", "m"))

    # Then they are listed in reporting order
    assert [p.name for p in sink.problems] == ["B", "A"]
    # And the error flag is set by the error
    assert sink.has_errors is True
    # And the format has the agreed shape
    assert sink.format(sink.problems[0]) == "f.pyoil:9:2: warning: m [B]"
    # And a kind other than error and warning is refused
    with pytest.raises(ValueError):
        sink.report(Problem("f.pyoil", 1, 1, "C", "info", "m"))
    # And check_name can be called with the agreed arguments
    sink.check_name("speed", "f.pyoil", 1, 1)
