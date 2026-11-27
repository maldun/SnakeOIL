"""Regression tests for the findings of the slice 5 verification (verification-report-slice5.md).

Written before the fixes and seen red (F-1, F-2).
"""

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import (
    ActionDef,
    ActionFlow,
    ActionParam,
    ActionUsage,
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
    return read_source(HEADER + body, "m.pyio", diagnostics), diagnostics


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
    assert "    action region : Act;" in lines
    assert (
        "        perform region.a;" not in lines
    )  # inside the part the indent is deeper
    assert "            perform region.a;" in lines
    assert "            perform region.theFlow;" in lines
    assert not any("Region" in line and "perform" in line for line in lines)


def test_f1_all_capital_usage_names_agree_too() -> None:
    """F-1: a usage written `REGION` gives one name in the declaration and the perform.

    Example: both lines use `rEGION`.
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
    assert f"perform {name}.a;" in text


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
