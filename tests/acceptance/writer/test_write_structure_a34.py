"""Checks of the structure writer for amendment A-34 (stage 1): the rest of the hidden names.

Findings H-1, H-2 and L-2 of verification-report-a30-a32.md.
"""

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.reader import read_source
from snakeoil.writer import write_structure

HEADER = (
    "from snakeoil import (\n"
    "    Action, Attribute, Derivation, Derived, In, Original, Out, Param, Part, Port,\n"
    "    PortDef, Requirement, attribute, perform, satisfy, usage,\n"
    ")\n"
    "from snakeoil.lib import isq\n\n\n"
    "class Stop(Requirement): ...\n\n\n"
    "class Go(Requirement): ...\n\n\n"
    "class Split(Derivation):\n"
    "    a: Original[Stop]\n"
    "    b: Derived[Go]\n\n\n"
    "class Lamp(Part): ...\n\n\n"
    "class Box(Part):\n"
    "    sub: Lamp\n\n\n"
    "lamp = Lamp()\n\n\n"
    "box = Box(sub=Lamp())\n\n\n"
)
CONTEXT = "@usage\nclass Ctx(Part):\n"


def problems_of(body: str) -> list[Problem]:
    diagnostics = Diagnostics()
    model = read_source(HEADER + body, "m.pyoil", diagnostics)
    assert diagnostics.problems == []
    write_structure(model, diagnostics)
    return diagnostics.problems


def one_error(body: str, member: str) -> None:
    (error,) = [p for p in problems_of(body) if p.kind == "error"]
    assert f"'{member}" in error.message


@pytest.mark.req("REQ-SWR-066")
@pytest.mark.parametrize(
    ("body", "member"),
    [
        (CONTEXT + '    lamp = satisfy(Stop, by="lamp")\n', "lamp"),
        (CONTEXT + '    box = satisfy(Stop, by="box.sub")\n', "box"),
        (
            CONTEXT + '    Stop = satisfy(Stop, by="lamp")\n'
            '    other = satisfy(Stop, by="lamp")\n',
            "Stop",
        ),
        (
            CONTEXT + '    s = satisfy(Stop, by="lamp")\n'
            '    g = satisfy(Go, by="lamp")\n    Split = Split(a=s, b=g)\n',
            "Split",
        ),
    ],
    ids=["own path", "path start", "requirement", "derivation"],
)
def test_tc_swr_081_a_satisfy_or_derivation_member_may_not_hide(
    body: str, member: str
) -> None:
    """TC-SWR-081: satisfy and named derivation members hide like others.

    Example: `lamp = satisfy(Stop, by="lamp")` would satisfy by itself.
    """
    one_error(body, member)


@pytest.mark.req("REQ-SWR-066")
@pytest.mark.parametrize(
    ("body", "member"),
    [
        (
            "class Room(Part):\n    Real: attribute[int]\n    speed: attribute[float]\n",
            "Real",
        ),
        (
            (
                "class Base(Part):\n    Lamp: attribute[int]\n\n\n"
                "class Car(Base):\n    light: Lamp\n"
            ),
            "Lamp",
        ),
        (
            "class Room(Part):\n    ISQ: Lamp\n    t: attribute[isq.TorqueValue]\n",
            "ISQ",
        ),
        (
            "class Room(Part):\n    Room_p_Port: attribute[int]\n    p: Port[In, int]\n",
            "Room_p_Port",
        ),
    ],
    ids=["scalar type", "inherited", "library", "generated port"],
)
def test_tc_swr_082_a_member_may_not_hide_a_written_name(
    body: str, member: str
) -> None:
    """TC-SWR-082: the names compared are those of the SysML text, inherited ones too.

    Example: `Real: attribute[int]` beside `speed: attribute[float]`.
    """
    one_error(body, member)


@pytest.mark.req("REQ-SWR-066")
@pytest.mark.parametrize(
    ("body", "member"),
    [
        ("class P(PortDef):\n    Integer: Port[Out, int]\n", "Integer"),
        (
            "class V(Attribute):\n    Real: attribute[int]\n    x: attribute[float]\n",
            "Real",
        ),
        (
            (
                "class D(Action):\n    class Step(Action):\n"
                "        Real: Param[In, float]\n"
            ),
            "Real",
        ),
        (
            (
                "class Room(Part):\n    class Inner(Part):\n        x: Lamp\n\n"
                "    Lamp: attribute[int]\n"
            ),
            "Lamp",
        ),
        (
            (
                "class engine(Part): ...\n\n\nclass Rig(Part):\n    e: engine\n"
                "    f: Lamp\n\n\nrig = Rig(e=engine(), engine=Lamp())\n"
            ),
            "engine",
        ),
    ],
    ids=["port definition", "attribute definition", "action", "nested", "usage"],
)
def test_tc_swr_083_no_body_may_hide_a_name_it_uses(body: str, member: str) -> None:
    """TC-SWR-083: the rule holds for every body, not only parts and contexts.

    Example: a port definition feature `Integer: Port[Out, int]`.
    """
    one_error(body, member)


@pytest.mark.req("REQ-SWR-066")
def test_tc_swr_084_a_parameter_may_not_hide_the_port_it_is_bound_to() -> None:
    """TC-SWR-084: inside a perform the parameter's name means the parameter.

    Example: `perform(a.B, mp=mp.m)`.
    """
    # Given: a part with a port `mp` and a perform that binds the parameter `mp` to it
    body = (
        "class Msg(Attribute): ...\n\n\n"
        "class MPort(PortDef):\n    m: Port[Out, Msg]\n\n\n"
        "class A(Action):\n    class B(Action):\n        mp: Param[Out, Msg]\n\n\n"
        "a = A()\n\n\n"
        "class Room(Part):\n    mp: MPort\n    perform(a.B, mp=mp.m)  # noqa: F821\n"
    )

    # When: it is written / Then: one error names the member
    one_error(body, "mp")


@pytest.mark.req("REQ-SWR-066")
def test_tc_swr_085_names_that_are_not_written_hide_nothing() -> None:
    """TC-SWR-085: the Python name of a type is not the name in the text.

    Example: `float: attribute[int]` beside `speed: attribute[float]`, written `Real`.
    """
    body = "class Room(Part):\n    float: attribute[int]\n    speed: attribute[float]\n"

    assert [p for p in problems_of(body) if p.kind == "error"] == []
