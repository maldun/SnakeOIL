"""Contract check of IF-002 version 5 (additions of slice 7, stage 1).

The additions have defaults and keep every old field; the checks of versions 1 to 4 stay.
"""

import dataclasses

import pytest

from snakeoil.model import (
    AttributeDef,
    AttributeType,
    PartDef,
    PartUsage,
    StructureModel,
)


def field_names(cls: type) -> list[str]:
    return [f.name for f in dataclasses.fields(cls)]


@pytest.mark.req("REQ-RDR-014")
def test_if_002_v5_changed_types_have_the_documented_fields() -> None:
    """IF-002 v5: the extended types have exactly the fields of the contract.

    Example: PartUsage(name, type, line, reference, lower, upper, subsets, redefines).
    """
    # Given the types extended in version 5
    # When their fields are listed
    # Then they are as the contract says
    assert field_names(PartDef) == [
        "name",
        "line",
        "members",
        "abstract",
        "general_types",
        "doc",
        "visibility",
    ]
    assert field_names(PartUsage) == [
        "name",
        "type",
        "line",
        "reference",
        "lower",
        "upper",
        "subsets",
        "redefines",
        "replaces",
    ]  # v14 adds replaces (A-92)
    assert field_names(AttributeType) == [
        "name",
        "line",
        "members",
        "doc",
        "visibility",
    ]


@pytest.mark.req("REQ-RDR-014")
def test_if_002_v5_old_elements_stay_valid_with_defaults() -> None:
    """IF-002 v5: elements built as in version 4 have the defaults of version 5.

    Example: PartUsage("eng", "Engine", 3) is no reference and has no multiplicity.
    """
    # Given elements built with the version 4 fields
    part = PartDef("Vehicle", 1)
    usage = PartUsage("eng", "Engine", 3)
    definition = AttributeType("Status", 2)

    # When the new fields are read
    # Then they hold the defaults: nothing marked, multiplicity 1 to 1 (none written)
    assert (part.abstract, part.general_types) == (False, [])
    assert (usage.reference, usage.lower, usage.upper) == (False, 1, 1)
    assert (usage.subsets, usage.redefines) == (None, None)
    assert definition.members == []
    assert isinstance(AttributeDef("m", "int", None, 1), AttributeDef)
    assert StructureModel("m").parts == []
