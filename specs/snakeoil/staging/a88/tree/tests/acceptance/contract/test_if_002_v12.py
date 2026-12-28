"""IF-002 v12: an asserted relation and the formula of an attribute (A-88)."""

import dataclasses

import pytest

from snakeoil import model


@pytest.mark.req("REQ-SRD-135")
@pytest.mark.req("REQ-SRD-136")
def test_if_002_v12_has_the_documented_fields() -> None:
    """IF-002 v12: `AssertConstraint(name, formula, line)` and `AttributeDef.formula`.

    Example: a relation without a name has `name` None.
    """
    # Given the model module
    # When the types are looked up
    relation = getattr(model, "AssertConstraint", None)

    # Then they have these fields, and the formula is none by default
    assert relation is not None
    assert [f.name for f in dataclasses.fields(relation)] == ["name", "formula", "line"]
    assert model.AttributeDef("x", "float", None, 1).formula is None
