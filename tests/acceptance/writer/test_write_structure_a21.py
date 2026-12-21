"""Checks of the structure writer for amendment A-21 (N-3, N-3.1, stage 1): doc blocks of all elements.

Hand-made model (IF-002 v7); exact text (TR-SL8-003). The text was accepted by the real pilot
on 2026-11-30.
"""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import (
    ActionDef,
    NestedAction,
    NestedPart,
    PartDef,
    StateDef,
    StateMachineDef,
    StructureModel,
    UnitType,
)
from snakeoil.writer import write_structure

EXPECTED = """\
package m {
    private import ScalarValues::*;

    attribute def Celsius :> Real {
        doc /* Degrees. */
    }

    part def Room {
        part Lamp {
            doc /* The lamp. */
        }
    }

    action def Shine {
        doc /*
         * Shines,
         *   then stops.
         */
        action Glow {
            doc /* Gives light. */
        }
    }

    state def Flow {
        doc /* The flow. */
        ref _Room : Room;
        entry; then Off;
        state Off {
            doc /* Dark. */
        }
        state On;
    }
}
"""


@pytest.mark.req("REQ-SWR-049")
def test_tc_swr_060_every_element_writes_its_documentation_first() -> None:
    """TC-SWR-060: unit type, action, nested action, nested part, state machine and state get a doc block.

    Example: `attribute def Celsius :> Real { doc /* Degrees. */ }`; a state without
    documentation stays `state on;`.
    """
    # Given a model with documentation on one element of each kind, and a state without
    model = StructureModel(
        "m",
        unit_types=[UnitType("Celsius", "float", 1, doc=["Degrees."])],
        parts=[PartDef("Room", 3, [NestedPart("Lamp", 4, [], doc=["The lamp."])])],
        action_defs=[
            ActionDef(
                "Shine",
                6,
                [NestedAction("Glow", 7, [], doc=["Gives light."])],
                doc=["Shines,", "  then stops."],
            )
        ],
        state_machines=[
            StateMachineDef(
                "Flow",
                "Room",
                [
                    StateDef("Off", True, [], 10, doc=["Dark."]),
                    StateDef("On", False, [], 11),
                ],
                [],
                9,
                doc=["The flow."],
            )
        ],
    )
    diagnostics = Diagnostics()

    # When it is written
    text = write_structure(model, diagnostics)

    # Then each doc block is the first element of its body, and nothing else changes
    assert diagnostics.problems == []
    assert text == EXPECTED
