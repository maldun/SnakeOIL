"""Checks of amendment A-06 (N-2.2, stage 1): forms of requirement classes that were ignored.

Same layout as test_read_requirements.py: the body starts at line 21, so a decorator
at the top level is line 21 and its class line 22; `subject = T` is line 23 (TR-SL2-002).
"""

import pytest

from .test_read_requirements import read

LAMBDA = "constraint = lambda t: t.target > 0"


@pytest.mark.req("REQ-RQR-022")
def test_tc_rqr_022_requirement_class_not_at_top_level_is_an_error() -> None:
    """TC-RQR-022: a requirement class in a function or in a class is an error naming it.

    Example: class `X` inside a function at line 23, class `Y` inside a class at line 23.
    """
    # Given a requirement class inside a function and another inside a class
    in_function = f'def f():\n    @requirement(id="R1")\n    class X:\n        subject = T\n        {LAMBDA}\n'
    in_class = f'class Outer(Part):\n    @requirement(id="R2")\n    class Y:\n        subject = T\n        {LAMBDA}\n'

    # When they are read
    results = [read(in_function, left_out=(("f", 21),)), read(in_class)]

    # Then each error names its class at line 23, says top level, and nothing is in the model
    for (model, diagnostics), name in zip(results, ["X", "Y"], strict=True):
        (problem,) = diagnostics.problems
        assert (problem.kind, problem.name, problem.line) == ("error", name, 23)
        assert "top level" in problem.message
        assert model.requirements == []


@pytest.mark.req("REQ-RQR-023")
def test_tc_rqr_023_subject_form_is_shown() -> None:
    """TC-RQR-023: a subject not written as `subject = Part` is an error that shows the form.

    Example: `subject: type[T] = T`, `subject = "T"` and no subject at line 22.
    """
    # Given three requirements with a wrong form, a string and no subject
    bodies = [
        f'@requirement(id="R1")\nclass X:\n    subject: type[T] = T\n    {LAMBDA}\n',
        f'@requirement(id="R1")\nclass X:\n    subject = "T"\n    {LAMBDA}\n',
        f'@requirement(id="R1")\nclass X:\n    {LAMBDA}\n',
    ]

    # When they are read
    results = [read(body) for body in bodies]

    # Then each gives one error naming X that shows the form
    for model, diagnostics in results:
        (problem,) = diagnostics.problems
        assert (problem.kind, problem.name) == ("error", "X")
        assert "subject = Part" in problem.message
        assert model.requirements == []


@pytest.mark.req("REQ-RQR-024")
def test_tc_rqr_024_constraint_function_needs_staticmethod() -> None:
    """TC-RQR-024: a constraint function without staticmethod is an error.

    Example: `def constraint(t: T) -> bool` at line 24 without the decorator.
    """
    # Given a requirement with a plain function as constraint
    body = '@requirement(id="R1")\nclass X:\n    subject = T\n    def constraint(t: T) -> bool:\n        return t.target > 0\n'

    # When it is read
    model, diagnostics = read(body)

    # Then an error names X at line 24 and mentions staticmethod
    (problem,) = diagnostics.problems
    assert (problem.kind, problem.name, problem.line) == ("error", "X", 24)
    assert "staticmethod" in problem.message
    assert model.requirements == []
