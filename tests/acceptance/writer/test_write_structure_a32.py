"""Checks of the structure writer for amendment A-32 (stage 1): names inside a body.

A member hides a package element of the same name in the SysML text, so a statement in the
same body would mean the member. The second half pins behaviour of A-29 that no check saw.
"""

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.reader import read_source
from snakeoil.writer import write_structure

HEADER = (
    "from snakeoil import (\n"
    "    Action, Attribute, In, Many, Out, Param, Part, Port, PortDef, Requirement,\n"
    "    flow, perform, port, ref, satisfy, subsets, usage,\n"
    ")\n\n\n"
    "class Run(Action):\n"
    "    class Send(Action): ...\n\n\n"
    "run = Run()\n\n\n"
    "class Lamp(Part): ...\n\n\n"
    "class Box(Part):\n"
    "    sub: Lamp\n\n\n"
    "class Stop(Requirement): ...\n\n\n"
    "lamp = Lamp()\n\n\n"
    "holder = Box(sub=Lamp())\n\n\n"
)
CONTEXT = "@usage\nclass Context(Part):\n"


def write(body: str) -> tuple[str, list[Problem]]:
    diagnostics = Diagnostics()
    model = read_source(HEADER + body, "m.pyoil", diagnostics)
    assert diagnostics.problems == []
    text = write_structure(model, diagnostics)
    return text, diagnostics.problems


def one_error(body: str, *names: str) -> None:
    _, problems = write(body)
    (error,) = [p for p in problems if p.kind == "error"]
    for name in names:
        assert name in error.message


@pytest.mark.req("REQ-SWR-066")
@pytest.mark.parametrize(
    ("members", "name"),
    [
        ('    lamp: Lamp\n    stop = satisfy(Stop, by="lamp")\n', "lamp"),
        (
            (
                "    class holder(Part):\n        lamp_b: Lamp\n\n"
                '    stop = satisfy(Stop, by="holder.sub")\n'
            ),
            "holder",
        ),
    ],
)
def test_tc_swr_074_a_member_may_not_capture_a_satisfy_path(
    members: str, name: str
) -> None:
    """TC-SWR-074: a member named like the start of a `by` path is an error.

    Example: `lamp: Lamp` beside `satisfy(Stop, by="lamp")`.
    """
    # Given a context with a member that hides the start of the path
    # When it is written, then one error naming the member
    one_error(CONTEXT + members, name)


@pytest.mark.req("REQ-SWR-066")
@pytest.mark.parametrize(
    ("body", "name"),
    [
        (CONTEXT + '    Stop: Lamp\n    s = satisfy(Stop, by="lamp")\n', "Stop"),
        (CONTEXT + "    run: Lamp\n    perform(run.Send)\n", "run"),
        ("class Room(Part):\n    run: Lamp\n    perform(run.Send)\n", "run"),
        (
            CONTEXT
            + "    class Inner(Part):\n        perform(run.Send)\n\n    run: Lamp\n",
            "run",
        ),
    ],
)
def test_tc_swr_075_a_member_may_not_hide_a_definition_or_action_usage(
    body: str, name: str
) -> None:
    """TC-SWR-075: a member named like an element used in its body or below is an error.

    Example: `run: Lamp` beside `perform(run.Send)`, in a part or a context.
    """
    # Given a body with the hiding member
    # When it is written, then one error naming it
    one_error(body, name)


@pytest.mark.req("REQ-SWR-066")
def test_tc_swr_076_names_that_hide_nothing_are_accepted() -> None:
    """TC-SWR-076: a reference and an unused name are no error.

    Example: `lamp = ref(lamp)` beside `by="lamp"`.
    """
    # Given a reference used by a path and a member named like an element not used there
    body = (
        CONTEXT + "    lamp = ref(lamp)\n" + '    s = satisfy(Stop, by="lamp")\n'
        "    holder: Lamp\n"
    )

    # When it is written
    _, problems = write(body)

    # Then no problem
    assert problems == []


@pytest.mark.req("REQ-SWR-064")
def test_tc_swr_077_reserved_names_in_a_context_are_warnings() -> None:
    """TC-SWR-077: a member of a context with a library name is warned about.

    Example: a member `start`.
    """
    # Given the same member in a part class and in a context
    _, in_part = write("class Room(Part):\n    start: Lamp\n")
    _, in_context = write(CONTEXT + "    start: Lamp\n")

    # Then both give the same kind of warning about it
    assert [p.kind for p in in_part] == ["warning"]
    assert [p.kind for p in in_context] == ["warning"]


@pytest.mark.req("REQ-SWR-063")
def test_tc_swr_078_a_port_method_in_a_context_gets_its_definition() -> None:
    """TC-SWR-078: the port definition of a `@port` method is written before the context.

    Example: `port def ContextTurnPort`.
    """
    # Given a context with a port method
    body = (
        CONTEXT + "    @port\n    def turn(self, on: bool) -> bool:\n"
        "        raise NotImplementedError\n"
    )

    # When it is written
    text, problems = write(body)

    # Then the definition comes before the usage that names it
    assert problems == []
    assert text.count("port def Context_turn_Port") == 1
    assert text.index("port def Context_turn_Port") < text.index("part Context {")


@pytest.mark.req("REQ-SWR-064")
def test_tc_swr_079_nested_members_of_a_context_with_different_names_are_two_members() -> (
    None
):
    """TC-SWR-079: the nested members of a context are checked like those of a part.

    Example: `max_safe` and `maxSafe` in a nested part are two names, no error (A-57).
    """
    # Given a context with a nested part whose members differ in the use of underscores
    body = CONTEXT + (
        "    class Inner(Part):\n        max_safe: Lamp\n        maxSafe: Lamp\n"
    )

    # When it is written
    _, problems = write(body)

    # Then there is no error
    assert [p for p in problems if p.kind == "error"] == []


@pytest.mark.req("REQ-SRD-101")
def test_tc_swr_080_subsets_in_a_context_is_written_and_checked() -> None:
    """TC-SWR-080: `subsets` of a context member is written, an unknown target reported.

    Example: `eng: Lamp = subsets("parts")`.
    """
    # Given a context with a subsetting member
    body = CONTEXT + '    parts: Many[Lamp]\n    eng: Lamp = subsets("parts")\n'

    # When it is written
    text, problems = write(body)

    # Then the clause is there
    assert problems == []
    assert "part eng : Lamp subsets parts;" in text

    # And an unknown target is an error of the reader
    diagnostics = Diagnostics()
    read_source(
        HEADER + CONTEXT + '    eng: Lamp = subsets("nothing")\n',
        "m.pyoil",
        diagnostics,
    )
    assert [p.kind for p in diagnostics.problems] == ["error"]
