# SPDX-License-Identifier: LGPL-3.0-or-later
"""Findings V-4 and V-5 of verification-report-a26-a27.md: classes inside functions stay
silent, and positional-only parameters and lambda defaults are reported for what they are."""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_requirements, read_source

HEADER = (
    "from snakeoil import (\n"
    "    Part, State, StateMachine, attribute, port, requirement, transition,\n"
    ")\n\n\n"
    "class Lamp(Part):\n    level: attribute[int]\n\n\n"
)
MACHINE = "class Flow(StateMachine):\n    subject = Lamp\n\n    class Off(State):\n        initial = True\n"
REQUIREMENT = '@requirement(id="R")\nclass Low:\n    subject = Lamp\n\n'


def _errors(source: str) -> list[tuple[int, str, str]]:
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyio", diagnostics)
    read_requirements(source, "m.pyio", model, diagnostics)
    return [
        (p.line, p.name, p.message) for p in diagnostics.problems if p.kind == "error"
    ]


def _line_of(source: str, text: str) -> int:
    lines = source.splitlines()
    return max(i for i, line in enumerate(lines, 1) if text in line)


def _guard(signature: str) -> str:
    method = f"\n    @transition(Off, Off)\n    @staticmethod\n    {signature}\n        return True\n"
    return HEADER + MACHINE + method


@pytest.mark.req("REQ-SRD-120")
@pytest.mark.parametrize(
    "body",
    [
        "def f():\n    class B[T]:\n        pass\n",
        "def f():\n    class B:\n        def p[T](self): ...\n",
        "class A(Part):\n    @port\n    def p(self) -> int:\n        class Q[T]: ...\n        return 1\n",
    ],
)
def test_type_parameters_inside_a_function_are_not_reported(body: str) -> None:
    """Example: `def f(): class B[T]` is not part of the model (REQ-SRD-027)."""
    # Given a generic class inside a function or method
    source = HEADER + body

    # When it is read
    errors = _errors(source)

    # Then there is no error
    assert errors == []


@pytest.mark.req("REQ-SRD-120")
def test_type_parameters_of_a_class_under_if_are_still_reported() -> None:
    """Example: `if True: class B[T](Part)` is outside any function and stays an error."""
    # Given a generic class under a top-level `if`
    source = HEADER + "if True:\n    class B[T](Part):\n        pass\n"

    # When it is read
    errors = _errors(source)

    # Then one error names the class
    assert [(line, name) for line, name, _ in errors] == [
        (_line_of(source, "class B[T]"), "B")
    ]


@pytest.mark.req("REQ-SRD-125")
@pytest.mark.parametrize(
    ("signature", "message"),
    [
        (
            "def go(lamp: Lamp, /) -> bool:",
            "the guard must take the subject as a plain parameter, not positional-only",
        ),
        (
            "def go(a, /, lamp) -> bool:",
            "exactly one parameter (the subject) is needed",
        ),
    ],
)
def test_positional_only_guard_messages(signature: str, message: str) -> None:
    """Example: `def go(lamp, /)` does not claim a default value or a wrong count."""
    # Given a guard with a positional-only parameter
    source = _guard(signature)

    # When it is read
    errors = _errors(source)

    # Then one error with a message that fits the code
    assert errors == [
        (_line_of(source, "def go("), "go", f"transition 'go': {message} (go)")
    ]


@pytest.mark.parametrize(
    ("member", "message"),
    [
        (
            "@staticmethod\n    def constraint(lamp: Lamp, /) -> bool:\n        return True",
            "unsupported constraint: the subject must be a plain parameter, not positional-only",
        ),
        (
            "@staticmethod\n    def constraint(a, /, lamp: Lamp) -> bool:\n        return True",
            "unsupported constraint: exactly one parameter is needed",
        ),
        (
            "constraint = lambda lamp, /: True",
            "unsupported constraint: the subject must be a plain parameter, not positional-only",
        ),
        (
            "constraint = lambda a, /, lamp: True",
            "unsupported constraint: exactly one parameter is needed",
        ),
        (
            "constraint = lambda lamp=1: True",
            "unsupported constraint: a parameter with a default",
        ),
    ],
)
def test_constraint_parameter_messages(member: str, message: str) -> None:
    """Example: `lambda lamp=1: True` is an error; before, the default was dropped."""
    # Given a constraint with a positional-only parameter or a default
    source = HEADER + REQUIREMENT + f"    {member}\n"

    # When it is read
    errors = _errors(source)

    # Then one error with a message that fits the code
    assert [text for _, _, text in errors] == [message]
