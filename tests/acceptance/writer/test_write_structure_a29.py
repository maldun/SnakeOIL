"""Checks of the structure writer for amendment A-29 (N-3.1, stage 1): members of a context.

The expected text of a context is the text of the same class as a part definition, with
the header of a part usage.
"""

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.reader import read_source
from snakeoil.writer import write_structure

HEADER = (
    "from snakeoil import (\n"
    "    Action, Attribute, Conjugate, In, Out, Param, Part, Port, PortDef,\n"
    "    Requirement, attribute, connect, flow, perform, ref, satisfy, usage,\n"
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
    "    count: attribute[int]\n"
    "    link = connect(User.cmd_port, Device.cmd_port, perform=run.cmd_flow)\n"
)


def write(body: str) -> tuple[str, list[Problem]]:
    diagnostics = Diagnostics()
    model = read_source(HEADER + body, "m.pyoil", diagnostics)
    assert diagnostics.problems == []
    text = write_structure(model, diagnostics)
    return text, diagnostics.problems


@pytest.mark.req("REQ-SWR-063")
def test_tc_swr_069_a_context_is_written_like_a_part_definition() -> None:
    """TC-SWR-069: only the header differs between the usage and the definition.

    Example: `part context {` for `part def Context {`.
    """
    # Given the same class with and without the mark
    usage_text, usage_problems = write("@usage\n" + BODY)
    part_text, part_problems = write("# part\n" + BODY)

    # When both are written
    assert usage_problems == part_problems == []

    # Then the texts differ in the header line only
    assert "part def Context {" in part_text
    assert usage_text == part_text.replace("part def Context {", "part Context {")


@pytest.mark.req("REQ-SWR-063")
def test_tc_swr_070_mixed_members_are_written_in_source_order() -> None:
    """TC-SWR-070: satisfy, nested part and reference in this order.

    Example: `satisfy requirement stop` before `part user`.
    """
    # Given a context with the three
    body = (
        "class Stop(Requirement): ...\n\n\n"
        "lamp = Lamp()\n\n\n"
        "@usage\nclass Context(Part):\n"
        '    stop = satisfy(Stop, by="lamp")\n\n'
        "    class User(Part): ...\n\n"
        "    lamp = ref(lamp)\n"
    )

    # When it is written
    text, problems = write(body)

    # Then the three appear in this order inside the context
    assert problems == []
    inside = text[text.index("part Context {") :]
    places = [
        inside.index(s)
        for s in ("satisfy requirement stop", "part User", "ref :>> lamp;")
    ]
    assert places == sorted(places)


@pytest.mark.req("REQ-SWR-064")
def test_tc_swr_071_members_of_a_context_with_different_names_are_two_members() -> None:
    """TC-SWR-071: names that differ in the model stay two names (A-57).

    Example: `max_safe` and `maxSafe` in one context are two members, no error.
    """
    # Given a context with two names that differ only in the use of underscores
    body = "@usage\nclass Context(Part):\n    max_safe: attribute[int]\n    maxSafe: attribute[int]\n"

    # When it is written
    text, problems = write(body)

    # Then there is no error and both names are written
    assert [p for p in problems if p.kind == "error"] == []
    assert "max_safe" in text and "maxSafe" in text
