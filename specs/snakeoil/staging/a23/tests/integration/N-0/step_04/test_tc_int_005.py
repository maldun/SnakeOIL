"""N-0 step 4: the real diagnostics join the chain (TC-INT-005; makes IF-004 real)."""

import pytest
from tests.helpers.fake_pilot import transcript
from tests.helpers.integration_chain import run_chain
from tests.helpers.mocks.if_002_structure_model import example_model
from tests.helpers.mocks.if_003_sysml_text import ReplayedText

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.refcheck.report import parse_transcript


@pytest.mark.req("IF-004")
def test_tc_int_005_the_real_sink_keeps_order_kinds_and_format() -> None:
    """TC-INT-005: a warning and an error are listed in order.

    Example: `f.pyoil:9:2: warning: m [B]`.
    """
    # Given the chain with the real problem sink
    sink = Diagnostics()
    _, report = run_chain(
        example_model(),
        sink,
        ReplayedText().translate,
        lambda _: parse_transcript(transcript("accepted_clean.txt")),
    )
    assert report.accepted

    # When a warning and an error are reported into it
    sink.report(Problem("f.pyoil", 9, 2, "B", "warning", "m"))
    sink.report(Problem("f.pyoil", 3, 1, "A", "error", "m"))

    # Then order, format and error flag are as agreed
    assert [sink.format(p) for p in sink.problems] == [
        "f.pyoil:9:2: warning: m [B]",
        "f.pyoil:3:1: error: m [A]",
    ]
    assert sink.has_errors
