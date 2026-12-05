"""N-3 step 0: writer skeleton, stand-in blocks only (TC-INT-012; IF-008)."""

import pytest
from tests.helpers.mocks import if_008_fragment_sink as stand_in
from tests.helpers.mocks.if_003_sysml_text import ReplayedText


@pytest.mark.req("IF-008")
def test_tc_int_012_the_stand_in_blocks_are_found_in_the_replayed_text() -> None:
    """TC-INT-012: structure, behavior, requirements, in this order.

    Example: the state definition follows the part definition.
    """
    # Given the stand-in blocks
    sink = stand_in.FragmentSink()

    # When they are collected in order
    for item in (
        stand_in.structure_block(),
        stand_in.behavior_block(),
        stand_in.requirement_block(),
    ):
        sink.add(item)

    # Then each is found in its replayed text, behind the part definitions
    structure, behavior, requirement = ("\n".join(b) for b in sink.blocks)
    snake = ReplayedText().translate("snake")
    thermostat = ReplayedText().translate("thermostat")
    assert snake.index(structure) < snake.index(behavior)
    assert thermostat.index("    part def Thermostat {") < thermostat.index(requirement)
