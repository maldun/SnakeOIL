"""Regression tests for the findings of the slice 5 verification (verification-report-slice5.md).

Written before the fixes and seen red (F-1, F-2).
"""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import (
    ActionDef,
    ActionFlow,
    ActionParam,
    ActionUsage,
    AttributeType,
    Interface,
    NestedAction,
    NestedPart,
    PartDef,
    Perform,
    PortUsage,
    StructureModel,
)
from snakeoil.reader import read_source
from snakeoil.writer import write_structure

HEADER = (
    "from snakeoil import (\n"
    "    Action, Attribute, Conjugate, In, Out, Param, Part, Port, PortDef, connect, flow, perform\n"
    ")\n\n\n"
    "class Cmd(Attribute): ...\n\n\n"
    "class CmdPort(PortDef):\n    cmd: Port[Out, Cmd]\n\n\n"
    "class Act(Action):\n"
    "    class A(Action):\n        cmd: Param[Out, Cmd]\n\n"
    "    class B(Action):\n        cmd: Param[In, Cmd]\n\n"
    "    the_flow = flow(A.cmd, B.cmd)\n\n\n"
)


def read(body: str) -> tuple[StructureModel, Diagnostics]:
    diagnostics = Diagnostics()
    return read_source(HEADER + body, "m.pyoil", diagnostics), diagnostics


def test_f1_usage_names_are_the_same_in_the_declaration_and_in_performs() -> None:
    """F-1: an action usage written `Region` is declared and performed with one name.

    Example: `action region : Act;`, `perform region.a;` and `perform region.theFlow;`.
    """
    # Given a usage named Region, a part that performs it and an interface that performs a flow
    model = StructureModel(
        "m",
        parts=[
            PartDef(
                "Room",
                1,
                [
                    NestedPart(
                        "P",
                        2,
                        [
                            PortUsage("port", "CmdPort", False, 3),
                            Perform("Region", "A", [], 4),
                        ],
                    ),
                    NestedPart("Q", 5, [PortUsage("port", "CmdPort", True, 6)]),
                    Interface(
                        "link",
                        (("P", "port"), ("Q", "port")),
                        7,
                        ("Region", "the_flow"),
                    ),
                ],
            )
        ],
        action_defs=[
            ActionDef(
                "Act",
                8,
                [
                    NestedAction("A", 9, [ActionParam("cmd", "out", None, 10)]),
                    NestedAction("B", 11, [ActionParam("cmd", "in", None, 12)]),
                    ActionFlow("the_flow", (("A", "cmd"), ("B", "cmd")), 13),
                ],
            )
        ],
        action_usages=[ActionUsage("Region", "Act", 14)],
    )

    # When it is written
    diagnostics = Diagnostics()
    text = write_structure(model, diagnostics)

    # Then the usage has one name everywhere
    assert diagnostics.problems == []
    lines = text.splitlines()
    assert "    action Region : Act;" in lines
    assert (
        "        perform Region.A;" not in lines
    )  # inside the part the indent is deeper
    assert "            perform Region.A;" in lines
    assert "            perform Region.the_flow;" in lines
    assert not any("region" in line.lower() and "Region" not in line for line in lines)


def test_f1_all_capital_usage_names_agree_too() -> None:
    """F-1: a usage written `REGION` gives one name in the declaration and the perform.

    Example: both lines use `REGION`.
    """
    # Given a usage REGION and a perform of it
    model = StructureModel(
        "m",
        parts=[
            PartDef("Room", 1, [NestedPart("P", 2, [Perform("REGION", "A", [], 3)])])
        ],
        action_defs=[ActionDef("Act", 4, [NestedAction("A", 5, [])])],
        action_usages=[ActionUsage("REGION", "Act", 6)],
    )

    # When it is written
    text = write_structure(model, Diagnostics())

    # Then declaration and perform use the same name
    declared = next(
        x for x in text.splitlines() if x.startswith("    action ") and ": Act" in x
    )
    name = declared.split()[1]
    assert f"perform {name}.A;" in text


PART = (
    "class Room(Part):\n"
    "    class P(Part):\n        port: CmdPort\n        {perform}\n\n"
    "    class Q(Part):\n        port: Conjugate[CmdPort]\n\n"
    "    {more}\n"
)


def test_f2_a_repeated_binding_keyword_is_an_error() -> None:
    """F-2: `perform(act.A, cmd=port.cmd, cmd=port.cmd)` is not valid Python and an error here.

    Example: one error naming `cmd`, no perform in the model.
    """
    # Given a perform with the same keyword twice (ast.parse accepts it only as a syntax error)
    body = "act = Act()\n\n\n" + PART.replace(
        "{perform}", "perform(act.A, cmd=port.cmd, cmd=port.cmd)"
    ).replace("{more}", "")

    # When it is read
    model, diagnostics = read(body)

    # Then the problem is reported and nothing is written for it
    assert [p.kind for p in diagnostics.problems] == ["error"]
    performs = [
        m
        for part in model.parts
        for n in part.members
        if isinstance(n, NestedPart)
        for m in n.members
        if isinstance(m, Perform)
    ]
    assert performs == []


def test_f2_a_second_perform_keyword_in_connect_is_an_error() -> None:
    """F-2: `connect(P.port, Q.port, perform=act.the_flow, perform=act.the_flow)` is an error.

    Example: one error naming the interface, no interface read.
    """
    # Given a connect with two perform keywords
    link = "link = connect(P.port, Q.port, perform=act.the_flow, perform=act.the_flow)"
    body = "act = Act()\n\n\n" + PART.replace("{perform}", "pass").replace(
        "{more}", link
    )

    # When it is read
    model, diagnostics = read(body)

    # Then there is an error and the interface is not read with a perform
    assert [p.kind for p in diagnostics.problems] == ["error"]
    interfaces = [m for m in model.parts[0].members if isinstance(m, Interface)]
    assert [i.perform for i in interfaces if i.perform] == []


@pytest.mark.req("REQ-SWR-029")
def test_f3_an_action_usage_against_a_package_definition_is_an_error() -> None:
    """TC-SWR-032, F-3: the usage `glow` and the attribute definition `glow` share the package namespace.

    Example: one error naming both; a usage named like its own class (`act9 = act9()`) too. Scenario TC-SWR-032.
    """
    # Given a usage with the name of an attribute definition and one with the name of its class
    model = StructureModel(
        "m",
        attribute_types=[AttributeType("glow", 1)],
        action_defs=[ActionDef("G", 2, []), ActionDef("act9", 3, [])],
        action_usages=[ActionUsage("glow", "G", 4), ActionUsage("act9", "act9", 5)],
    )

    # When it is written
    diagnostics = Diagnostics()
    write_structure(model, diagnostics)

    # Then each clash is one error naming both source names
    errors = [p for p in diagnostics.problems if p.kind == "error"]
    assert len(errors) == 2
    assert sorted(p.line for p in errors) == [4, 5]


@pytest.mark.req("REQ-SWR-012")
def test_f4_reserved_names_of_action_members_give_warnings() -> None:
    """TC-SWR-033, F-4: `start` as a parameter and `self` as a nested action warn, like part members.

    Example: two warnings, one per name, at their lines.
    """
    # Given an action with reserved member names
    model = StructureModel(
        "m",
        action_defs=[
            ActionDef(
                "A",
                1,
                [
                    ActionParam("start", "in", None, 2),
                    NestedAction("self", 3, [ActionParam("start", "out", None, 4)]),
                ],
            )
        ],
    )

    # When it is written
    diagnostics = Diagnostics()
    write_structure(model, diagnostics)

    # Then there is a warning for each reserved name and no error
    problems = diagnostics.problems
    assert [p.kind for p in problems] == ["warning"] * 3
    assert sorted(p.line for p in problems) == [2, 3, 4]


@pytest.mark.req("REQ-SRD-031")
def test_f5_a_part_class_is_no_parameter_type() -> None:
    """TC-SRD-042, F-5: `Param[In, Lamp]` with Lamp a part is an error; attribute and unit types stay valid.

    Example: one error naming Lamp at the parameter line; the scalar `float` is accepted.
    """
    # Given an action with a part-typed and a float-typed parameter
    source = (
        "from snakeoil import Action, In, Param, Part\n\n\n"
        "class Lamp(Part): ...\n\n\n"
        "class A(Action):\n"
        "    lamp: Param[In, Lamp]\n"
        "    level: Param[In, float]\n"
    )

    # When it is read
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyoil", diagnostics)

    # Then the part type is an error and the float parameter is read
    assert [(p.kind, p.name, p.line) for p in diagnostics.problems] == [
        ("error", "Lamp", 8)
    ]
    params = [m for m in model.action_defs[0].members if isinstance(m, ActionParam)]
    assert [p.name for p in params] == ["level"]


@pytest.mark.req("REQ-SRD-038")
def test_f8_a_malformed_flow_end_is_reported_once() -> None:
    """TC-SRD-044, F-8: `flow(A, B)` gives one error at its line, not one per end.

    Example: one error naming the flow `bad`.
    """
    # Given an action class with a flow whose ends are no parameters
    source = (
        "from snakeoil import Action, Out, flow\n\n\n"
        "class Act(Action):\n"
        "    class A(Action):\n        p: Out\n\n"
        "    class B(Action):\n        p: Out\n\n"
        "    bad = flow(A, B)\n"
    )

    # When it is read
    diagnostics = Diagnostics()
    read_source(source, "m.pyoil", diagnostics)

    # Then the error is reported once
    assert [(p.kind, p.name, p.line) for p in diagnostics.problems] == [
        ("error", "bad", 11)
    ]


@pytest.mark.req("REQ-SRD-031")
def test_f8_a_default_on_a_parameter_is_an_error() -> None:
    """TC-SRD-043, F-8: `p: Param[In, Cmd] = 3` is an error naming p, like a default on a port feature.

    Example: one error naming p at its line; the parameter is not read.
    """
    # Given a parameter with a default value
    source = (
        "from snakeoil import Action, Attribute, In, Param\n\n\n"
        "class Cmd(Attribute): ...\n\n\n"
        "class A(Action):\n"
        "    p: Param[In, Cmd] = 3\n"
        "    q: In\n"
    )

    # When it is read
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyoil", diagnostics)

    # Then the default is an error and only q is read
    assert [(p.kind, p.name, p.line) for p in diagnostics.problems] == [
        ("error", "p", 8)
    ]
    params = [m for m in model.action_defs[0].members if isinstance(m, ActionParam)]
    assert [p.name for p in params] == ["q"]


@pytest.mark.req("REQ-SRD-004")
def test_o1_a_bare_scalar_member_is_an_error() -> None:
    """TC-SRD-046, O-1: `q: float`, `t: Celsius` (unit type) and `g: Glow` (attribute definition) in a part are errors.

    Example: one error each naming the member; `lamp: Lamp` and `r: attribute[float]` stay valid.
    """
    # Given a part with bare scalar, unit type and attribute definition members and valid ones
    source = (
        "from snakeoil import Attribute, Part, attribute\n\n\n"
        "class Celsius(float):\n    pass\n\n\n"
        "class Glow(Attribute): ...\n\n\n"
        "class Lamp(Part): ...\n\n\n"
        "class Room(Part):\n"
        "    q: float\n"
        "    t: Celsius\n"
        "    g: Glow\n"
        "    lamp: Lamp\n"
        "    r: attribute[float]\n"
    )

    # When it is read
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyoil", diagnostics)

    # Then each bare member is an error and the valid members are read
    assert [(p.kind, p.name, p.line) for p in diagnostics.problems] == [
        ("error", "q", 15),
        ("error", "t", 16),
        ("error", "g", 17),
    ]
    room = next(p for p in model.parts if p.name == "Room")
    assert [m.name for m in room.members if hasattr(m, "name")] == ["lamp", "r"]


@pytest.mark.req("REQ-SRD-032")
def test_f8_a_flow_end_that_comes_after_the_flow_is_an_error() -> None:
    """TC-SRD-045: a flow end naming a nested action defined after the flow is an error.

    Example: one error naming C at the line of the flow; no flow is read.
    """
    # Given a flow whose first end names a nested action that comes later in the class body
    source = (
        "from snakeoil import Action, In, Out, flow\n\n\n"
        "class Act(Action):\n"
        "    class B(Action):\n        p: In\n\n"
        "    late = flow(C.p, B.p)\n\n"
        "    class C(Action):\n        p: Out\n"
    )

    # When it is read
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyoil", diagnostics)

    # Then there is one error naming C at the flow's line and no flow
    assert [(p.kind, p.name, p.line) for p in diagnostics.problems] == [
        ("error", "C", 8)
    ]
    assert [m for m in model.action_defs[0].members if isinstance(m, ActionFlow)] == []
