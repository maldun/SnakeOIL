"""Checks of the behavior reader for amendment A-24 (N-2, N-2.3, stage 1): lost constructs.

Finding G-1 of the second verification of G-MVP: states inside states, methods without their
mark and other members of machines and states vanished without a message. Expected line
numbers are found with `line_of`. Problems are asserted by kind, line and names.
"""

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.reader import read_source

HEADER = (
    "from typing import final\n\n"
    "from snakeoil import (\n"
    "    Part, State, StateMachine, attribute, on_entry, on_exit, transition,\n"
    ")\n\n\n"
    "class Lamp(Part):\n    level: attribute[int]\n\n\n"
)
FLOW = "class Flow(StateMachine):\n    subject = Lamp\n\n"
OFF = "    class Off(State):\n        initial = True\n\n"
ON = "    class On(State):\n"


def read(body: str) -> tuple[list[Problem], str]:
    source = HEADER + body
    diagnostics = Diagnostics()
    read_source(source, "m.pyoil", diagnostics)
    return diagnostics.problems, source


def line_of(source: str, snippet: str) -> int:
    assert source.count(snippet) == 1, snippet
    return source[: source.index(snippet)].count("\n") + 1


def check(body: str, expected: list[tuple[str, tuple[str, ...]]]) -> None:
    """Exactly one error per (snippet, words), at the snippet's line, naming the words."""
    problems, source = read(body)
    assert [(p.kind, p.line) for p in problems] == [
        ("error", line_of(source, snippet)) for snippet, _ in expected
    ]
    for problem, (_, words) in zip(problems, expected):
        text = f"{problem.message} [{problem.name}]"
        assert all(word in text for word in words), text


@pytest.mark.req("REQ-SRD-112")
def test_tc_srd_117_a_class_inside_a_state_is_an_error() -> None:
    """TC-SRD-117: composite states are not supported, and say so.

    Example: `class Dim(State)` inside `On`.
    """
    # Given a state holding two classes / When it is read / Then two errors
    body = FLOW + OFF + ON + "        class Dim(State):\n            pass\n\n"
    body += "        class Note:\n            pass\n"
    check(body, [("class Dim", ("On", "Dim")), ("class Note", ("On", "Note"))])


@pytest.mark.req("REQ-SRD-113")
def test_tc_srd_118_a_machine_method_without_a_transition_mark_is_an_error() -> None:
    """TC-SRD-118: a forgotten or mistyped `@transition` loses a transition.

    Example: `switch_on` marked only `@staticmethod`.
    """
    # Given three machine methods without the mark / When read / Then three errors
    body = FLOW + OFF + ON + "        pass\n\n"
    body += "    @staticmethod\n    def switch_on(lamp: Lamp) -> bool:\n        return True\n\n"
    body += "    @transiton(Off, On)\n    @staticmethod\n    def go(lamp: Lamp) -> bool:\n        return True\n\n"
    body += "    async def wait(self) -> None:\n        pass\n"
    check(
        body,
        [
            ("def switch_on", ("switch_on",)),
            ("def go", ("go",)),
            ("def wait", ("wait",)),
        ],
    )


@pytest.mark.req("REQ-SRD-114")
def test_tc_srd_119_a_state_method_without_an_action_mark_is_an_error() -> None:
    """TC-SRD-119: a method of a state is an entry or an exit action, or an error.

    Example: `enter` marked with the mistyped `@on_entrty`.
    """
    # Given three state methods without an action mark / When read / Then three errors
    body = FLOW + OFF + ON
    body += "        @staticmethod\n        def plain(lamp: Lamp) -> None:\n            ...\n\n"
    body += "        @on_entrty\n        @staticmethod\n        def enter(lamp: Lamp) -> None:\n            ...\n\n"
    body += "        @transition(Off, On)\n        @staticmethod\n        def move(lamp: Lamp) -> bool:\n            return True\n"
    check(
        body,
        [("def plain", ("plain",)), ("def enter", ("enter",)), ("def move", ("move",))],
    )


@pytest.mark.req("REQ-SRD-115")
def test_tc_srd_120_another_statement_in_a_machine_body_is_an_error() -> None:
    """TC-SRD-120: attributes, assignments, imports and blocks are reported.

    Example: `foo = 3` in the machine body.
    """
    # Given four statements that are no part of a machine / When read / Then four errors
    body = (
        FLOW
        + "    count: int = 1\n    foo = 3\n    import os\n    if True:\n        pass\n\n"
    )
    body += OFF
    check(
        body,
        [
            ("count: int", ("Flow", "count")),
            ("foo = 3", ("Flow", "foo")),
            ("import os", ("Flow", "os")),
            ("if True:", ("Flow", "True")),
        ],
    )


@pytest.mark.req("REQ-SRD-115")
def test_tc_srd_120_what_loses_nothing_in_a_machine_body_is_no_error() -> None:
    """TC-SRD-120: docstring, subject, `pass` and `...` are fine; a late string warns.

    Example: a late string gives one warning.
    """
    # Given a machine with a docstring, empty statements and a late string
    body = (
        'class Flow(StateMachine):\n    """Doc."""\n\n    subject = Lamp\n'
        "    pass\n    ...\n    'late'\n\n" + OFF
    )

    # When it is read
    problems, source = read(body)

    # Then only the late string is reported, as a warning
    assert [(p.kind, p.line) for p in problems] == [
        ("warning", line_of(source, "'late'"))
    ]


@pytest.mark.req("REQ-SRD-116")
def test_tc_srd_121_another_statement_in_a_state_body_is_an_error() -> None:
    """TC-SRD-121: only `initial = True` or `False` may be assigned in a state.

    Example: the mistyped `inital = True`.
    """
    # Given four statements that are no part of a state / When read / Then four errors
    body = FLOW + OFF + ON
    body += "        foo = 3\n        inital = True\n        initial = 1\n        import os\n"
    check(
        body,
        [
            ("foo = 3", ("On", "foo")),
            ("inital = True", ("On", "inital")),
            ("initial = 1", ("On", "initial")),
            ("import os", ("On", "os")),
        ],
    )


@pytest.mark.req("REQ-SRD-116")
def test_tc_srd_121_what_loses_nothing_in_a_state_body_is_no_problem() -> None:
    """TC-SRD-121: counter case.

    Example: `initial: bool = True`, `initial = False`, `pass`, `...`.
    """
    # Given states with the allowed statements / When read
    body = FLOW + "    class Off(State):\n        initial: bool = True\n\n"
    body += ON + "        initial = False\n        pass\n        ...\n"
    problems, _ = read(body)

    # Then there is no problem
    assert problems == []


@pytest.mark.req("REQ-SRD-117")
@pytest.mark.parametrize(
    ("body", "snippet", "name"),
    [
        ("@final\n" + FLOW + OFF, "@final\n", "Flow"),
        (FLOW + OFF + "    @final\n" + ON + "        pass\n", "    @final\n", "On"),
    ],
    ids=["machine", "state"],
)
def test_tc_srd_122_a_decorator_on_a_machine_or_state_class_is_an_error(
    body: str, snippet: str, name: str
) -> None:
    """TC-SRD-122: neither a machine nor a state class has a decorator.

    Example: `@final` on the state On.
    """
    # Given the decorated class / When read / Then one error at the decorator
    check(body, [(snippet, (name, "final"))])


@pytest.mark.req("REQ-SRD-118")
@pytest.mark.parametrize(
    ("body", "snippet", "words"),
    [
        (
            FLOW + OFF + ON + "        pass\n\n    @final\n    @transition(Off, On)\n"
            "    @staticmethod\n    def go(lamp: Lamp) -> bool:\n        return True\n",
            "    @final",
            ("go", "final"),
        ),
        (
            FLOW
            + OFF
            + ON
            + "        @final\n        @on_entry\n        @staticmethod\n"
            "        def enter(lamp: Lamp) -> None:\n            ...\n",
            "        @final",
            ("enter", "final"),
        ),
        (
            FLOW + OFF + ON + "        @on_exit\n        @transition(Off, On)\n"
            "        @staticmethod\n        def leave(lamp: Lamp) -> None:\n            ...\n",
            "        @transition",
            ("leave", "transition"),
        ),
    ],
    ids=["transition", "entry", "exit"],
)
def test_tc_srd_123_an_extra_decorator_on_a_method_is_an_error(
    body: str, snippet: str, words: tuple[str, str]
) -> None:
    """TC-SRD-123: each place defines its decorators; others are errors.

    Example: `@transition` on an exit action.
    """
    # Given the method with an extra decorator / When read / Then one error
    check(body, [(snippet, words)])


@pytest.mark.req("REQ-SRD-118")
def test_tc_srd_123_one_method_as_entry_and_exit_action_is_no_problem() -> None:
    """TC-SRD-123: counter case, both marks and `staticmethod`.

    Example: `reset` runs on entry and on exit.
    """
    # Given one method with both action marks / When read
    body = (
        FLOW + OFF + ON + "        @on_entry\n        @on_exit\n        @staticmethod\n"
    )
    body += "        def reset(lamp: Lamp) -> None:\n            ...\n"
    problems, _ = read(body)

    # Then there is no problem
    assert problems == []
