# SPDX-License-Identifier: LGPL-3.0-or-later
"""The `trigger=` lambda drops nothing silently (log "A-26, part 13"), and three checks
that the mutants of parts 11 and 12 showed to be missing."""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_source

HEADER = (
    "from snakeoil import Attribute, Part, State, StateMachine, attribute, transition\n\n\n"
    "class Lamp(Part):\n    level: attribute[int]\n\n\n"
)
MACHINE = (
    "class Flow(StateMachine):\n    subject = Lamp\n\n"
    "    class Off(State):\n        initial = True\n\n"
    "    class On(State):\n        pass\n\n"
)
ONE = "the trigger must be a lambda with one parameter"
PLAIN = "the trigger must take the subject as a plain parameter, not positional-only"
DEFAULT = "the trigger parameter has a default value"


def _errors(source: str) -> list[tuple[int, str, str]]:
    diagnostics = Diagnostics()
    read_source(source, "m.pyio", diagnostics)
    return [
        (p.line, p.name, p.message) for p in diagnostics.problems if p.kind == "error"
    ]


@pytest.mark.req("REQ-SRD-051")
@pytest.mark.parametrize(
    ("trigger", "message"),
    [
        ("lambda g=1: True", DEFAULT),
        ("lambda g, *a: True", ONE),
        ("lambda g, **k: True", ONE),
        ("lambda g, *, h: True", ONE),
        ("lambda g, *, h=1: True", ONE),
        ("lambda a, /, g: True", ONE),
        ("lambda g, /: True", PLAIN),
    ],
)
def test_a_trigger_parameter_list_that_would_be_dropped_is_an_error(
    trigger: str, message: str
) -> None:
    """Given a trigger with more than one plain parameter without a default,
    When the model is read,
    Then there is one error naming the transition.

    Example:
        lambda g=1: True
    """
    # Given a machine whose transition has that trigger
    source = (
        HEADER
        + MACHINE
        + f"    @transition(Off, On, trigger={trigger})\n"
        + "    @staticmethod\n    def go(lamp):\n        return lamp.level > 0\n"
    )
    line = source.splitlines().index("    def go(lamp):") + 1
    # When it is read, then exactly this error is reported
    assert _errors(source) == [(line, "go", f"transition 'go': {message} (go)")]


@pytest.mark.req("REQ-SRD-120")
def test_a_repeated_base_of_an_attribute_definition_is_not_read_as_a_part() -> None:
    """Given a definition that is no part class and names a base twice,
    When a part uses it as a subject of a machine,
    Then it stays unread, so the subject is unknown.

    Example:
        class V(Attribute, Attribute)
    """
    # Given a definition with a repeated base, used as a subject
    source = HEADER + (
        "class V(Attribute, Attribute):\n    pass\n\n\n"
        "class Flow(StateMachine):\n    subject = V\n\n"
        "    class Off(State):\n        initial = True\n"
    )
    # When the model is read
    messages = [message for _, _, message in _errors(source)]
    # Then the subject is not read as a part
    assert "'V' names a base class more than once" in messages
    assert len(messages) == 2


@pytest.mark.req("REQ-SRD-120")
def test_a_class_inside_an_async_function_is_not_reported() -> None:
    """Given a generic class inside an async function,
    When the model is read,
    Then there is no error.

    Example:
        async def f(): class B[T]
    """
    assert _errors(HEADER + "async def f():\n    class B[T]:\n        pass\n") == []
