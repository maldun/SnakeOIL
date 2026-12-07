# SPDX-License-Identifier: LGPL-3.0-or-later
"""Finding F-6 of verification-report-a24-a25.md: cases no check asserted (mutation survivors)."""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_requirements, read_source

HEADER = (
    "import snakeoil\n"
    "from snakeoil import (\n"
    "    Part, PortDef, State, StateMachine, abstract, attribute, on_entry, public,\n"
    "    requirement, transition,\n"
    ")\n\n\n"
    "class Lamp(Part):\n    level: attribute[int]\n\n\n"
)
MACHINE = "class Flow(StateMachine):\n    subject = Lamp\n\n"
OFF = "    class Off(State):\n        initial = True\n"
REQ = '@requirement(id="R")\nclass Low:\n    subject = Lamp\n    constraint = lambda lamp: lamp.level < 9\n'


def _read(body: str) -> list[tuple[str, str]]:
    source = HEADER + body
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyio", diagnostics)
    read_requirements(source, "m.pyio", model, diagnostics)
    return [(p.kind, p.message) for p in diagnostics.problems]


def test_f6_public_on_a_port_definition_is_read_without_a_message() -> None:
    """Example: `@public class Gate(PortDef)` is fine."""
    # Given a public port definition
    # When it is read
    problems = _read("@public\nclass Gate(PortDef):\n    pass\n")

    # Then there is no problem
    assert problems == []


@pytest.mark.parametrize("mark", ["abstract", "public"])
def test_f6_a_class_mark_on_a_requirement_class_is_one_error(mark: str) -> None:
    """Example: `@abstract` above `@requirement` is reported once, by the structure reader."""
    # Given a requirement class with a class mark
    # When it is read
    problems = _read(f"@{mark}\n" + REQ)

    # Then there is exactly one error
    assert [kind for kind, _ in problems] == ["error"]


def test_f6_a_requirement_decorator_on_a_part_is_one_error() -> None:
    """Example: `@requirement(id="R") class P(Part)` does not add a decorator error to its own."""
    # Given a part class with a requirement decorator
    # When it is read
    problems = _read('@requirement(id="R")\nclass P(Part):\n    pass\n')

    # Then the errors do not name the requirement decorator as undefined
    assert not [m for _, m in problems if "'@requirement'" in m and "not defined" in m]


def test_f6_a_call_decorator_is_shown_without_its_arguments() -> None:
    """Example: `@final(1)` is named `@final` in the message."""
    # Given a part with an undefined decorator that has an argument
    # When it is read
    problems = _read("@final(1)\nclass P(Part):\n    pass\n")

    # Then the message shows the name only
    assert [m for _, m in problems if "'@final'" in m]
    assert not [m for _, m in problems if "final(1)" in m]


def test_f6_an_ellipsis_is_no_problem_but_another_constant_is() -> None:
    """Example: `...` after the members is accepted; a bare `5` is an error."""
    # Given a requirement class ending in `...` and one ending in a number
    fine = _read(REQ + "    ...\n")
    bad = _read(REQ + "    5\n")

    # When both are read, then only the number is reported
    assert [kind for kind, _ in fine if kind == "error"] == []
    assert [kind for kind, _ in bad if kind == "error"] == ["error"]


def test_f6_an_async_method_without_a_mark_names_the_missing_mark() -> None:
    """Example: `async def go` in a machine says it has no `@transition`; in a state, `@on_entry or @on_exit`."""
    # Given an unmarked async method in a machine and one in a state
    machine = _read(
        MACHINE + OFF + "\n    async def go(lamp: Lamp) -> bool:\n        return True\n"
    )
    state = _read(MACHINE + OFF + "\n        async def e(lamp: Lamp) -> None: ...\n")

    # When both are read, then each message names the marks of its place
    assert [m for _, m in machine if "no @transition" in m]
    assert [m for _, m in state if "no @on_entry or @on_exit" in m]


def test_f6_an_unmarked_method_message_names_the_method_and_the_mark() -> None:
    """Example: `def go` in a machine reads 'the method 'go' is not read: it has no @transition'."""
    # Given an unmarked method in a machine
    # When it is read
    problems = _read(
        MACHINE
        + OFF
        + "\n    @staticmethod\n    def go(lamp: Lamp) -> bool:\n        return True\n"
    )

    # Then the message says so
    assert ("error", "the method 'go' is not read: it has no @transition") in problems


def test_f6_an_entry_action_in_a_machine_is_one_error() -> None:
    """Example: `@on_entry` on a machine method says only that entry actions belong in a state."""
    # Given a marked entry action in the machine body
    # When it is read
    problems = _read(
        MACHINE
        + OFF
        + "\n    @on_entry\n    @staticmethod\n    def e(lamp: Lamp) -> None: ...\n"
    )

    # Then there is exactly one error
    assert [kind for kind, _ in problems] == ["error"]
    assert "belong in a state" in problems[0][1]


def test_f6_a_transition_that_is_also_an_entry_action_is_one_error() -> None:
    """Example: `@on_entry` and `@transition` on one machine method give the one placement error."""
    # Given a method with both marks in a machine
    # When it is read
    problems = _read(
        MACHINE
        + OFF
        + "\n    @on_entry\n    @transition(Off, Off)\n    @staticmethod\n"
        "    def e(lamp: Lamp) -> bool:\n        return True\n"
    )

    # Then exactly one error reports it
    assert [kind for kind, _ in problems] == ["error"]
