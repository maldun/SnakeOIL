# SPDX-License-Identifier: LGPL-3.0-or-later
"""Edge cases of amendment A-24: a lost construct gives one error, never two."""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_requirements, read_source

HEADER = (
    "import snakeoil\n"
    "from snakeoil import (\n"
    "    Action, Part, State, StateMachine, abstract, attribute, private, transition,\n"
    ")\n\n\n"
    "class Lamp(Part):\n    level: attribute[int]\n\n\n"
)
MACHINE = "class Flow(StateMachine):\n    subject = Lamp\n\n"
OFF = "    class Off(State):\n        initial = True\n"


@pytest.mark.parametrize(
    "body",
    [
        "class Go(Action):\n    @private\n    class Step(Action):\n        pass\n",
        "class Car(Part):\n    @private\n    class Seat(Part):\n        pass\n",
        "@snakeoil.private\nclass Volt(float):\n    pass\n",
        "@private\n" + MACHINE + OFF,
        (
            '@private\n@requirement(id="R")\nclass Low:\n    subject = Lamp\n'
            "    constraint = lambda lamp: lamp.level < 9\n"
        ),
        "class Flow(StateMachine):\n    subject: Lamp\n\n" + OFF,
        MACHINE + OFF + "\n        @transition(Off, Off)\n"
        "        async def go(lamp: Lamp) -> bool:\n            return True\n",
        MACHINE + OFF + "\n    @snakeoil.transition(Off, Off)\n"
        "    @staticmethod\n    def go(lamp: Lamp) -> bool:\n        return True\n",
    ],
    ids=[
        "private nested action",
        "private nested part",
        "attribute form on a unit type",
        "private machine",
        "private requirement class",
        "machine subject without a value",
        "async transition in a state",
        "attribute form of transition",
    ],
)
def test_a_lost_construct_gives_exactly_one_error(body: str) -> None:
    """Where an older rule already reports the construct, it stays the one error.

    Example: `@private` on a nested action is one error.
    """
    # Given a model with one construct that is not read
    source = HEADER + body
    diagnostics = Diagnostics()

    # When both readers read it
    model = read_source(source, "m.pyio", diagnostics)
    read_requirements(source, "m.pyio", model, diagnostics)

    # Then there is exactly one error and nothing else
    assert [p.kind for p in diagnostics.problems] == ["error"]
