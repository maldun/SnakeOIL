# SPDX-License-Identifier: MPL-2.0
"""Reading demands: the mistakes found while implementing T-53."""

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import RequirementModel
from snakeoil.reader import read_source
from snakeoil.reader.requirements import read_requirements

_HEADER = (
    "from snakeoil import Part, attribute, requirement\n\n\n"
    "class Clock(Part):\n"
    "    limit: attribute[float]\n\n\n"
)
_BASE = (
    '@requirement(id="R1")\n'
    "class Base:\n"
    "    count = 3\n"
    "    longest = 60.0\n\n"
    "    def constraint(self, c: Clock) -> bool:\n"
    "        return c.limit > 0.0\n\n\n"
)


def _read(body: str) -> tuple[RequirementModel, list[Problem]]:
    """The requirement model of HEADER + body and the problems of the reader."""
    source = _HEADER + body
    structure = read_source(source, "m.pyoil", Diagnostics())
    diagnostics = Diagnostics()
    model = read_requirements(source, "m.pyoil", structure, diagnostics)
    return model, diagnostics.problems


def _line(body: str, snippet: str) -> int:
    """The line of the snippet in HEADER + body."""
    source = _HEADER + body
    return source[: source.index(snippet)].count("\n") + 1


def _version(line: str) -> str:
    """A version of `Base` with one value line."""
    return _BASE + f'@requirement(id="R2")\nclass Version(Base):\n    {line}\n'


@pytest.mark.req("REQ-DGN-008")
def test_the_missing_return_true_names_the_requirement() -> None:
    """Example: class `NoEnding` whose constraint ends with an assert."""
    # Given a constraint method without a final `return True`
    body = (
        '@requirement(id="R1")\nclass NoEnding:\n'
        "    def constraint(self, c: Clock) -> bool:\n"
        "        assert c.limit > 0.0\n"
    )
    # When it is read
    _, problems = _read(body)
    # Then the one error names the requirement at the line of the function
    assert [(p.name, p.line) for p in problems] == [
        ("NoEnding", _line(body, "def constraint"))
    ]
    assert "'NoEnding'" in problems[0].message


@pytest.mark.req("REQ-DGN-009")
def test_a_loop_before_the_final_return_is_reported_as_the_loop() -> None:
    """Example: a `for` loop, then `return c.limit > 0.0`."""
    # Given a loop before a final return that is not `return True`
    body = (
        '@requirement(id="R1")\ndef looped(c: Clock) -> bool:\n'
        "    for _ in ():\n        pass\n"
        "    return c.limit > 0.0\n"
    )
    # When it is read
    _, problems = _read(body)
    # Then the error is the loop, not the missing `return True`
    assert [p.line for p in problems] == [_line(body, "for _")]
    assert "unsupported statement" in problems[0].message


@pytest.mark.req("REQ-SYN-063")
def test_not_of_a_number_is_no_constant() -> None:
    """Example: `flag = not 5`."""
    # Given a value written as `not 5`
    body = _BASE.replace("count = 3", "flag = not 5")
    # When it is read
    _, problems = _read(body)
    # Then the value is an error
    assert [(p.name, p.kind) for p in problems] == [("flag", "error")]


@pytest.mark.req("REQ-RQR-058")
@pytest.mark.parametrize(
    "body",
    [
        _BASE.replace("count = 3", "c = 3.0"),
        _version("c = 3.0"),
        (
            '@requirement(id="R1")\nclass Lam:\n    subject = Clock\n    c = 3.0\n'
            "    constraint = lambda c: c.limit > 0.0\n"
        ),
    ],
    ids=["method", "version", "lambda"],
)
def test_a_value_named_like_the_parameter_is_an_error(body: str) -> None:
    """Example: `c = 3.0` with a parameter `c`."""
    # Given a value with the name of the constraint parameter
    # When it is read
    _, problems = _read(body)
    # Then one error names it at its line
    assert [(p.name, p.line) for p in problems] == [("c", _line(body, "c = 3.0"))]


@pytest.mark.req("REQ-RQR-059")
@pytest.mark.parametrize("given", ["count = 4.5", "count = True", 'longest = "a"'])
def test_a_version_keeps_the_type_of_a_value(given: str) -> None:
    """Example: `count = True` where the base has `count = 3`."""
    # Given a version with another value type
    body = _version(given)
    # When it is read
    model, problems = _read(body)
    # Then one error names the value and the version is left out
    assert [p.name for p in problems] == [given.split()[0]]
    assert [r.name for r in model.requirements] == ["Base"]


@pytest.mark.req("REQ-RQR-057")
def test_a_whole_number_over_a_float_is_a_float() -> None:
    """Example: `longest = 5` where the base has `longest = 60.0`."""
    # Given a version with a whole number for a float
    # When it is read
    model, problems = _read(_version("longest = 5"))
    # Then there is no problem and the value is a float
    assert problems == []
    value = model.requirements[1].values[0].value.value
    assert (value, type(value)) == (5.0, float)


@pytest.mark.req("REQ-DGN-020")
@pytest.mark.req("REQ-SRD-127")
@pytest.mark.req("REQ-SRD-129")
def test_an_unknown_requirement_mark_on_a_function_is_an_error() -> None:
    """Example: `@x.requirement(id="R1")` is reported, not left out (V-1)."""
    # Given a function marked with a dotted name that only ends in `requirement`
    body = (
        '@x.requirement(id="R1")\n'
        "def positive(c: Clock) -> bool:\n"
        "    return c.limit > 0.0\n"
    )
    # When it is read
    model, problems = _read(body)
    # Then the one error names the function, and nothing is taken from it
    assert [(p.kind, p.name, p.line) for p in problems] == [
        ("error", "positive", _line(body, "def positive"))
    ]
    assert model.requirements == []


@pytest.mark.req("REQ-DGN-020")
@pytest.mark.parametrize("mark", ["requirement", "snakeoil.requirement"])
def test_the_known_requirement_marks_still_work_on_a_function(mark: str) -> None:
    """Counter case of V-1.

    Example: `@snakeoil.requirement(id="R1")`.
    """
    # Given a function with a known form of the mark
    body = (
        f'@{mark}(id="R1")\ndef positive(c: Clock) -> bool:\n    return c.limit > 0.0\n'
    )
    # When it is read
    model, problems = _read(body)
    # Then there is one requirement and no error
    assert [p for p in problems if p.kind == "error"] == []
    assert len(model.requirements) == 1


@pytest.mark.req("REQ-SYN-046")
@pytest.mark.req("REQ-RQR-039")
@pytest.mark.parametrize(
    ("mark", "message"),
    [
        ('@requirement(id="R2")\n', "written below it"),
        ("", "needs its own requirement decorator"),
    ],
)
def test_a_version_above_its_base_is_an_error(mark: str, message: str) -> None:
    """V-2.

    Example: `class Short(Base)` written before `class Base`.
    """
    # Given a version written above its base, with and without its own mark
    body = mark + "class Short(Base):\n    longest = 5.0\n\n\n" + _BASE
    # When it is read
    model, problems = _read(body)
    # Then one error names the version at its class line, and only the base is read
    assert [(p.kind, p.name, p.line) for p in problems] == [
        ("error", "Short", _line(body, "class Short"))
    ]
    assert message in problems[0].message
    assert [r.name for r in model.requirements] == ["Base"]


@pytest.mark.req("REQ-DGN-017")
@pytest.mark.req("REQ-RQR-050")
def test_a_false_result_of_a_lambda_is_a_warning() -> None:
    """V-3.

    Example: `lambda c: c.limit > 0.0 if c.limit < 1.0 else False`.
    """
    # Given a lambda constraint with a written False among its results
    body = (
        '@requirement(id="R1")\nclass Ringing:\n    subject = Clock\n'
        "    constraint = lambda c: c.limit > 0.0 if c.limit < 1.0 else False\n"
    )
    # When it is read
    model, problems = _read(body)
    # Then it is read and one warning names the requirement at the line of the lambda
    assert [(p.kind, p.name, p.line) for p in problems] == [
        ("warning", "Ringing", _line(body, "constraint ="))
    ]
    assert len(model.requirements) == 1


@pytest.mark.req("REQ-DGN-009")
@pytest.mark.req("REQ-RQR-046")
@pytest.mark.parametrize(
    ("statements", "offender"),
    [
        (
            "        if c.limit > 0.0:\n            for i in (1,):\n                pass\n",
            "for",
        ),
        (
            (
                "        if c.limit > 0.0:\n            pass\n"
                "        else:\n            return False\n"
            ),
            "return False",
        ),
        (
            (
                "        if c.limit > 0.0:\n            if c.limit > 1.0:\n"
                "                while True:\n                    pass\n"
            ),
            "while",
        ),
    ],
)
def test_a_statement_inside_an_if_is_named_without_final_return(
    statements: str, offender: str
) -> None:
    """V-4.

    Example: a `for` loop inside an `if`, and no `return True`.
    """
    # Given a statement outside the forms inside an `if`, and no final return
    body = (
        '@requirement(id="R1")\nclass Looping:\n'
        "    def constraint(self, c: Clock) -> bool:\n" + statements
    )
    # When it is read
    _, problems = _read(body)
    # Then the one error names that statement, not the missing return
    assert [(p.kind, p.line) for p in problems] == [("error", _line(body, offender))]
    assert "unsupported statement" in problems[0].message


_OWN_BASE = '@requirement(id="R2")\nclass A(A):\n'


@pytest.mark.req("REQ-SYN-046")
@pytest.mark.req("REQ-RQR-039")
@pytest.mark.parametrize(
    "body",
    [
        _OWN_BASE + "    pass\n",
        (_OWN_BASE + "    subject = Clock\n    constraint = lambda c: c.limit > 0.0\n"),
        _OWN_BASE + '    pass\n\n\n@requirement(id="R3")\nclass B(A):\n    pass\n',
    ],
    ids=["alone", "with subject and constraint", "with a version of it"],
)
def test_a_class_that_is_its_own_base_is_an_error(body: str) -> None:
    """V-12.

    Example: `class A(A)` with no requirement `A` above it.
    """
    # Given a requirement class whose only base has its own name
    # When it is read
    model, problems = _read(body)
    # Then one error names it at its class line, and nothing is read
    assert [(p.kind, p.name, p.line) for p in problems] == [
        ("error", "A", _line(body, "class A(A)"))
    ]
    assert "version of itself" in problems[0].message
    assert model.requirements == []
