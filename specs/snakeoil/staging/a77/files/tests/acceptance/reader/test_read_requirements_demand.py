# SPDX-License-Identifier: MPL-2.0
"""Checks of the requirement reader for the demand forms (N-2.2, stage 1).

Lines are those of the model text; values and messages follow the requirement texts.
"""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import RequirementModel
from snakeoil.reader import read_requirements, read_source

HEADER = (
    "from snakeoil import Part, attribute, requirement\n\n\n"  # 1-3
    "class Clock(Part):\n    limit: attribute[float]\n\n\n"  # 4-7
)
DECORATOR = '@requirement(id="R1")\n'  # line 8; the definition starts at line 9


def read(body: str) -> tuple[RequirementModel, Diagnostics]:
    """Read HEADER + body: the structure, then the requirements."""
    source = HEADER + body
    structure_problems = Diagnostics()
    structure = read_source(source, "m.pyoil", structure_problems)
    diagnostics = Diagnostics()
    return read_requirements(source, "m.pyoil", structure, diagnostics), diagnostics


@pytest.mark.req("REQ-RQR-055")
@pytest.mark.parametrize(
    "head",
    [
        "def bad(c: Clock, d: Clock) -> bool:",
        "def bad(c: Clock = None) -> bool:",
        "def bad(c: Clock) -> int:",
        "def bad[T](c: Clock) -> bool:",
    ],
    ids=["two parameters", "a default", "not a bool", "type parameters"],
)
def test_tc_rqr_055_the_form_of_a_requirement_function(head: str) -> None:
    """TC-RQR-055: one annotated parameter, no default, `bool` or none, no `[T]`.

    Example: `def bad(c: Clock) -> int:` is one error naming `bad` at line 9.
    """
    # Given a requirement function of a wrong form
    body = DECORATOR + head + "\n    return c.limit > 0.0\n"

    # When it is read
    model, diagnostics = read(body)

    # Then one error names it and it is not in the model
    (problem,) = diagnostics.problems
    assert (problem.kind, problem.line) == ("error", 9)
    assert "bad" in f"{problem.message} [{problem.name}]"
    assert model.requirements == []


@pytest.mark.req("REQ-RQR-055")
@pytest.mark.parametrize("head", ["def good(c: Clock) -> bool:", "def good(c: Clock):"])
def test_tc_rqr_055_a_right_form_is_no_error(head: str) -> None:
    """TC-RQR-055: counter case.

    Example: `def good(c: Clock) -> bool:`.
    """
    # Given a right form / When read
    model, diagnostics = read(DECORATOR + head + "\n    return c.limit > 0.0\n")

    # Then it is in the model without a problem
    assert diagnostics.problems == []
    assert [r.name for r in model.requirements] == ["good"]


@pytest.mark.req("REQ-RQR-057")
def test_tc_rqr_057_a_whole_number_is_read_as_a_float() -> None:
    """TC-RQR-057: a float annotation, or a float value in the base, makes a float.

    Example: `longest: float = 60`, and `longest = 5` in a version.
    """
    # Given a base with an annotated value and a version with a whole number
    body = (
        DECORATOR + "class Long:\n    longest: float = 60\n\n"
        "    def constraint(self, c: Clock) -> bool:\n"
        "        return c.limit <= self.longest\n\n\n"
        '@requirement(id="R2")\nclass Short(Long):\n    longest = 5\n'
    )

    # When they are read
    model, diagnostics = read(body)

    # Then both values are floats (60 == 60.0 in Python, so the type is asserted)
    assert diagnostics.problems == []
    values = [r.values[0].value.value for r in model.requirements]
    assert values == [60.0, 5.0]
    assert [type(v) for v in values] == [float, float]


@pytest.mark.req("REQ-RQR-054")
def test_tc_rqr_032_an_annotated_constraint_is_the_only_problem() -> None:
    """TC-RQR-032: an annotated constraint gives one problem that says what to write.

    Example: `constraint: object = ...` at line 11: one error, "without".
    """
    # Given an annotated constraint
    body = (
        DECORATOR + "class InRange:\n    subject = Clock\n"
        "    constraint: object = lambda c: c.limit > 0.0\n"
    )

    # When it is read
    model, diagnostics = read(body)

    # Then the only problem is an error that names the class and says "without"
    (problem,) = diagnostics.problems
    assert (problem.kind, problem.line) == ("error", 11)
    assert "InRange" in f"{problem.message} [{problem.name}]"
    assert "without" in problem.message
    assert model.requirements == []
