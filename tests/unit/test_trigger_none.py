# SPDX-License-Identifier: LGPL-3.0-or-later
"""`trigger=None`, the default of the library signature, means no trigger (finding of
verification-report-g-mvp-3.md)."""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_source

MODEL = (
    "from snakeoil import Part, State, StateMachine, transition\n\n\n"
    "class Lamp(Part):\n    pass\n\n\n"
    "class Flow(StateMachine):\n    subject = Lamp\n\n"
    "    class Off(State):\n        initial = True\n\n"
    "    @transition(Off, Off{trigger})\n    @staticmethod\n"
    "    def go(lamp):\n        return True\n"
)


@pytest.mark.req("REQ-SRD-051")
def test_trigger_none_is_the_same_as_no_trigger() -> None:
    """Example: `@transition(Off, Off, trigger=None)` reads as `@transition(Off, Off)`."""
    # Given the two spellings
    written, plain = Diagnostics(), Diagnostics()
    # When both are read
    model = read_source(MODEL.format(trigger=", trigger=None"), "m.pyio", written)
    expected = read_source(MODEL.format(trigger=""), "m.pyio", plain)
    # Then there is no problem and the transition is the same
    assert written.problems == []
    assert model.state_machines[0].transitions == expected.state_machines[0].transitions
    assert model.state_machines[0].transitions[0].trigger is None
