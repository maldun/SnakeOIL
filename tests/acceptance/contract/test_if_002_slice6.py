"""Contract check of IF-002 version 4 (additions of slice 6, stage 1).

The additions keep every old field; the checks of versions 1 to 3 stay as they are.
"""

import dataclasses

import pytest

from snakeoil.model import (
    StateAction,
    StateDef,
    StateMachineDef,
    StructureModel,
    TransitionDef,
)


def field_names(cls: type) -> list[str]:
    return [f.name for f in dataclasses.fields(cls)]


@pytest.mark.req("REQ-RDR-013")
def test_if_002_v4_new_types_have_the_documented_fields() -> None:
    """IF-002 v4: the new types have exactly the fields of the contract.

    Example: TransitionDef(name, source, target, guard, trigger, line).
    """
    # Given the new types of the structure model
    # When their fields are listed
    # Then they are as the contract says
    assert field_names(StateAction) == ["name", "kind", "body", "line"]
    assert field_names(StateDef) == ["name", "initial", "actions", "line", "doc"]
    assert field_names(TransitionDef) == [
        "name",
        "source",
        "target",
        "guard",
        "trigger",
        "line",
    ]
    assert field_names(StateMachineDef) == [
        "name",
        "subject",
        "states",
        "transitions",
        "line",
        "doc",
    ]


@pytest.mark.req("REQ-RDR-013")
def test_if_002_v4_old_models_stay_valid() -> None:
    """IF-002 v4: a model built as in version 3 has an empty list of state machines.

    Example: StructureModel("m").
    """
    # Given a model built with the version 3 fields
    model = StructureModel("m", [], [])

    # When the new field is read
    # Then it is empty
    assert model.state_machines == []
