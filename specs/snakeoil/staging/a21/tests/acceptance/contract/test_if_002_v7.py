"""Contract check of IF-002 version 7 (amendment A-21, stage 1): documentation of all elements.

Version 7 adds `doc` as the last field of six types, default empty; older checks stay as they are.
"""

import dataclasses

import pytest

from snakeoil.model import (
    ActionDef,
    NestedAction,
    NestedPart,
    StateDef,
    StateMachineDef,
    UnitType,
)

TYPES = [UnitType, NestedPart, ActionDef, NestedAction, StateMachineDef, StateDef]


@pytest.mark.req("REQ-SRD-080")
@pytest.mark.req("REQ-SWR-049")
@pytest.mark.parametrize("cls", TYPES, ids=lambda c: c.__name__)
def test_if_002_v7_doc_is_the_last_field_and_empty_by_default(cls: type) -> None:
    """IF-002 v7: `doc: list[str]` is the last field, default empty, so v6 models stay valid.

    Example: UnitType(name, base, line, doc).
    """
    # Given a type of the structure model
    # When its fields are listed
    fields = dataclasses.fields(cls)

    # Then the last one is doc, with an empty list as default
    assert fields[-1].name == "doc"
    assert fields[-1].default_factory() == []  # type: ignore[misc]
