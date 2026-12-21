"""Checks of the structure reader for amendment A-29 (N-2.1, stage 1): members of a context.

A class marked `@usage` holds what a part class holds. The expected members are those the
reader gives for the same class without the mark; `# part` keeps the line numbers equal.
"""

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import ContextRef, NestedPart, SatisfyDecl, StructureModel
from snakeoil.reader import read_source

HEADER = (
    "from snakeoil import (\n"
    "    Action, Attribute, Conjugate, In, Out, Param, Part, Port, PortDef,\n"
    "    Requirement, connect, flow, perform, ref, satisfy, usage,\n"
    ")\n\n\n"
    "class Cmd(Attribute): ...\n\n\n"
    "class CmdPort(PortDef):\n"
    "    cmd: Port[Out, Cmd]\n\n\n"
    "class Run(Action):\n"
    "    class Send(Action):\n"
    "        cmd: Param[Out, Cmd]\n\n"
    "    class Take(Action):\n"
    "        cmd: In\n\n"
    "    cmd_flow = flow(Send.cmd, Take.cmd)\n\n\n"
    "run = Run()\n\n\n"
    "class Lamp(Part): ...\n\n\n"
)
BODY = (
    "class Context(Part):\n"
    "    class User(Part):\n"
    "        cmd_port: CmdPort\n"
    "        perform(run.Send, cmd=cmd_port.cmd)  # noqa: F821\n\n"
    "    class Device(Part):\n"
    "        cmd_port: Conjugate[CmdPort]\n\n"
    "    lamp: Lamp\n"
    "    link = connect(User.cmd_port, Device.cmd_port, perform=run.cmd_flow)\n"
)
SATISFY_HEAD = "class Stop(Requirement): ...\n\n\nlamp = Lamp()\n\n\n"


def read(body: str) -> tuple[StructureModel, Diagnostics, str]:
    source = HEADER + body
    diagnostics = Diagnostics()
    return read_source(source, "m.pyoil", diagnostics), diagnostics, source


def line_of(source: str, snippet: str) -> int:
    assert source.count(snippet) == 1, snippet
    return source[: source.index(snippet)].count("\n") + 1


def errors(diagnostics: Diagnostics) -> list[Problem]:
    return [p for p in diagnostics.problems if p.kind == "error"]


@pytest.mark.req("REQ-SRD-101")
def test_tc_srd_131_part_members_of_a_context_are_read_like_those_of_a_part() -> None:
    """TC-SRD-131: nested parts, ports, performs, members and connect in a context.

    Example: `@usage class Context(Part)` with `class User(Part)` inside.
    """
    # Given the same class with and without the mark
    marked, diagnostics, _ = read("@usage\n" + BODY)
    plain, plain_diagnostics, _ = read("# part\n" + BODY)

    # When both are read, the members of the context are those of the part class
    assert plain_diagnostics.problems == []
    assert diagnostics.problems == []
    (context,) = marked.contexts
    (part,) = [p for p in plain.parts if p.name == "Context"]
    assert context.members == part.members
    assert [p.name for p in marked.parts] == ["Lamp"]


@pytest.mark.req("REQ-SRD-101")
def test_tc_srd_132_mixed_members_keep_their_source_order() -> None:
    """TC-SRD-132: derivation forms and part members stay in source order.

    Example: a satisfy, a nested part and a reference.
    """
    # Given a context with the three in this order
    body = SATISFY_HEAD + (
        "@usage\nclass Context(Part):\n"
        '    stop = satisfy(Stop, by="lamp")\n\n'
        "    class User(Part): ...\n\n"
        "    lamp = ref(lamp)\n"
    )

    # When it is read
    model, diagnostics, _ = read(body)

    # Then three members in this order
    assert diagnostics.problems == []
    (context,) = model.contexts
    assert [type(m) for m in context.members] == [SatisfyDecl, NestedPart, ContextRef]


@pytest.mark.req("REQ-SRD-126")
@pytest.mark.parametrize(
    ("members", "name", "taken"),
    [
        (
            '    class Halt(Part): ...\n\n    Halt = satisfy(Stop, by="lamp")\n',
            "Halt",
            "    Halt = satisfy",
        ),
        ("    lamp: Lamp\n    lamp = ref(lamp)\n", "lamp", "    lamp = ref(lamp)"),
    ],
)
def test_tc_srd_133_a_taken_name_in_a_context_is_an_error(
    members: str, name: str, taken: str
) -> None:
    """TC-SRD-133: a part member and a derivation form cannot share a name.

    Example: `lamp: Lamp` beside `lamp = ref(lamp)`.
    """
    # Given a context with two members of one name
    # When it is read
    _, diagnostics, source = read(
        SATISFY_HEAD + "@usage\nclass Context(Part):\n" + members
    )

    # Then one error naming it, at the second of the two
    (error,) = errors(diagnostics)
    assert error.line == line_of(source, taken)
    assert name in error.message
