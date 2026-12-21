"""N-3 step 2: the real requirement writer (TC-INT-014; IF-006 into IF-008)."""

import pytest
from tests.helpers.mocks.if_006_requirement_model import example_requirements
from tests.helpers.mocks.thermostat_model import thermostat_structure

from snakeoil.diagnostics import Diagnostics
from snakeoil.writer import write_structure
from snakeoil.writer.requirements import requirement_blocks


@pytest.mark.req("IF-006")
@pytest.mark.req("IF-008")
def test_tc_int_014_the_real_requirement_writer() -> None:
    """TC-INT-014: requirement blocks after the parts; a warning per prose.

    Example: two of the three requirements have prose.
    """
    # Given the requirement stand-in and its structure model
    structure, requirements = thermostat_structure(), example_requirements()
    diagnostics = Diagnostics()

    # When they are written
    text = write_structure(structure, diagnostics, requirements)

    # Then each block of the requirement writer follows the part definitions
    blocks = requirement_blocks(requirements, Diagnostics(), "thermostat.pyoil")
    positions = [text.index("\n".join(b)) for b in blocks]
    assert positions == sorted(positions)
    assert text.rindex("    part def ") < positions[0]
    # And each prose gives a warning
    assert [p.name for p in diagnostics.problems] == ["REQ-T-001", "REQ-T-002"]
