# SPDX-License-Identifier: MPL-2.0
"""A-59: an integer outside the range of the pilot is an error (REQ-DGN-006).

Moved from tests/unit/test_number_limits.py (finding M-2 of verification-report-g-mvp-3.md).
"""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_requirements, read_source

HEADER = (
    "from snakeoil import (\n"
    "    Part, State, StateMachine, attribute, requirement, transition,\n"
    ")\n\n\n"
    "class Lamp(Part):\n    level: attribute[int]\n\n\n"
)
RANGE = "the integers the pilot reads (-2147483647 to 2147483647)"


def _errors(source: str) -> list[tuple[int, str]]:
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyoil", diagnostics)
    read_requirements(source, "m.pyoil", model, diagnostics)
    return [(p.line, p.message) for p in diagnostics.problems if p.kind == "error"]


def _line_of(source: str, text: str) -> int:
    return next(i for i, line in enumerate(source.splitlines(), 1) if text in line)


@pytest.mark.req("REQ-DGN-006")
@pytest.mark.parametrize(
    "value", ["2147483648", "-2147483648", "100000000000000000000000000"]
)
def test_an_attribute_default_outside_the_range_is_an_error(value: str) -> None:
    """Given an integer default the pilot cannot read,
    When the model is read,
    Then there is one error naming the attribute and the range.

    Example:
        big: attribute[int] = 2147483648
    """
    # Given a part with that default
    source = HEADER + f"class Box(Part):\n    big: attribute[int] = {value}\n"
    # When it is read
    errors = _errors(source)
    # Then exactly one error names it
    message = f"the default of 'big' is outside {RANGE}"
    assert errors == [(_line_of(source, "big:"), message)]


RULE = (
    '@requirement(id="R")\nclass Low:\n    subject = Lamp\n'
    "    constraint = lambda lamp: lamp.level < {n}\n"
)
MACHINE = (
    "class Flow(StateMachine):\n    subject = Lamp\n\n"
    "    class Off(State):\n        initial = True\n\n"
)
GUARD = MACHINE + (
    "    @transition(Off, Off)\n    @staticmethod\n"
    "    def go(lamp):\n        return lamp.level < {n}\n"
)
TRIGGER = MACHINE + (
    "    @transition(Off, Off, trigger=lambda lamp: lamp.level < {n})\n"
    "    @staticmethod\n    def go(lamp):\n        return True\n"
)


@pytest.mark.req("REQ-DGN-006")
@pytest.mark.parametrize("number", ["2147483648", "-2147483648"])
@pytest.mark.parametrize(
    ("template", "reported_at"),
    [(RULE, "constraint ="), (GUARD, "def go("), (TRIGGER, "def go(")],
    ids=["constraint", "guard", "trigger"],
)
def test_a_literal_outside_the_range_in_an_expression_is_an_error(
    template: str, reported_at: str, number: str
) -> None:
    """Given a constraint, guard or trigger with such an integer,
    When the model is read,
    Then there is one error, at the constraint or at the transition.

    Example:
        lambda lamp: lamp.level < 2147483648
    """
    # Given the expression with the number
    source = HEADER + template.format(n=number)
    # When it is read
    errors = _errors(source)
    # Then exactly one error at the expected line
    assert [line for line, _ in errors] == [_line_of(source, reported_at)], errors
    assert f"outside {RANGE}" in errors[0][1]


@pytest.mark.req("REQ-DGN-006")
def test_the_limits_themselves_and_large_floats_are_read() -> None:
    """Given the largest integers and a large float,
    When the model is read,
    Then there is no error.

    Example:
        -2147483647, 1e300
    """
    # Given defaults at the limits, when they are read
    errors = _errors(
        HEADER + "class Box(Part):\n    a: attribute[int] = 2147483647\n"
        "    b: attribute[int] = -2147483647\n    c: attribute[float] = 1e300\n"
    )
    # Then nothing is reported
    assert errors == []
