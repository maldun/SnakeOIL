"""Contract check of IF-002 version 8 (additions of slice 9, stage 1).

The additions have defaults and keep every old field; the checks of versions 1 to 7 stay.
"""

import dataclasses

import pytest

from snakeoil.model import (
    ContextRef,
    DerivationDef,
    DerivationEnd,
    DerivationUse,
    RequirementDecl,
    SatisfyDecl,
    StructureModel,
    UsageContext,
    UsageDecl,
)


def field_names(cls: type) -> list[str]:
    return [f.name for f in dataclasses.fields(cls)]


@pytest.mark.req("REQ-RDR-016")
def test_if_002_v8_old_models_stay_valid_with_defaults() -> None:
    """IF-002 v8: a model built as in version 7 has empty derivation lists.

    Example: StructureModel("m") has no requirement definitions and no contexts.
    """
    # Given a model built with the version 7 fields only
    model = StructureModel("m")

    # When the new fields are read
    # Then they are empty lists
    assert (
        model.requirement_defs,
        model.derivation_defs,
        model.usages,
        model.contexts,
    ) == ([], [], [], [])


@pytest.mark.req("REQ-RDR-016")
def test_if_002_v8_new_types_have_the_documented_fields() -> None:
    """IF-002 v8: the new types and the extended model have exactly the fields of the contract.

    Example: SatisfyDecl(name, requirement, path, line).
    """
    # Given the types added or extended in version 8
    # When their fields are listed
    # Then they are as the contract says
    assert field_names(RequirementDecl) == ["name", "line", "doc"]
    assert field_names(DerivationEnd) == ["name", "kind", "type", "line"]
    assert field_names(DerivationDef) == ["name", "ends", "line", "doc"]
    assert field_names(UsageDecl) == ["name", "type", "line", "usages"]
    assert field_names(ContextRef) == ["name", "line"]
    assert field_names(SatisfyDecl) == ["name", "requirement", "path", "line"]
    assert field_names(DerivationUse) == ["definition", "bindings", "line", "name"]
    assert field_names(UsageContext) == ["name", "line", "members", "doc"]
    assert field_names(StructureModel)[-4:] == [
        "requirement_defs",
        "derivation_defs",
        "usages",
        "contexts",
    ]


@pytest.mark.req("REQ-RDR-016")
def test_if_002_v8_new_elements_have_their_defaults() -> None:
    """IF-002 v8: documentation, nested usages and the name of a derivation usage default to none.

    Example: DerivationUse("StopDerivation", [("stop", "a")], 9) is anonymous.
    """
    # Given the new elements built with the required fields only
    requirement = RequirementDecl("StopInTime", 3)
    definition = DerivationDef("StopDerivation", [], 4)
    usage = UsageDecl("vehicle", "Vehicle", 5)
    use = DerivationUse("StopDerivation", [("stop", "a")], 9)
    context = UsageContext("SafetyCase", 7, [])

    # When the optional fields are read
    # Then they hold the defaults
    assert requirement.doc == []
    assert definition.doc == []
    assert usage.usages == []
    assert use.name is None
    assert context.doc == []
