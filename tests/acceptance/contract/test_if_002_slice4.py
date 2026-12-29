"""Contract check of IF-002 version 2 (additions of slice 4, stage 1).

The additions keep every old field, so the checks of version 1 stay as they are.
"""

import dataclasses

import pytest

from snakeoil.model import (
    AttributeType,
    Interface,
    NestedPart,
    PortDecl,
    PortDefinition,
    PortUsage,
    StructureModel,
)


def field_names(cls: type) -> list[str]:
    return [f.name for f in dataclasses.fields(cls)]


@pytest.mark.req("REQ-RDR-011")
def test_if_002_v2_new_types_have_the_documented_fields() -> None:
    """IF-002 v2: the new types have exactly the fields of the contract.

    Example: PortUsage(name, type, conjugated, line).
    """
    # Given the new types of the structure model
    # When their fields are listed
    # Then they are as the contract says
    assert field_names(AttributeType) == [
        "name",
        "line",
        "members",
        "doc",
        "visibility",
    ]
    assert field_names(PortDefinition) == [
        "name",
        "features",
        "line",
        "doc",
        "visibility",
    ]
    assert field_names(PortUsage) == [
        "name",
        "type",
        "conjugated",
        "line",
        "replaces",
    ]  # v14 adds replaces (A-92)
    assert field_names(NestedPart) == ["name", "line", "members", "doc"]
    assert field_names(Interface) == [
        "name",
        "ends",
        "line",
        "perform",
    ]  # v3 adds perform (A-12)


@pytest.mark.req("REQ-RDR-011")
def test_if_002_v2_old_models_stay_valid() -> None:
    """IF-002 v2: a model built as in version 1 has empty new lists.

    Example: StructureModel("m", [], []).
    """
    # Given a model built with the three version 1 fields
    model = StructureModel("m", [], [])

    # When its new lists are read
    # Then they are empty
    assert model.attribute_types == []
    assert model.port_defs == []
    assert (
        PortDefinition("P", [PortDecl("a", "out", "int", 2)], 1).features[0].name == "a"
    )
