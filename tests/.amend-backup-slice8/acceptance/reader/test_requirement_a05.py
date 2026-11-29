"""Checks of amendment A-05 (N-2.2, stage 1): parameter without constraint, negated bool.

Same layout as test_read_requirements.py: a requirement class starts at line 22,
`subject = T` is line 23 and a one-line constraint is line 24 (TR-SL2-002).
"""

import pytest

from snakeoil.model import Const, Not

from .test_read_requirements import read


@pytest.mark.req("REQ-RQR-020")
def test_tc_rqr_020_no_constraint_names_the_parameter_after_the_part() -> None:
    """TC-RQR-020: the parameter is the part name with a lower case first letter and _unconstrained.

    Example: subject `T` gives `t_unconstrained`, subject `Sensor` gives `sensor_unconstrained`.
    """
    # Given two requirements without constraint, on T and on Sensor
    body = (
        '@requirement(id="R1")\nclass A:\n    subject = T\n\n\n'
        '@requirement(id="R2")\nclass B:\n    subject = Sensor\n'
    )

    # When they are read
    model, _ = read(body)

    # Then the parameters are named after the parts, and there is no constraint
    assert [(r.parameter, r.constraint) for r in model.requirements] == [
        ("t_unconstrained", None),
        ("sensor_unconstrained", None),
    ]


@pytest.mark.req("REQ-RQR-021")
def test_tc_rqr_021_negated_bool_literal_is_unsupported() -> None:
    """TC-RQR-021: arithmetic negation of a bool literal is unsupported; `not True` is fine.

    Example: `-True` at line 24.
    """
    # Given a constraint `-True` at line 24 and one `not True`
    negated = '@requirement(id="R1")\nclass C:\n    subject = T\n    constraint = lambda t: -True\n'
    logical = '@requirement(id="R1")\nclass C:\n    subject = T\n    constraint = lambda t: not True\n'

    # When they are read
    model, diagnostics = read(negated)
    logical_model, logical_diagnostics = read(logical)

    # Then the first gives an unsupported error at line 24, the second is a logical negation
    (problem,) = diagnostics.problems
    assert (problem.kind, problem.line) == ("error", 24)
    assert "unsupported" in problem.message.lower()
    assert model.requirements == []
    assert logical_diagnostics.problems == []
    assert logical_model.requirements[0].constraint == Not(Const(True))
