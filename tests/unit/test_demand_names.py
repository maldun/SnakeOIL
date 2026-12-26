# SPDX-License-Identifier: MPL-2.0
"""Two definitions of one name, a requirement among them (V-9 and V-13)."""

import os
import subprocess
import sys
from pathlib import Path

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


_LIMIT_S = 60  # a translation that runs longer is taken to be endless (V-13)
_SOURCES = Path(__file__).resolve().parents[2] / "src"


def _long(number: int, head: str, body: str) -> str:
    """One requirement class of the V-13 cases."""
    return f'@requirement(id="R{number}")\nclass {head}:\n{body}\n\n'


_OWN = "    def constraint(self, c: Clock) -> bool:\n        return c.limit > 0.0\n"
_AGAIN = "    pass\n"
_SELF = [_long(1, "Long", _OWN), _long(2, "Long(Long)", _AGAIN)]
_CHAIN = [
    _long(1, "Long", _OWN),
    _long(2, "S(Long)", _AGAIN),
    _long(3, "Long(S)", _AGAIN),
]
_CHAIN_AND_VERSION = [*_CHAIN, _long(4, "B(Long)", _AGAIN)]


def _translate(tmp_path: Path, body: str) -> subprocess.CompletedProcess[str]:
    """`python -m snakeoil translate` on HEADER + body, with a time limit."""
    (tmp_path / "m.pyoil").write_text(_HEADER + body, encoding="utf-8")
    return subprocess.run(
        [sys.executable, "-m", "snakeoil", "translate", "m.pyoil"],
        cwd=tmp_path,
        env={**os.environ, "PYTHONPATH": str(_SOURCES)},
        check=False,
        capture_output=True,
        text=True,
        timeout=_LIMIT_S,
    )


@pytest.mark.req("REQ-SWR-015")
@pytest.mark.parametrize(
    ("classes", "second"),
    [(_SELF, 1), (_CHAIN, 2), (_CHAIN_AND_VERSION, 2)],
    ids=["own name", "through another", "with a further version"],
)
def test_a_version_named_like_its_base_ends_with_an_error(
    tmp_path: Path, classes: list[str], second: int
) -> None:
    """V-13: the translator ends.

    Example: `class Long(Long)` below a requirement `Long`.
    """
    # Given a version that has the name of a requirement it comes from
    body = "".join(classes)
    # When the file is translated
    done = _translate(tmp_path, body)
    # Then it ends with the one error of two definitions, at the second one
    before = _HEADER + "".join(classes[:second])
    line = before.count("\n") + 2  # the class line, below the decorator
    assert done.returncode == 1
    assert done.stdout == ""
    expected = (
        f"m.pyoil:{line}:1: error: 'Long' and 'Long' in the package "
        "both become 'Long' [Long]"
    )
    assert done.stderr.splitlines() == [expected]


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
    """V-9.

    Example: `part def Twice` and `requirement def Twice`.
    """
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


@pytest.mark.req("REQ-SWR-015")
@pytest.mark.req("REQ-RQR-051")
@pytest.mark.parametrize(
    ("first", "second"),
    [(_PART, _CLASS), (_CLASS, _PART)],
    ids=["part then class", "class then part"],
)
def test_a_part_and_a_requirement_class_of_one_name_are_one_error(
    first: str, second: str
) -> None:
    """V-14.

    Example: `class Twice(Part)` and a decorated `class Twice`.
    """
    # Given a part class and a requirement class, neither derived from a requirement
    body = first + second
    # When they are read and written
    problems = _problems(body)
    # Then one error names both at the line of the second one
    line = (_HEADER + first + second[: second.index("class Twice")]).count("\n") + 1
    assert [(p.kind, p.name, p.line) for p in problems] == [("error", "Twice", line)]
    assert "'Twice' and 'Twice' in the package both become" in problems[0].message


@pytest.mark.req("REQ-SWR-015")
@pytest.mark.req("REQ-RQR-051")
def test_a_nested_part_may_have_the_name_of_a_requirement() -> None:
    """A nested part has its own namespace.

    Example: `Outer.Twice` beside a requirement `Twice`.
    """
    # Given a nested part class named like a requirement class
    body = _CLASS + "class Outer(Part):\n    class Twice(Part):\n        pass\n"
    # When they are read and written
    # Then there is no problem
    assert _problems(body) == []
