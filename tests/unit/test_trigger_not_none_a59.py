# SPDX-License-Identifier: MPL-2.0
"""Only None means no trigger (REQ-SRD-051).

Moved from tests/unit/test_output_findings.py (A-59), where it did not belong.
"""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_source


@pytest.mark.req("REQ-SRD-051")
@pytest.mark.parametrize("trigger", ["False", "0", "''", "...", "something"])
def test_only_none_means_no_trigger(trigger: str) -> None:
    """Example: `trigger=False` is an error, not a missing trigger."""
    # Given a trigger that is no lambda and not None
    source = (
        "from snakeoil import Part, State, StateMachine, transition\n\n\n"
        "class Lamp(Part):\n    pass\n\n\n"
        "class Flow(StateMachine):\n    subject = Lamp\n\n"
        "    class Off(State):\n        initial = True\n\n"
        f"    @transition(Off, Off, trigger={trigger})\n    @staticmethod\n"
        "    def go(lamp):\n        return True\n"
    )
    diagnostics = Diagnostics()
    # When it is read
    read_source(source, "m.pyoil", diagnostics)
    # Then there is one error about the trigger
    messages = [p.message for p in diagnostics.problems if p.kind == "error"]
    assert len(messages) == 1 and "trigger must be a lambda" in messages[0]
