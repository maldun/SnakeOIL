"""Checks of the requirement reader for amendment A-24 (N-2, N-2.2, stage 1): lost members.

Finding G-1 of the second verification of G-MVP: a second condition under another name, other
members, decorators and class keywords of requirement classes vanished without a message.
Expected line numbers are found with `line_of`. Problems are asserted by kind, line, names.
"""

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.reader import read_requirements, read_source

HEADER = (
    "from typing import final\n\n"
    "import snakeoil\n"
    "from snakeoil import Part, attribute, requirement\n\n\n"
    "class Lamp(Part):\n    level: attribute[int]\n\n\n"
)
MARK = '@requirement(id="R-1")\n'
BODY = "    subject = Lamp\n    constraint = lambda lamp: lamp.level > 0\n"
RANGE = MARK + "class InRange:\n" + BODY
FUNCTION = "def in_range(lamp: Lamp) -> bool:\n    return lamp.level > 0\n"


def read(body: str) -> tuple[list[Problem], str]:
    source = HEADER + body
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyoil", diagnostics)
    read_requirements(source, "m.pyoil", model, diagnostics)
    return diagnostics.problems, source


def line_of(source: str, snippet: str) -> int:
    assert source.count(snippet) == 1, snippet
    return source[: source.index(snippet)].count("\n") + 1


def one_error(body: str, snippet: str, *words: str) -> None:
    problems, source = read(body)
    assert [(p.kind, p.line) for p in problems] == [("error", line_of(source, snippet))]
    text = f"{problems[0].message} [{problems[0].name}]"
    assert all(word in text for word in words), text


@pytest.mark.req("REQ-RQR-030")
@pytest.mark.parametrize(
    ("member", "snippet", "word"),
    [
        (
            "\n    @staticmethod\n    def upper(lamp: Lamp) -> bool:\n        return True\n",
            "def upper",
            "upper",
        ),
        (
            "    constraint2 = lambda lamp: lamp.level < 9\n",
            "constraint2",
            "constraint2",
        ),
        ("    constrant = lambda lamp: lamp.level < 9\n", "constrant", "constrant"),
        ("\n    class Extra(Part):\n        pass\n", "class Extra", "Extra"),
        ("    import os\n", "import os", "os"),
    ],
    ids=["method", "second lambda", "misspelled", "class", "import"],
)
def test_tc_rqr_032_another_member_is_an_error(
    member: str, snippet: str, word: str
) -> None:
    """TC-RQR-032: nothing besides subject and constraint is silently dropped.

    Example: a second static method `upper`.
    """
    # Given a requirement class with another member / When read / Then one error
    one_error(RANGE + member, snippet, "InRange", word)


@pytest.mark.req("REQ-RQR-030")
@pytest.mark.req("REQ-RQR-056")
def test_tc_rqr_032_an_assignment_that_is_no_constant_is_an_error() -> None:
    """TC-RQR-032: an assignment is a value (A-67); one without a result is reported.

    Example: `x = len("a")` is one error at that line, naming x (A-71).
    """
    # Given an assignment that is no constant / When read / Then one error
    one_error(RANGE + '    x = len("a")\n', 'x = len("a")', "x")


@pytest.mark.req("REQ-RQR-030")
def test_tc_rqr_032_an_annotated_constraint_is_an_error() -> None:
    """TC-RQR-032: `constraint: object = ...` is not read, so it is reported.

    Example: one error at that line; the warning "has no constraint" may stand beside it.
    """
    # Given an annotated constraint / When read
    body = MARK + "class InRange:\n    subject = Lamp\n"
    body += "    constraint: object = lambda lamp: lamp.level > 0\n"
    problems, source = read(body)

    # Then one error at its line names the class and the constraint
    (error,) = [p for p in problems if p.kind == "error"]
    assert error.line == line_of(source, "constraint: object")
    assert "InRange" in f"{error.message} [{error.name}]"
    assert "constraint" in error.message


@pytest.mark.req("REQ-RQR-030")
def test_tc_rqr_032_docstring_and_empty_statements_are_no_problem() -> None:
    """TC-RQR-032: counter case.

    Example: `pass` and `...` after the constraint.
    """
    # Given a class with a docstring, pass and ... / When read
    body = (
        MARK + 'class InRange:\n    """In range."""\n\n' + BODY + "    pass\n    ...\n"
    )
    problems, _ = read(body)

    # Then there is no error (the prose warning belongs to the writer)
    assert [p for p in problems if p.kind == "error"] == []


@pytest.mark.req("REQ-RQR-030")
def test_tc_rqr_032_a_nested_requirement_class_keeps_its_one_error() -> None:
    """TC-RQR-032: REQ-RQR-022 already reports it; there is no second error.

    Example: `class Slow` inside `InRange`.
    """
    # Given a requirement class inside a requirement class / When read
    inner = '\n    @requirement(id="R-2")\n    class Slow:\n        subject = Lamp\n'
    problems, _ = read(RANGE + inner)

    # Then exactly one error, naming the inner class
    (error,) = [p for p in problems if p.kind == "error"]
    assert "Slow" in f"{error.message} [{error.name}]"


@pytest.mark.req("REQ-RQR-031")
def test_tc_rqr_033_an_extra_decorator_is_an_error() -> None:
    """TC-RQR-033: only the requirement decorator is defined.

    Example: `@final` below `@requirement`.
    """
    # Given a requirement class marked @final / When read / Then one error
    one_error(MARK + "@final\nclass InRange:\n" + BODY, "@final", "InRange", "final")


@pytest.mark.req("REQ-RQR-031")
def test_tc_rqr_033_the_attribute_form_alone_is_no_problem() -> None:
    """TC-RQR-033: counter case.

    Example: `@snakeoil.requirement(id="R-1")`.
    """
    # Given the attribute form / When read
    problems, _ = read('@snakeoil.requirement(id="R-1")\nclass InRange:\n' + BODY)

    # Then there is no error
    assert [p for p in problems if p.kind == "error"] == []


@pytest.mark.req("REQ-RQR-031")
@pytest.mark.parametrize(
    "extra", ["unsafe", "private", "abstract", 'requirement(id="R-2")']
)
def test_tc_rqr_033_an_extra_decorator_on_a_function(extra: str) -> None:
    """TC-RQR-033: a requirement function has its requirement decorator only (A-75).

    Example: `@unsafe` below `@requirement`.
    """
    # Given a requirement function with a second decorator / When read / Then one error
    name = extra.split("(")[0]
    one_error(MARK + f"@{extra}\n" + FUNCTION, f"@{extra}", "in_range", name)


@pytest.mark.req("REQ-RQR-031")
@pytest.mark.req("REQ-RQR-034")
def test_tc_rqr_033_the_requirement_decorator_alone_on_a_function() -> None:
    """TC-RQR-033, TC-RQR-036: counter case.

    Example: `@requirement(id="R-1")` on `in_range`.
    """
    # Given a requirement function with its decorator only / When read
    problems, _ = read(MARK + FUNCTION)

    # Then there is no problem
    assert problems == []


@pytest.mark.req("REQ-RQR-034")
@pytest.mark.parametrize(
    "marked", ["class InRange:\n" + BODY, FUNCTION], ids=["class", "function"]
)
def test_tc_rqr_036_an_extra_argument_is_an_error(marked: str) -> None:
    """TC-RQR-036: the requirement decorator takes `id` only (function: A-75).

    Example: `@requirement(id="R-1", foo=1)`.
    """
    # Given a decorator with a second argument / When read / Then one error
    one_error('@requirement(id="R-1", foo=1)\n' + marked, "foo=1", "foo")


@pytest.mark.req("REQ-RQR-032")
def test_tc_rqr_034_a_class_keyword_is_an_error() -> None:
    """TC-RQR-034: `metaclass=type` on a requirement class.

    Example: one error at the class line.
    """
    # Given a requirement class with a keyword / When read / Then one error
    body = MARK + "class InRange(metaclass=type):\n" + BODY
    one_error(body, "metaclass=type", "InRange", "metaclass")


@pytest.mark.req("REQ-RQR-033")
def test_tc_rqr_035_a_late_string_is_a_warning() -> None:
    """TC-RQR-035: a string after the first statement is ignored, with a warning.

    Example: `'late'` after the constraint.
    """
    # Given a string after the constraint / When read
    problems, source = read(RANGE + "    'late'\n")

    # Then one warning at its line and no error
    assert [(p.kind, p.line) for p in problems] == [
        ("warning", line_of(source, "'late'"))
    ]
