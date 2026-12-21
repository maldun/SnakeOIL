"""Checks of the structure reader for amendment A-22 (N-2, N-2.1, stage 1): classes without a base.

Finding F-1 of the verification of G-MVP: such a class was dropped without a message.
Sources are small complete files; expected line numbers are found with `line_of`, the line
of a unique snippet. Problems are asserted by kind, line and names, not by wording.
"""

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.reader import read_requirements, read_source

HEADER = (
    "import snakeoil\nfrom snakeoil import Part, attribute, requirement, usage\n\n\n"
)
LIGHT = (
    '{}(id="R-1")\nclass Light:\n    subject = Axle\n'
    "    constraint = lambda a: a.mass < 2.0\n"
)
HELPER = "def helper() -> None:\n    class Local:\n        pass\n"


def read(body: str) -> tuple[Diagnostics, str]:
    source = HEADER + body
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyoil", diagnostics)
    read_requirements(source, "m.pyoil", model, diagnostics)
    return diagnostics, source


def line_of(source: str, snippet: str) -> int:
    assert source.count(snippet) == 1, snippet
    return source[: source.index(snippet)].count("\n") + 1


def errors(diagnostics: Diagnostics) -> list[Problem]:
    return [p for p in diagnostics.problems if p.kind == "error"]


@pytest.mark.req("REQ-SRD-108")
@pytest.mark.parametrize(
    ("body", "name"),
    [
        ("class Wheel:\n    radius: attribute[float]\n", "Wheel"),
        ("class Empty:\n    pass\n", "Empty"),
        ('class Documented:\n    """Only text."""\n', "Documented"),
        ("class Parentheses():\n    pass\n", "Parentheses"),
        ("class Keyword(metaclass=type):\n    pass\n", "Keyword"),
        ('@requirment(id="R-1")\nclass Mistyped:\n    subject = Part\n', "Mistyped"),
        ("@usage\nclass Context:\n    pass\n", "Context"),
    ],
)
def test_tc_srd_113_a_class_without_a_base_is_an_error(body: str, name: str) -> None:
    """TC-SRD-113: a top-level class with no base and no requirement mark is reported.

    Example: `class Wheel:` gives an error at its line naming Wheel and the base class.
    """
    # Given a part class and a class without a base
    diagnostics, source = read("class Axle(Part):\n    pass\n\n\n" + body)

    # When they are read
    found = errors(diagnostics)

    # Then there is one error, at the line of the class, naming it and the base class
    (problem,) = found
    assert problem.line == line_of(source, f"class {name}")
    assert problem.name == name
    assert "base class" in problem.message


@pytest.mark.req("REQ-SRD-108")
@pytest.mark.parametrize(
    "body",
    [LIGHT.format("@requirement"), LIGHT.format("@snakeoil.requirement"), HELPER],
    ids=["requirement", "dotted requirement", "class inside a function"],
)
def test_tc_srd_113_requirement_classes_and_helpers_stay_silent(body: str) -> None:
    """TC-SRD-113 counter cases: requirement classes need no base, helpers are not model.

    Example: `@requirement(id="R-1") class Light` gives no error.
    """
    # Given a part and a class that is allowed to have no base
    diagnostics, _ = read("class Axle(Part):\n    mass: attribute[float]\n\n\n" + body)

    # Then nothing is reported as an error
    assert errors(diagnostics) == []
