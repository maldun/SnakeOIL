# SPDX-License-Identifier: LGPL-3.0-or-later
"""Finding F-5 of verification-report-a24-a25.md: the keyword error names the keyword."""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_source

HEADER = (
    "from snakeoil import Action, Part, State, StateMachine, attribute\n\n\n"
    "class Lamp(Part):\n    level: attribute[int]\n\n\n"
)
KEYWORD = ", metaclass=type"
CASES = {
    "action": ("Go", f"class Go(Action{KEYWORD}):\n    pass\n"),
    "nested action": (
        "Step",
        f"class Go(Action):\n    class Step(Action{KEYWORD}):\n        pass\n",
    ),
    "nested part": (
        "Seat",
        f"class Car(Part):\n    class Seat(Part{KEYWORD}):\n        pass\n",
    ),
    "machine": (
        "Flow",
        (
            f"class Flow(StateMachine{KEYWORD}):\n    subject = Lamp\n"
            "    class Off(State):\n        initial = True\n"
        ),
    ),
    "state": (
        "Off",
        (
            "class Flow(StateMachine):\n    subject = Lamp\n"
            f"    class Off(State{KEYWORD}):\n        initial = True\n"
        ),
    ),
}


@pytest.mark.parametrize("kind", list(CASES))
def test_f5_the_keyword_error_names_class_and_keyword(kind: str) -> None:
    """Example: `class Go(Action, metaclass=type)` gives one error naming `Go` and `metaclass`."""
    # Given a class of the kind with a class keyword
    name, body = CASES[kind]
    diagnostics = Diagnostics()

    # When it is read
    read_source(HEADER + body, "m.pyio", diagnostics)

    # Then there is one error, and it names the class and the keyword
    errors = [p for p in diagnostics.problems if p.kind == "error"]
    assert len(errors) == 1
    assert name in errors[0].message
    assert "metaclass" in errors[0].message
