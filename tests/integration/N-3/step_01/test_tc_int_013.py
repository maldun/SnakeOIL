"""N-3 step 1: the real structure writer (TC-INT-013; makes IF-003 real)."""

import pytest
from tests.helpers.mocks.if_002_structure_model import example_model
from tests.helpers.mocks.if_003_sysml_text import ReplayedText

from snakeoil.diagnostics import Diagnostics
from snakeoil.writer import write_structure


@pytest.mark.req("IF-002")
@pytest.mark.req("IF-003")
def test_tc_int_013_the_real_structure_writer() -> None:
    """TC-INT-013: the structure stand-in gives the expected file.

    Example: `thermostat_structure.sysml`.
    """
    # Given the structure stand-in / When it is written
    text = write_structure(example_model(), Diagnostics())

    # Then the text is the expected one
    assert text == ReplayedText().translate("thermostat_structure")
