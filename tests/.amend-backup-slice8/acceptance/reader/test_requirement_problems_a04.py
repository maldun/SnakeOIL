"""Checks of amendment A-04 (N-2.2, stage 1): ids and constraints of requirements.

Same layout as test_read_requirements.py: the shared header has 18 lines (plus two blank
lines), a requirement class starts at line 22 (decorator 21), `subject = T` is line 23.
Line numbers were counted by hand (TR-SL2-002).
"""

import pytest

from .test_read_requirements import read

LAMBDA = "    constraint = lambda t: t.target > 0\n"


@pytest.mark.req("REQ-RQR-017")
def test_tc_rqr_017_repeated_or_empty_id_is_an_error() -> None:
    """TC-RQR-017: an empty or repeated id is an error naming the id and the lines.

    Example: `R1` at lines 22 and 28, an empty id at line 34, equal names with different ids.
    """
    # Given R1 at line 22, R1 again at line 28 and an empty id at line 34
    body = (
        '@requirement(id="R1")\nclass A:\n    subject = T\n' + LAMBDA + "\n\n"  # 21-26
        '@requirement(id="R1")\nclass B:\n    subject = T\n' + LAMBDA + "\n\n"  # 27-32
        '@requirement(id="")\nclass C:\n    subject = T\n' + LAMBDA  # 33-36
    )

    # When they are read
    _, diagnostics = read(body)

    # Then an error at line 28 names R1 and line 22, and an error at line 34 says the id is empty
    problems = diagnostics.problems
    assert [(p.kind, p.line) for p in problems] == [("error", 28), ("error", 34)]
    assert "R1" in problems[0].message and "22" in problems[0].message
    assert "empty" in problems[1].message.lower()

    # And two requirements with equal names but different ids give no error
    body = (
        '@requirement(id="R1")\nclass Same:\n    subject = T\n' + LAMBDA + "\n\n"
        '@requirement(id="R2")\nclass Same:\n    subject = T\n' + LAMBDA
    )
    model, diagnostics = read(body)
    assert diagnostics.problems == []
    assert [r.id for r in model.requirements] == ["R1", "R2"]


@pytest.mark.req("REQ-RQR-018")
def test_tc_rqr_018_requirement_without_constraint_gives_a_warning() -> None:
    """TC-RQR-018: a requirement without constraint gives a warning, the requirement stays.

    Example: class `C` at line 22 with a misspelled `constrant`.
    """
    # Given a requirement class with a misspelled constraint
    body = '@requirement(id="R1")\nclass C:\n    subject = T\n    constrant = lambda t: t.target > 0\n'

    # When it is read
    model, diagnostics = read(body)

    # Then a warning names C at line 22, and the requirement is in the model without constraint
    (problem,) = diagnostics.problems
    assert (problem.kind, problem.name, problem.line) == ("warning", "C", 22)
    assert [(r.id, r.constraint) for r in model.requirements] == [("R1", None)]


@pytest.mark.req("REQ-RQR-019")
def test_tc_rqr_019_second_constraint_member_is_an_error() -> None:
    """TC-RQR-019: a second constraint member is an error at its line.

    Example: two lambdas named `constraint` at lines 24 and 25.
    """
    # Given a class with two constraint members
    body = '@requirement(id="R1")\nclass C:\n    subject = T\n' + LAMBDA + LAMBDA

    # When it is read
    _, diagnostics = read(body)

    # Then an error names C at line 25
    (problem,) = diagnostics.problems
    assert (problem.kind, problem.name, problem.line) == ("error", "C", 25)
