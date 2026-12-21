"""Checks of the structure reader for amendment A-21 (N-2, N-2.1, stage 1): docstrings of all elements.

Finding F-3 of the slice 8 verification: the docstrings of unit types, nested parts, actions,
nested actions, state machines and states vanished silently. They are documentation now
(REQ-SRD-080, IF-002 v7). Exact values (TR-SL8-002).
"""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import NestedAction, NestedPart
from snakeoil.reader import read_source

SOURCE = '''"""Module."""

from snakeoil import Action, Part, State, StateMachine


class Celsius(float):
    """Degrees."""


class Room(Part):
    """The room."""

    class Lamp(Part):
        """The lamp."""


class Shine(Action):
    """Shines,
    then stops.
    """

    class Glow(Action):
        """Gives light."""


class Flow(StateMachine):
    """The flow."""

    subject = Room

    class Off(State):
        """Dark."""

        initial = True

    class On(State):
        pass
'''


@pytest.mark.req("REQ-SRD-080")
def test_tc_srd_099_every_element_class_keeps_its_docstring() -> None:
    """TC-SRD-099: the docstring of a unit type, nested part, action, nested action, state machine and state.

    Example: a unit type Celsius with the docstring Degrees. gives the documentation `["Degrees."]`.
    """
    # Given a model with a docstring on one element of each kind, and a state without one
    diagnostics = Diagnostics()

    # When it is read
    model = read_source(SOURCE, "m.pyoil", diagnostics)

    # Then there is no problem and each element has its lines, the indentation removed
    assert diagnostics.problems == []
    assert model.unit_types[0].doc == ["Degrees."]
    (lamp,) = model.parts[0].members
    assert isinstance(lamp, NestedPart)
    assert lamp.doc == ["The lamp."]
    action = model.action_defs[0]
    assert action.doc == ["Shines,", "then stops."]
    (glow,) = action.members
    assert isinstance(glow, NestedAction)
    assert glow.doc == ["Gives light."]
    machine = model.state_machines[0]
    assert machine.doc == ["The flow."]
    assert [(s.name, s.doc) for s in machine.states] == [("Off", ["Dark."]), ("On", [])]
