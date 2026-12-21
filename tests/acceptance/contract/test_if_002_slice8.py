"""Contract check of IF-002 version 6 (additions of slice 8, stage 1).

The additions have defaults and keep every old field; the checks of versions 1 to 5 stay.
"""

import dataclasses

import pytest

from snakeoil.model import (
    AliasDecl,
    AttributeType,
    CommentDecl,
    ImportDecl,
    PartDef,
    PortDefinition,
    StructureModel,
)


def field_names(cls: type) -> list[str]:
    return [f.name for f in dataclasses.fields(cls)]


@pytest.mark.req("REQ-RDR-015")
def test_if_002_v6_old_elements_stay_valid_with_defaults() -> None:
    """IF-002 v6: elements built as in version 5 have the defaults of version 6.

    Example: PartDef("Vehicle", 1) has no documentation and no visibility.
    """
    # Given elements built with the version 5 fields
    part = PartDef("Vehicle", 1)
    definition = AttributeType("Status", 2)
    port_definition = PortDefinition("Link", [], 3)
    model = StructureModel("m")

    # When the new fields are read
    # Then they hold the defaults: no documentation, no visibility, nothing declared
    assert (part.doc, part.visibility) == ([], None)
    assert (definition.doc, definition.visibility) == ([], None)
    assert (port_definition.doc, port_definition.visibility) == ([], None)
    assert (model.doc, model.imports, model.aliases, model.comments) == (
        [],
        [],
        [],
        [],
    )


@pytest.mark.req("REQ-RDR-015")
def test_if_002_v6_changed_and_new_types_have_the_documented_fields() -> None:
    """IF-002 v6: the extended and the new types have exactly the fields of the contract.

    Example: ImportDecl(package, name, line, public).
    """
    # Given the types extended or added in version 6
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
    assert field_names(ImportDecl) == ["package", "name", "line", "public"]
    assert field_names(AliasDecl) == ["name", "target", "line", "doc", "comments"]
    assert field_names(CommentDecl) == ["text", "line", "name", "about"]
    assert field_names(StructureModel)[-8:-4] == [
        "doc",
        "imports",
        "aliases",
        "comments",
    ]


@pytest.mark.req("REQ-RDR-015")
def test_if_002_v6_new_elements_have_their_defaults() -> None:
    """IF-002 v6: an import is private, an alias has nothing attached, a comment is unnamed.

    Example: ImportDecl("ISQ", "TorqueValue", 3).
    """
    # Given the new elements built with the required fields only
    imported = ImportDecl("ISQ", "TorqueValue", 3)
    alias = AliasDecl("Car", "Automobile", 8)
    comment = CommentDecl(["A comment."], 9)

    # When the optional fields are read
    # Then they hold the defaults
    assert imported.public is False
    assert (alias.doc, alias.comments) == ([], [])
    assert (comment.name, comment.about) == (None, None)
