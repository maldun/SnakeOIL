# SPDX-License-Identifier: LGPL-3.0-or-later
"""Finding F-3 of verification-report-a24-a25.md: more constructs dropped silently."""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_requirements, read_source

HEADER = (
    "import snakeoil\n"
    "from snakeoil import (\n"
    "    Action, In, Part, Port, State, StateMachine, attribute, on_entry, on_exit,\n"
    "    requirement, transition,\n"
    ")\n\n\n"
    "class Lamp(Part):\n    level: attribute[int]\n\n\n"
)
MACHINE = "class Flow(StateMachine):\n    subject = Lamp\n\n"
OFF = "    class Off(State):\n        initial = True\n"
OFF_BODY = "        initial = True\n"
GOOD_GUARD = (
    "\n    @transition(Off, Off)\n    @staticmethod\n"
    "    def go(lamp: Lamp) -> bool:\n        return lamp.level < 3\n"
)
GOOD_REQ = (
    '@requirement(id="R")\nclass Low:\n    subject = Lamp\n'
    "    constraint = lambda lamp: lamp.level < 9\n"
)


def _read(source: str) -> list[str]:
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyio", diagnostics)
    read_requirements(source, "m.pyio", model, diagnostics)
    return [p.message for p in diagnostics.problems if p.kind == "error"]


def _off(extra: str) -> str:
    return "    class Off(State):\n        initial = True\n" + extra


BAD = {
    "type parameter of a part": "class A[T](Part):\n    pass\n",
    "type parameter of a machine": "class Flow[T](StateMachine):\n    subject = Lamp\n"
    + OFF,
    "type parameter of a state": MACHINE
    + "    class Off[T](State):\n        initial = True\n",
    "type parameter of an action": "class Go[T](Action):\n    pass\n",
    "type parameter of a requirement": GOOD_REQ.replace("Low:", "Low[T]:"),
    "type parameter of a unit type": "class V[T](float):\n    pass\n",
    "type parameter of a guard": MACHINE
    + OFF
    + GOOD_GUARD.replace("def go(", "def go[T]("),
    "argument of on_entry": MACHINE
    + _off(
        "\n        @on_entry(1)\n        @staticmethod\n"
        "        def e(lamp: Lamp) -> None: ...\n"
    ),
    "keyword of on_exit": MACHINE
    + _off(
        "\n        @on_exit(foo=1)\n        @staticmethod\n"
        "        def e(lamp: Lamp) -> None: ...\n"
    ),
    "initial twice": MACHINE + "    class Off(State):\n        initial = True\n"
    "        initial = True\n",
    "initial true then false": MACHINE
    + "    class Off(State):\n        initial = True\n"
    "        initial = False\n",
    "initial with a wrong annotation": MACHINE
    + "    class Off(State):\n        initial: str = True\n",
    "default of a guard parameter": MACHINE
    + OFF
    + GOOD_GUARD.replace("lamp: Lamp)", "lamp: Lamp = None)"),
    "return annotation of a guard": MACHINE
    + OFF
    + GOOD_GUARD.replace("-> bool", "-> int"),
    "annotation of a guard parameter": MACHINE
    + OFF
    + GOOD_GUARD.replace("lamp: Lamp", "lamp: int"),
    "extra parameter of an entry action": MACHINE
    + _off(
        "\n        @on_entry\n        @staticmethod\n"
        "        def e(lamp: Lamp, y: int) -> None: ...\n"
    ),
    "default of a constraint parameter": HEADER.split("class Lamp")[0]
    + "class Lamp(Part):\n    level: attribute[int]\n\n\n"
    + '@requirement(id="R")\nclass Low:\n    subject = Lamp\n\n    @staticmethod\n'
    "    def constraint(lamp: Lamp = None) -> bool:\n        return lamp.level < 9\n",
    "return annotation of a constraint": '@requirement(id="R")\nclass Low:\n'
    "    subject = Lamp\n\n    @staticmethod\n"
    "    def constraint(lamp: Lamp) -> int:\n        return lamp.level < 9\n",
    "default of a port": "class A(Part):\n    x: Port[In, int] = 3\n",
    "second subject annotation": "class Flow(StateMachine):\n    subject = Lamp\n"
    "    subject: Lamp\n\n" + OFF,
    "duplicate base": "class A(Part, Part):\n    pass\n",
}


@pytest.mark.req("REQ-SRD-120")
@pytest.mark.req("REQ-SRD-122")
@pytest.mark.req("REQ-SRD-123")
@pytest.mark.req("REQ-SRD-124")
@pytest.mark.req("REQ-SRD-125")
@pytest.mark.req("REQ-RQR-035")
@pytest.mark.parametrize("body", list(BAD.values()), ids=list(BAD))
def test_f3_a_construct_that_was_dropped_is_an_error(body: str) -> None:
    """Example: `class A[T](Part)` is an error, not a silent loss of `[T]`."""
    # Given a model with one construct the reader used to drop silently
    source = HEADER + body

    # When it is read
    errors = _read(source)

    # Then at least one error reports it
    assert errors


GOOD = {
    "plain guard": MACHINE + OFF + GOOD_GUARD,
    "guard without annotations": MACHINE
    + OFF
    + GOOD_GUARD.replace("lamp: Lamp", "lamp").replace(" -> bool", ""),
    "entry action": MACHINE
    + _off(
        "\n        @on_entry\n        @staticmethod\n"
        "        def e(lamp: Lamp) -> None: ...\n"
    ),
    "entry action with an empty call": MACHINE
    + _off(
        "\n        @on_entry()\n        @staticmethod\n"
        "        def e(lamp: Lamp) -> None: ...\n"
    ),
    "initial with the bool annotation": MACHINE
    + "    class Off(State):\n        initial: bool = True\n",
    "a state without initial value": MACHINE
    + OFF
    + "    class On(State):\n        pass\n",
    "plain port": "class A(Part):\n    x: Port[In, int]\n",
    "requirement function": '@requirement(id="R")\nclass Low:\n'
    "    subject = Lamp\n\n    @staticmethod\n"
    "    def constraint(lamp: Lamp) -> bool:\n        return lamp.level < 9\n",
}


@pytest.mark.parametrize("body", list(GOOD.values()), ids=list(GOOD))
def test_f3_the_plain_forms_stay_accepted(body: str) -> None:
    """Example: a guard `def go(lamp: Lamp) -> bool` is still read without an error."""
    # Given a model written in the plain, supported form
    source = HEADER + body

    # When it is read
    errors = _read(source)

    # Then there is no error
    assert errors == []
