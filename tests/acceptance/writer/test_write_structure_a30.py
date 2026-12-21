"""Checks of the writers for amendment A-30 (stage 1): the output keeps the file's order."""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_requirements, read_source
from snakeoil.writer import write_structure

MIXED = '''from snakeoil import (
    Attribute, Part, State, StateMachine, attribute, comment, port, requirement,
)

comment("first")


class Engine(Part):
    on: attribute[bool]


comment("second", about=Engine)

Motor = Engine


@requirement(id="R-1")
class Running:
    """The engine runs."""

    subject = Engine


class Mass(Attribute): ...


class Flow(StateMachine):
    subject = Engine

    class Off(State):
        initial = True


class Wheel(Part):
    @port
    def turn(self, mass: Mass) -> Mass:
        raise NotImplementedError


comment("last")
'''
# one mark per written element of MIXED, in its order; the port definition precedes its owner
MARKS = [
    "first",
    "part def Engine",
    "second",
    "alias Motor",
    "requirement def <'R-1'>",
    "attribute def Mass",
    "state def Flow",
    "port def",
    "part def Wheel",
    "last",
]

MACHINE = """from snakeoil import Part, State, StateMachine, attribute, transition


class Lamp(Part):
    on: attribute[bool]


class Flow(StateMachine):
    subject = Lamp

    class Off(State):
        initial = True

    @transition(Off, Off)
    @staticmethod
    def stay(lamp: Lamp) -> bool:
        return lamp.on

    class Lit(State):
        pass

    @transition(Lit, Off)
    @staticmethod
    def back(lamp: Lamp) -> bool:
        return not lamp.on
"""


def places(source: str, marks: list[str]) -> list[int]:
    diagnostics = Diagnostics()
    structure = read_source(source, "m.pyoil", diagnostics)
    requirements = read_requirements(source, "m.pyoil", structure, diagnostics)
    text = write_structure(structure, diagnostics, requirements, "m.pyoil")
    assert [p for p in diagnostics.problems if p.kind == "error"] == []
    assert [text.count(mark) for mark in marks] == [1] * len(marks)
    return [text.index(mark) for mark in marks]


@pytest.mark.req("REQ-SWR-065")
def test_tc_swr_072_elements_of_all_kinds_keep_their_order() -> None:
    """TC-SWR-072: the package elements are written in the order of the file.

    Example: a requirement between an alias and an attribute definition.
    """
    # Given a model that mixes the kinds
    # When it is written
    found = places(MIXED, MARKS)

    # Then the elements appear in the order of the file
    assert found == sorted(found)


@pytest.mark.req("REQ-SWR-065")
def test_tc_swr_073_states_and_transitions_keep_their_order() -> None:
    """TC-SWR-073: a transition written between two states stays between them.

    Example: `state off`, `transition stay`, `state lit`, `transition back`.
    """
    # Given a machine that mixes states and transitions
    # When it is written
    found = places(
        MACHINE,
        [
            "ref _Lamp : Lamp;",
            "entry; then Off;",
            "state Off;",
            "transition stay",
            "state Lit;",
            "transition back",
        ],
    )

    # Then the reference and the entry come first, then the members in file order
    assert found == sorted(found)
