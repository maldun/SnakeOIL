"""IF-002 v13: an asserted relation and the formula of an attribute (A-88, A-89)."""

import dataclasses

import pytest

from snakeoil import model


@pytest.mark.req("REQ-SRD-135")
@pytest.mark.req("REQ-SRD-136")
def test_if_002_v12_has_the_documented_fields() -> None:
    """IF-002 v13: `AssertConstraint(name, formula, line, doc)`.

    Example: a relation without a docstring has an empty `doc`.
    """
    # Given the model module
    # When the types are looked up
    relation = getattr(model, "AssertConstraint", None)

    # Then they have these fields, and formula and documentation are empty by default
    assert relation is not None
    names = [f.name for f in dataclasses.fields(relation)]
    assert names == ["name", "formula", "line", "doc"]
    assert relation("r", model.Const(True), 1).doc == []
    assert model.AttributeDef("x", "float", None, 1).formula is None
