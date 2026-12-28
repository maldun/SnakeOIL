"""Checks of amendment A-07 (N-2.2, stage 1): more forms of requirement classes that were silent.

Same layout as test_read_requirements.py: the body starts at line 21, a decorator at the
top level is line 21 and its class line 22; `subject = T` is line 23 (TR-SL2-002).
"""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_source

from .test_read_requirements import read

LAMBDA = "constraint = lambda t: t.target > 0"


@pytest.mark.req("REQ-RQR-025")
def test_tc_rqr_025_second_subject_is_an_error() -> None:
    """TC-RQR-025: a second subject declaration is an error at its line.

    Example: `subject = T` at lines 23 and 24.
    """
    # Given a requirement with two subject declarations
    body = f'@requirement(id="R1")\nclass X:\n    subject = T\n    subject = T\n    {LAMBDA}\n'

    # When it is read
    model, diagnostics = read(body)

    # Then an error names X at line 24 and the requirement is not in the model
    (problem,) = diagnostics.problems
    assert (problem.kind, problem.name, problem.line) == ("error", "X", 24)
    assert model.requirements == []


@pytest.mark.req("REQ-RQR-026")
def test_tc_rqr_026_two_requirement_decorators_are_an_error() -> None:
    """TC-RQR-026: two requirement decorators on one class are an error.

    Example: ids R1 and R2 on class X (decorators at lines 21 and 22, class at line 23).
    """
    # Given a class with two requirement decorators
    body = f'@requirement(id="R1")\n@requirement(id="R2")\nclass X:\n    subject = T\n    {LAMBDA}\n'

    # When it is read
    model, diagnostics = read(body)

    # Then an error names X at line 23 and says more than one, and nothing is in the model
    (problem,) = diagnostics.problems
    assert (problem.kind, problem.name, problem.line) == ("error", "X", 23)
    assert "more than one" in problem.message
    assert model.requirements == []


@pytest.mark.req("REQ-RQR-027")
def test_tc_rqr_027_constraint_function_is_a_plain_static_method() -> None:
    """TC-RQR-027: an extra decorator or async on the constraint function is an error.

    Example: `@staticmethod @cache def constraint` at line 26, `async def constraint` at line 25.
    """
    # Given a constraint with an extra decorator and an async constraint
    decorated = (
        '@requirement(id="R1")\nclass X:\n    subject = T\n'
        "    @staticmethod\n    @cache\n    def constraint(t: T) -> bool:\n        return t.target > 0\n"
    )
    asynchronous = (
        '@requirement(id="R1")\nclass X:\n    subject = T\n'
        "    @staticmethod\n    async def constraint(t: T) -> bool:\n        return t.target > 0\n"
    )

    # When they are read
    results = [read(decorated), read(asynchronous)]

    # Then each error names X at the function line, and no requirement is in a model
    for (model, diagnostics), line in zip(results, [26, 25], strict=True):
        (problem,) = diagnostics.problems
        assert (problem.kind, problem.name, problem.line) == ("error", "X", line)
        assert model.requirements == []


@pytest.mark.req("REQ-RQR-028")
def test_tc_rqr_028_problems_come_in_line_order() -> None:
    """TC-RQR-028: problems of requirement classes come in line order, nested classes included.

    Example: errors at lines 22, 29 (class in a function) and 35.
    """
    # Given a requirement without id, a nested requirement class and another without id
    body = (
        f"@requirement()\nclass A:\n    subject = T\n    {LAMBDA}\n\n\n"  # 21-26
        f'def f():\n    @requirement(id="R1")\n    class X:\n        subject = T\n        {LAMBDA}\n\n\n'  # 27-33
        f"@requirement()\nclass B:\n    subject = T\n    {LAMBDA}\n"  # 34-37
    )

    # When they are read; `f` at line 27 is an unmarked function
    _, diagnostics = read(body, left_out=(("f", 27),))

    # Then the three errors come in the order of lines 22, 29 and 35
    assert [(p.name, p.line) for p in diagnostics.problems] == [
        ("A", 22),
        ("X", 29),
        ("B", 35),
    ]


@pytest.mark.req("REQ-RDR-010")
def test_tc_rdr_010_problem_names_are_source_names() -> None:
    """TC-RDR-010: a problem is named by the source name or the source text cut at 40 characters.

    Example: `[print('x')]`; a long unsupported expression ends in `...` at length 40.
    """
    # Given the statement print('x') in a part
    diagnostics = Diagnostics()
    source = "from snakeoil import Part\n\n\nclass A(Part):\n    print('x')\n"
    read_source(source, "m.pyoil", diagnostics)

    # And a constraint with an unsupported operation on a sum of five paths
    long = "(t.target + t.target + t.target + t.target + t.target) ** 2 > 1"
    _, long_diagnostics = read(
        f'@requirement(id="R1")\nclass C:\n    subject = T\n    constraint = lambda t: {long}\n'
    )

    # Then the first problem is named by its source and the second by its cut source text
    assert [p.name for p in diagnostics.problems] == ["print('x')"]
    (problem,) = long_diagnostics.problems
    assert len(problem.name) == 40 and problem.name.endswith("...")
    assert problem.name.startswith("(t.target + t.target")
