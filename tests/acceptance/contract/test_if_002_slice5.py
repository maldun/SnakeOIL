"""Contract check of IF-002 version 3 (additions of slice 5, stage 1).

The additions keep every old field; the checks of versions 1 and 2 stay as they are.
"""

import dataclasses

import pytest

from snakeoil.model import (
    ActionDef,
    ActionFlow,
    ActionParam,
    ActionUsage,
    Interface,
    NestedAction,
    Perform,
    PerformBinding,
    StructureModel,
)


def field_names(cls: type) -> list[str]:
    return [f.name for f in dataclasses.fields(cls)]


@pytest.mark.req("REQ-RDR-012")
def test_if_002_v3_new_types_have_the_documented_fields() -> None:
    """IF-002 v3: the new types have exactly the fields of the contract.

    Example: ActionParam(name, direction, type, line).
    """
    # Given the new types of the structure model
    # When their fields are listed
    # Then they are as the contract says
    assert field_names(ActionParam) == ["name", "direction", "type", "line"]
    assert field_names(ActionFlow) == ["name", "ends", "line"]
    assert field_names(NestedAction) == ["name", "line", "members", "doc"]
    assert field_names(ActionDef) == ["name", "line", "members", "doc"]
    assert field_names(ActionUsage) == ["name", "type", "line"]
    assert field_names(PerformBinding) == ["name", "direction", "port", "feature"]
    assert field_names(Perform) == ["usage", "action", "bindings", "line"]


@pytest.mark.req("REQ-RDR-012")
def test_if_002_v3_old_models_stay_valid() -> None:
    """IF-002 v3: a model built as in version 2 has empty new lists, an interface has no perform.

    Example: StructureModel("m") and Interface(name, ends, line).
    """
    # Given a model and an interface built with the version 2 fields
    model = StructureModel("m", [], [])
    interface = Interface("i", (("A", "p"), ("B", "q")), 3)

    # When the new fields are read
    # Then they are empty
    assert model.action_defs == []
    assert model.action_usages == []
    assert interface.perform is None
