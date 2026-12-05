"""N-0 step 0: walking skeleton, every child a stand-in (TC-INT-001)."""

import pytest
from tests.helpers.integration_chain import run_chain
from tests.helpers.mocks.if_002_structure_model import example_model
from tests.helpers.mocks.if_003_sysml_text import ReplayedText
from tests.helpers.mocks.if_004_problem_record import FakeDiagnostics
from tests.helpers.mocks.if_005_check_report import accepted_report


@pytest.mark.req("IF-002")
@pytest.mark.req("IF-003")
@pytest.mark.req("IF-005")
def test_tc_int_001_the_chain_of_stand_ins_ends_accepted() -> None:
    """TC-INT-001: structure, text and report stand-ins fit together.

    Example: the thermostat structure ends in an accepted report.
    """
    # Given stand-ins only / When a model is passed through the chain
    sink = FakeDiagnostics()
    _, report = run_chain(
        example_model(), sink, ReplayedText().translate, lambda _: accepted_report()
    )

    # Then the report is accepted and the sink has no error
    assert report.accepted and not sink.has_errors
