# SPDX-License-Identifier: MPL-2.0
"""Two definitions of one name, a requirement among them (V-9 of G-BEHAVIOR.DEMAND)."""

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.reader import read_source
from snakeoil.reader.requirements import read_requirements
from snakeoil.writer import write_structure

_HEADER = (
    "from snakeoil import Part, attribute, requirement\n\n\n"
    "class Clock(Part):\n"
    "    limit: attribute[float]\n\n\n"
)
_FUNCTION = '@requirement(id="R1")\ndef Twice(c: Clock) -> bool:\n    return c.limit > 0.0\n\n\n'
_CLASS = (
    '@requirement(id="R2")\n'
    "class Twice:\n"
    "    def constraint(self, c: Clock) -> bool:\n"
    "        return c.limit > 1.0\n\n\n"
)
_PART = "class Twice(Part):\n    on: attribute[bool]\n\n\n"


def _problems(body: str) -> list[Problem]:
    """The problems of reading and writing HEADER + body."""
    source = _HEADER + body
    diagnostics = Diagnostics()
    structure = read_source(source, "m.pyoil", diagnostics)
    requirements = read_requirements(source, "m.pyoil", structure, diagnostics)
    write_structure(structure, diagnostics, requirements, "m.pyoil")
    return diagnostics.problems


@pytest.mark.req("REQ-SWR-015")
@pytest.mark.parametrize(
    ("first", "second"),
    [(_CLASS, _FUNCTION), (_PART, _FUNCTION), (_FUNCTION, _PART)],
    ids=["two requirements", "part then function", "function then part"],
)
def test_two_definitions_of_one_name_are_an_error(first: str, second: str) -> None:
    """V-9. Example: `part def Twice` and `requirement def Twice`."""
    # Given two definitions of the name `Twice`
    body = first + second
    # When they are read and written
    problems = _problems(body)
    # Then one error names both at the line of the second one
    second_name = second.index(
        "class Twice" if "class Twice" in second else "def Twice"
    )
    line = (_HEADER + first + second[:second_name]).count("\n") + 1
    assert [(p.kind, p.name, p.line) for p in problems] == [("error", "Twice", line)]
    assert "both become 'Twice'" in problems[0].message
