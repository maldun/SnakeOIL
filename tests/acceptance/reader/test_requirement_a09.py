"""Checks of amendment A-09 (N-2.2, stage 1): decorator forms and reserved ids.

Same layout as test_read_requirements.py: the body starts at line 21, a decorator at the
top level is line 21 and its class line 22 (TR-SL2-002).
"""

import pytest

from .test_read_requirements import read

LAMBDA = "constraint = lambda t: t.target > 0"


@pytest.mark.req("REQ-RQR-029")
@pytest.mark.parametrize(
    "decorator",
    ['@sn.requirement(id="R1")', "@sn.requirement", '@a.b.requirement(id="R1")'],
)
def test_tc_rqr_029_unknown_decorator_form_is_an_error(decorator: str) -> None:
    """TC-RQR-029: a decorator that ends in `requirement` but is not a known form is an error.

    Example: `@sn.requirement(id="R1")` on class X (decorator at line 21, class at line 22).
    """
    # Given a class with a requirement decorator in an unknown form
    body = f"{decorator}\nclass X:\n    subject = T\n    {LAMBDA}\n"

    # When it is read
    model, diagnostics = read(body)

    # Then an error names X at the class line and shows the two known forms
    (problem,) = diagnostics.problems
    assert (problem.kind, problem.name, problem.line) == ("error", "X", 22)
    assert "unknown form" in problem.message
    assert (
        "@requirement" in problem.message and "@snakeoil.requirement" in problem.message
    )
    assert model.requirements == []


@pytest.mark.req("REQ-RQR-029")
def test_tc_rqr_029_unknown_decorator_form_on_a_function() -> None:
    """TC-RQR-029: the same on a top-level function (A-75).

    Example: `@x.requirement(id="R1")` on `low` (decorator at line 21, function at line 22).
    """
    # Given a function with a requirement decorator in an unknown form
    body = '@x.requirement(id="R1")\ndef low(t: T) -> bool:\n    return t.target > 0\n'

    # When it is read
    model, diagnostics = read(body)

    # Then an error names low at the function line and shows the two known forms
    (problem,) = diagnostics.problems
    assert (problem.kind, problem.name, problem.line) == ("error", "low", 22)
    assert "unknown form" in problem.message
    assert (
        "@requirement" in problem.message and "@snakeoil.requirement" in problem.message
    )
    assert model.requirements == []


@pytest.mark.req("REQ-RQR-017")
def test_tc_rqr_030_every_decorated_class_reserves_its_id() -> None:
    """TC-RQR-030: a class dropped for any reason still reserves its id.

    Example: R2 on a class with two decorators (line 23), R3 in a function (line 36),
    R4 in an unknown form (line 46); each is repeated later and the repeat is an error.
    """
    # Given a class with two decorators, a nested class and a class with an unknown form
    # And a later top-level class with the same id for each of them
    body = (
        '@requirement(id="R2")\n@requirement(id="R2")\n'  # 21-22
        f"class A:\n    subject = T\n    {LAMBDA}\n\n\n"  # 23-27
        '@requirement(id="R2")\nclass B:\n    subject = T\n    '  # 28-30
        f"{LAMBDA}\n\n\n"  # 30-32
        'def f():\n    @requirement(id="R3")\n    class N:\n        subject = T\n\n\n'  # 34-39
        '@requirement(id="R3")\nclass C:\n    subject = T\n\n\n'  # 40-44
        '@sn.requirement(id="R4")\nclass U:\n    subject = T\n\n\n'  # 45-49
        '@requirement(id="R4")\nclass D:\n    subject = T\n'  # 50-51
    )

    # When they are read; `f` at line 34 is an unmarked function
    _, diagnostics = read(body, left_out=(("f", 34),))

    # Then each repeated id is an error that names the first line
    repeats = [
        (p.name, p.line, p.message)
        for p in diagnostics.problems
        if "already used" in p.message
    ]
    assert [(name, line) for name, line, _ in repeats] == [
        ("B", 29),
        ("C", 41),
        ("D", 51),
    ]
    assert all(
        f"line {first}" in text
        for (_, _, text), first in zip(repeats, [23, 36, 46], strict=True)
    )


@pytest.mark.req("REQ-RQR-001")
def test_tc_rqr_031_attribute_form_is_a_requirement_decorator() -> None:
    """TC-RQR-031: `@snakeoil.requirement(id=..)` is read like `@requirement(id=..)`.

    Example: id R1, class X at line 22; without an id the error says so.
    """
    # Given a requirement written with the attribute form, one without an id
    body = f'@snakeoil.requirement(id="R1")\nclass X:\n    subject = T\n    {LAMBDA}\n'
    no_id = f"@snakeoil.requirement\nclass Y:\n    subject = T\n    {LAMBDA}\n"

    # When they are read
    model, diagnostics = read(body)
    _, no_id_diagnostics = read(no_id)

    # Then the first is a requirement with id, name and line, the second has no id
    assert diagnostics.problems == []
    (requirement,) = model.requirements
    assert (requirement.id, requirement.name, requirement.line) == ("R1", "X", 22)
    (problem,) = no_id_diagnostics.problems
    assert (problem.name, problem.line, "no id" in problem.message) == ("Y", 22, True)


@pytest.mark.req("REQ-RQR-026")
def test_tc_rqr_031_two_forms_count_as_two_decorators() -> None:
    """TC-RQR-031: `@requirement` plus `@snakeoil.requirement` is two requirement decorators.

    Example: decorators at lines 21 and 22, class X at line 23.
    """
    # Given a class with both forms
    body = (
        '@requirement(id="R1")\n@snakeoil.requirement(id="R2")\n'
        f"class X:\n    subject = T\n    {LAMBDA}\n"
    )

    # When it is read
    model, diagnostics = read(body)

    # Then one error names X at line 23 and says more than one
    (problem,) = diagnostics.problems
    assert (problem.name, problem.line) == ("X", 23)
    assert "more than one" in problem.message
    assert model.requirements == []
