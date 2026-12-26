# SPDX-License-Identifier: MPL-2.0
"""Reading demands: the mistakes found while implementing T-53."""

from collections.abc import Callable

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import RequirementModel
from snakeoil.reader import read_source
from snakeoil.reader.requirements import read_requirements
from snakeoil.writer import write_structure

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


_ALL_NAMES = (
    "from snakeoil import (\n"
    "    Action,\n    Attribute,\n    Derivation,\n    Derived,\n    Original,\n"
    "    Part,\n    PortDef,\n    Requirement,\n    State,\n    StateMachine,\n"
    "    attribute,\n    requirement,\n    usage,\n)\n\n\n"
    "class Clock(Part):\n"
    "    limit: attribute[float]\n\n\n"
)
# A valid definition `X` of each kind that is not a part (V-17)
_OTHER_KINDS = {
    "attribute": "class X(Attribute):\n    value: attribute[float]\n",
    "unit": "class X(float):\n    pass\n",
    "port": "class X(PortDef):\n    pass\n",
    "action": "class X(Action):\n    pass\n",
    "state machine": (
        "class X(StateMachine):\n    subject = Clock\n\n"
        "    class Idle(State):\n        initial = True\n"
    ),
    "usage": "@usage\nclass X(Part):\n    pass\n",
    "requirement": "class X(Requirement):\n    pass\n",
    "derivation": (
        "class P(Requirement):\n    pass\n\n\n"
        "class Q(Requirement):\n    pass\n\n\n"
        "class X(Derivation):\n    first: Original[P]\n    second: Derived[Q]\n"
    ),
}
_PART_KINDS = {
    "part": "class X(Part):\n    on: attribute[bool]\n",
    "derived part": "class X(Clock):\n    pass\n",
}
_OWN_VALUES = "    subject = Clock\n    constraint = lambda c: c.limit > 0.0\n"
_ITSELF = "version of itself"
_BELOW = "written below it"


def _requirement(number: int, head: str, body: str = _OWN_VALUES) -> str:
    """One decorated requirement class."""
    return f'\n\n@requirement(id="R{number}")\nclass {head}:\n{body}'


# The classes below the definition, and the expected (name, class head, message)
_FORMS = {
    "own base": (_requirement(1, "X(X)"), [("X", "X(X)", _ITSELF)]),
    "own base, pass": (_requirement(1, "X(X)", "    pass\n"), [("X", "X(X)", _ITSELF)]),
    "version between": (
        _requirement(2, "V(X)") + _requirement(1, "X(X)"),
        [("V", "V(X)", _BELOW), ("X", "X(X)", _ITSELF)],
    ),
    "a pair": (
        _requirement(1, "A(X)") + _requirement(2, "X(A)"),
        [("A", "A(X)", _BELOW)],
    ),
}


def _read_all(source: str) -> tuple[RequirementModel, list[Problem], list[Problem]]:
    """The requirement model, the problems of the requirement reader, and all problems."""
    others = Diagnostics()
    structure = read_source(source, "m.pyoil", others)
    diagnostics = Diagnostics()
    model = read_requirements(source, "m.pyoil", structure, diagnostics)
    write_structure(structure, others, model, "m.pyoil")
    return model, diagnostics.problems, others.problems + diagnostics.problems


@pytest.mark.req("REQ-SYN-046")
@pytest.mark.req("REQ-RQR-039")
@pytest.mark.parametrize("form", _FORMS)
@pytest.mark.parametrize("kind", _OTHER_KINDS)
def test_a_definition_of_another_kind_above_is_not_the_base(
    kind: str, form: str
) -> None:
    """V-17.

    Example: `class X(Attribute)` above a requirement `class X(X)`.
    """
    # Given a definition `X` that is valid alone, and requirement classes below it
    definition = _ALL_NAMES + _OTHER_KINDS[kind]
    assert _read_all(definition)[2] == []
    below, expected = _FORMS[form]
    source = definition + below
    # When they are read
    model, problems, _ = _read_all(source)
    # Then each lost version is an error at its class line, and nothing is read
    wanted = [
        ("error", name, source[: source.index(f"class {head}:")].count("\n") + 1)
        for name, head, _ in expected
    ]
    assert [(p.kind, p.name, p.line) for p in problems] == wanted
    for problem, (_, _, message) in zip(problems, expected, strict=True):
        assert message in problem.message
    assert model.requirements == []


@pytest.mark.req("REQ-SYN-046")
@pytest.mark.req("REQ-RQR-039")
@pytest.mark.parametrize("kind", _PART_KINDS)
def test_a_part_above_is_not_the_base(kind: str) -> None:
    """V-17, with a part.

    Example: `class X(Part)` above a requirement `class X(X)`.
    """
    # Given a part `X` and a requirement class below it that is its own base
    source = _ALL_NAMES + _PART_KINDS[kind] + _requirement(1, "X(X)")
    # When they are read
    model, problems, _ = _read_all(source)
    # Then the requirement class gets the right error
    line = source[: source.index("class X(X):")].count("\n") + 1
    assert [(p.kind, p.line) for p in problems if _ITSELF in p.message] == [
        ("error", line)
    ]
    assert model.requirements == []


def _method(*statements: str) -> str:
    """A requirement class whose constraint method has the given lines."""
    lines = "".join(f"        {s}\n" for s in statements)
    return (
        '@requirement(id="R1")\nclass Checked:\n'
        f"    def constraint(self, c: Clock) -> bool:\n{lines}"
    )


_UNUSED = "late = c.limit > 9.0"
_DEMAND = "assert c.limit > 0.0"


@pytest.mark.req("REQ-DGN-028")
@pytest.mark.req("REQ-RQR-063")
@pytest.mark.parametrize(
    ("body", "name"),
    [
        (_method(_UNUSED, _DEMAND, "return True"), "late"),
        (
            (
                '@requirement(id="R1")\ndef checked(c: Clock) -> bool:\n'
                f"    {_UNUSED}\n    {_DEMAND}\n    return True\n"
            ),
            "late",
        ),
        (
            _method("bound = c.limit", "late = bound > 9.0", _DEMAND, "return True"),
            "late",
        ),
        (_method("_ = c.limit > 9.0", _DEMAND, "return True"), "_"),
    ],
    ids=["method", "function", "read only by an unused name", "underscore"],
)
def test_a_local_name_that_nothing_reads_is_a_warning(body: str, name: str) -> None:
    """V-15.

    Example: `late = c.limit > 9.0` and then `assert c.limit > 0.0`.
    """
    # Given a constraint with a local name that nothing reads
    # When it is read
    model, problems = _read(body)
    # Then one warning names it at its line, and the requirement is read
    line = _line(body, f"{name} = ")
    assert [(p.kind, p.name, p.line) for p in problems] == [("warning", name, line)]
    assert "is an assert missing?" in problems[0].message
    assert len(model.requirements) == 1


@pytest.mark.req("REQ-DGN-028")
def test_an_unused_name_in_a_requirement_with_an_error_gives_the_error_alone() -> None:
    """Example: an unused `late` and then a loop."""
    # Given an unused local name and a statement outside the forms
    body = _method(_UNUSED, "for _ in ():", "    pass", "return True")
    # When it is read
    _, problems = _read(body)
    # Then there is only the error
    assert [p.kind for p in problems] == ["error"]


@pytest.mark.req("REQ-RQR-055")
def test_type_parameters_on_a_requirement_function_are_an_error() -> None:
    """V-16.

    Example: `def checked[T](c: Clock) -> bool`.
    """
    # Given a requirement function with a type parameter
    body = (
        '@requirement(id="R1")\ndef checked[T](c: Clock) -> bool:\n'
        "    return c.limit > 0.0\n"
    )
    # When it is read
    model, problems = _read(body)
    # Then one error names it at its line, and nothing is read
    assert [(p.kind, p.name, p.line) for p in problems] == [
        ("error", "checked", _line(body, "def checked"))
    ]
    assert "has type parameters, which are not read" in problems[0].message
    assert model.requirements == []


def _function(*statements: str) -> str:
    """A requirement function with the given lines."""
    lines = "".join(f"    {s}\n" for s in statements)
    return f'@requirement(id="R1")\ndef checked(c: Clock) -> bool:\n{lines}'


@pytest.mark.req("REQ-DGN-028")
@pytest.mark.req("REQ-RQR-063")
@pytest.mark.parametrize(
    ("body", "name"),
    [
        (_method("bool = c.limit > 9.0", _DEMAND, "return True"), "bool"),
        (_method("Clock = c.limit > 9.0", _DEMAND, "return True"), "Clock"),
        (
            _function("requirement = c.limit > 9.0", _DEMAND, "return True"),
            "requirement",
        ),
        (_method("late: late = c.limit > 9.0", _DEMAND, "return True"), "late"),
        (
            _method(
                _UNUSED,
                "other: late = c.limit > 8.0",
                "assert other",
                "return True",
            ),
            "late",
        ),
    ],
    ids=["return annotation", "parameter", "decorator", "its own", "another local"],
)
def test_a_name_in_an_annotation_or_the_decorator_is_not_read(
    body: str, name: str
) -> None:
    """V-19.

    Example: `bool = c.limit > 9.0` in a function with `-> bool`.
    """
    # Given a local name that is written again only in an annotation or the decorator
    # When it is read
    model, problems = _read(body)
    # Then one warning names it at its line, and the requirement is read
    line = _line(body, f"{name} = " if f"{name} = " in body else f"{name}: ")
    assert [(p.kind, p.name, p.line) for p in problems] == [("warning", name, line)]
    assert "is an assert missing?" in problems[0].message
    assert len(model.requirements) == 1


def _read_as_translated(body: str) -> list[Problem]:
    """All problems of HEADER + body; both readers report to the same place."""
    source = _HEADER + body
    diagnostics = Diagnostics()
    structure = read_source(source, "m.pyoil", diagnostics)
    read_requirements(source, "m.pyoil", structure, diagnostics)
    return diagnostics.problems


_MARK = '@requirement(id="R1")\n'
_FALSE = "assert c.limit > 0.0 if c.limit > 1.0 else False"
_IN_CLASS = "class Checked:\n"
_LOOP = "    for _ in ():\n        pass\n\n"
# How a requirement gets an error that does not stop the reading: what is replaced, by what
_ERRORS_OF_A_CLASS = {
    "another decorator": (_MARK, f"{_MARK}@final\n"),
    "a further argument": (_MARK, '@requirement(id="R1", x=1)\n'),
    "a class keyword": (_IN_CLASS, "class Checked(metaclass=type):\n"),
    "a statement": (_IN_CLASS, _IN_CLASS + _LOOP),
    "type parameters": (_IN_CLASS, "class Checked[T]:\n"),
    "private": (_MARK, f"{_MARK}@private\n"),
}
_ERRORS_OF_A_FUNCTION = ("another decorator", "a further argument")


@pytest.mark.req("REQ-DGN-028")
@pytest.mark.req("REQ-DGN-017")
@pytest.mark.parametrize("demand", [_UNUSED, _FALSE], ids=["unused name", "False"])
@pytest.mark.parametrize(
    ("write", "error"),
    [
        *((_method, error) for error in _ERRORS_OF_A_CLASS),
        *((_function, error) for error in _ERRORS_OF_A_FUNCTION),
    ],
)
def test_a_requirement_with_an_error_gives_the_error_alone(
    write: Callable[..., str], error: str, demand: str
) -> None:
    """V-20.

    Example: an unused `late` in a requirement that also has `@final`.
    """
    # Given a requirement that gives one warning
    body = write(demand, _DEMAND, "return True")
    assert [p.kind for p in _read_as_translated(body)] == ["warning"]
    # When it also has an error that does not stop the reading
    old, new = _ERRORS_OF_A_CLASS[error]
    assert old in body
    problems = _read_as_translated(body.replace(old, new))
    # Then there is only the error
    assert [p.kind for p in problems] == ["error"]


@pytest.mark.req("REQ-DGN-026")
@pytest.mark.parametrize("error", ["another decorator", "a statement"])
def test_a_new_value_in_a_version_with_an_error_gives_the_error_alone(
    error: str,
) -> None:
    """V-20, for a version.

    Example: `longets = 5.0` in a version that also has `@final`.
    """
    # Given a version that gives a new value, which alone is a warning
    body = _version("longets = 5.0")
    assert [p.kind for p in _read_as_translated(body)] == ["warning"]
    # When it also has an error that does not stop the reading
    if error == "a statement":
        body += _LOOP
    else:
        body = body.replace("class Version", "@final\nclass Version")
    problems = _read_as_translated(body)
    # Then there is only the error
    assert [p.kind for p in problems] == ["error"]


@pytest.mark.req("REQ-DGN-028")
def test_an_error_elsewhere_keeps_the_warning() -> None:
    """V-20, counter case.

    Example: `@final` on another requirement, above or below the one with `late`.
    """
    # Given a requirement with an unused local name between two others with an error
    wrong = '@requirement(id="{0}")\n@final\nclass {0}(Base):\n    pass\n\n\n'
    base = _BASE.replace('"R1"', '"R0"')
    middle = _method(_UNUSED, _DEMAND, "return True") + "\n\n"
    body = base + wrong.format("Above") + middle + wrong.format("Below")
    # When they are read
    problems = _read_as_translated(body)
    # Then the warning is still there
    assert [p.kind for p in problems] == ["error", "warning", "error"]
