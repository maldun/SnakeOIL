"""Checks of the structure writer for slice 8 (N-3, N-3.1, stage 1): package forms.

The writer is built against hand-made structure models (IF-002 v6), not against the reader.
Expected SysML lines are asserted as exact strings (TR-SL8-003).
"""

from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import (
    AliasDecl,
    AttributeDef,
    AttributeType,
    CommentDecl,
    ImportDecl,
    PartDef,
    PortDefinition,
    PortDecl,
    StructureModel,
)
from snakeoil.writer import write_structure

GOLDEN = Path(__file__).resolve().parents[2] / "helpers" / "golden"


def write(model: StructureModel) -> str:
    diagnostics = Diagnostics()
    text = write_structure(model, diagnostics)
    assert diagnostics.problems == []
    return text


def write_with_errors(model: StructureModel) -> list[Problem]:
    diagnostics = Diagnostics()
    write_structure(model, diagnostics)
    return [p for p in diagnostics.problems if p.kind == "error"]


@pytest.mark.req("REQ-SWR-044")
def test_tc_swr_048_imports_follow_the_standard_import_in_source_order() -> None:
    """TC-SWR-048: library imports are private import lines after the standard import.

    Example: `private import ISQ::TorqueValue;`.
    """
    # Given a model with two private imports
    model = StructureModel(
        "m",
        imports=[
            ImportDecl("ISQ", "TorqueValue", 3),
            ImportDecl("ScalarValues", "Integer", 4),
        ],
    )

    # When it is written
    lines = write(model).splitlines()

    # Then the three import lines follow each other under the package line
    assert lines[:5] == [
        "package M {",
        "    private import ScalarValues::*;",
        "    private import ISQ::TorqueValue;",
        "    private import ScalarValues::Integer;",
        "}",
    ]


@pytest.mark.req("REQ-SWR-045")
def test_tc_swr_049_a_public_import_has_the_keyword() -> None:
    """TC-SWR-049: a public import is written `public import`.

    Example: `public import ISQ::TorqueValue;`.
    """
    # Given a model with a public import
    model = StructureModel("m", imports=[ImportDecl("ISQ", "TorqueValue", 3, True)])

    # When it is written
    text = write(model)

    # Then the public line is there and no private line for it
    assert "    public import ISQ::TorqueValue;" in text.splitlines()
    assert "private import ISQ::TorqueValue;" not in text


@pytest.mark.req("REQ-SWR-046")
def test_tc_swr_050_marked_definitions_have_a_visibility_keyword() -> None:
    """TC-SWR-050: private and public stand before part def, attribute def and port def.

    Example: `private part def Automobile {`.
    """
    # Given marked definitions and an unmarked part
    model = StructureModel(
        "m",
        parts=[
            PartDef("Automobile", 1, visibility="private"),
            PartDef("Engine", 2),
        ],
        attribute_types=[AttributeType("Status", 3, visibility="public")],
        port_defs=[
            PortDefinition("Link", [PortDecl("x", "in", "int", 5)], 4, visibility="private")
        ],
    )

    # When it is written
    lines = write(model).splitlines()

    # Then each marked definition has its keyword and the unmarked one has none
    assert "    private part def Automobile {" in lines
    assert "    public attribute def Status {" in lines
    assert "    private port def Link {" in lines
    assert "    part def Engine {" in lines


@pytest.mark.req("REQ-SWR-047")
def test_tc_swr_051_aliases_are_written() -> None:
    """TC-SWR-051: an alias is `alias <Name> for <Target>;`, a library target is qualified.

    Example: `alias Torque for ISQ::TorqueValue;`.
    """
    # Given a part and two aliases
    model = StructureModel(
        "m",
        parts=[PartDef("Automobile", 1)],
        aliases=[
            AliasDecl("Car", "Automobile", 5),
            AliasDecl("Torque", "ISQ::TorqueValue", 6),
        ],
    )

    # When it is written
    text = write(model)

    # Then both alias lines are there, each after a blank line
    assert "\n\n    alias Car for Automobile;\n" in text
    assert "\n\n    alias Torque for ISQ::TorqueValue;\n" in text


@pytest.mark.req("REQ-SWR-048")
def test_tc_swr_052_an_alias_with_documentation_or_comments_has_a_body() -> None:
    """TC-SWR-052: a body for an alias with doc or comment, a semicolon for one without.

    Example: `alias Car for Automobile { doc /* Alias doc. */ }`.
    """
    # Given three aliases
    model = StructureModel(
        "m",
        parts=[PartDef("Automobile", 1)],
        aliases=[
            AliasDecl("Car", "Automobile", 5, doc=["Alias doc."]),
            AliasDecl("Auto", "Automobile", 6, comments=[["Alias note."]]),
            AliasDecl("Torque", "ISQ::TorqueValue", 7),
        ],
    )

    # When they are written
    text = write(model)

    # Then the first two have a body and the third a semicolon
    assert (
        "    alias Car for Automobile {\n        doc /* Alias doc. */\n    }\n" in text
    )
    assert (
        "    alias Auto for Automobile {\n        comment /* Alias note. */\n    }\n"
        in text
    )
    assert "    alias Torque for ISQ::TorqueValue;\n" in text


@pytest.mark.req("REQ-SWR-049")
def test_tc_swr_053_documentation_is_the_first_element() -> None:
    """TC-SWR-053: the doc block of the package and of a part is its first element.

    Example: `doc /* Package doc. */` after the package line.
    """
    # Given a package doc and a part with two doc lines
    model = StructureModel(
        "m",
        doc=["Package doc."],
        parts=[PartDef("Automobile", 1, doc=["One.", "Two."])],
    )

    # When it is written
    lines = write(model).splitlines()

    # Then the package doc follows the package line and the part doc opens the part
    assert lines[1] == "    doc /* Package doc. */"
    start = lines.index("    part def Automobile {")
    assert lines[start + 1 : start + 5] == [
        "        doc /*",
        "         * One.",
        "         * Two.",
        "         */",
    ]


@pytest.mark.req("REQ-SWR-050")
def test_tc_swr_054_comments_are_written() -> None:
    """TC-SWR-054: a named comment and a comment about an element.

    Example: `comment about Automobile /* About. */`.
    """
    # Given a named comment and a comment about Automobile
    model = StructureModel(
        "m",
        parts=[PartDef("Automobile", 1)],
        comments=[
            CommentDecl(["Named."], 5, name="Comment1"),
            CommentDecl(["About."], 6, about="Automobile"),
        ],
    )

    # When it is written
    text = write(model)

    # Then both lines are there, each after a blank line
    assert "\n\n    comment Comment1 /* Named. */\n" in text
    assert "\n\n    comment about Automobile /* About. */\n" in text


@pytest.mark.req("REQ-SWR-051")
def test_tc_swr_055_a_library_type_is_written_qualified() -> None:
    """TC-SWR-055: an attribute typed by a library member keeps the qualified name.

    Example: `attribute torque : ISQ::TorqueValue;`.
    """
    # Given a part with a member typed ISQ::TorqueValue
    model = StructureModel(
        "m",
        parts=[
            PartDef("Axle", 1, [AttributeDef("torque", "ISQ::TorqueValue", None, 2)])
        ],
    )

    # When it is written
    text = write(model)

    # Then the line has the qualified type
    assert "        attribute torque : ISQ::TorqueValue;" in text.splitlines()


@pytest.mark.req("REQ-SWR-052")
def test_tc_swr_056_alias_names_must_be_distinct() -> None:
    """TC-SWR-056: two aliases that become the same name, or an alias named like a definition.

    Example: aliases Car and car; the alias Automobile next to the part Automobile.
    """
    # Given the two clashes in two models
    twice = StructureModel(
        "m",
        parts=[PartDef("Automobile", 1)],
        aliases=[
            AliasDecl("Car", "Automobile", 5),
            AliasDecl("car", "Automobile", 6),
        ],
    )
    like_part = StructureModel(
        "m",
        parts=[PartDef("Automobile", 1), PartDef("Engine", 2)],
        aliases=[AliasDecl("Automobile", "Engine", 6)],
    )

    # When they are written
    first = write_with_errors(twice)
    second = write_with_errors(like_part)

    # Then each gives one error that names both
    assert len(first) == 1
    assert "Car" in first[0].message and "car" in first[0].message
    assert len(second) == 1
    assert second[0].message.count("Automobile") >= 2


@pytest.mark.req("REQ-SWR-053")
def test_tc_swr_057_the_order_of_a_package() -> None:
    """TC-SWR-057: documentation, standard import, imports, definitions, aliases, comments.

    Example: a model given in the opposite order is written in the fixed order.
    """
    # Given a model with every kind of element
    model = StructureModel(
        "m",
        doc=["Package doc."],
        imports=[ImportDecl("ISQ", "TorqueValue", 2, True)],
        parts=[PartDef("Automobile", 3)],
        aliases=[AliasDecl("Car", "Automobile", 4)],
        comments=[CommentDecl(["Note."], 5, name="Comment1")],
    )

    # When it is written
    text = write(model)

    # Then the elements appear in the fixed order
    marks = [
        "doc /* Package doc. */",
        "private import ScalarValues::*;",
        "public import ISQ::TorqueValue;",
        "part def Automobile {",
        "alias Car for Automobile;",
        "comment Comment1 /* Note. */",
    ]
    positions = [text.index(m) for m in marks]
    assert positions == sorted(positions)


def packages_model() -> StructureModel:
    return StructureModel(
        "corpus_packages",
        doc=[
            "Packages: an original example model of SnakeOIL (the forms of OMG training lesson 01, Package Example)."
        ],
        imports=[ImportDecl("ISQ", "TorqueValue", 8, True)],
        parts=[PartDef("Automobile", 12, visibility="private")],
        aliases=[
            AliasDecl("Car", "Automobile", 15),
            AliasDecl("Torque", "ISQ::TorqueValue", 16),
        ],
    )


def comments_model() -> StructureModel:
    return StructureModel(
        "corpus_comments",
        doc=[
            "Comments: an original example model of SnakeOIL (the forms of OMG training lesson 01, Comment Example)."
        ],
        parts=[PartDef("Automobile", 10)],
        aliases=[
            AliasDecl(
                "Car",
                "Automobile",
                15,
                comments=[["This is a comment annotating its alias."]],
            ),
            AliasDecl("Torque", "ISQ::TorqueValue", 17),
        ],
        comments=[
            CommentDecl(["This is a named comment."], 8, name="Comment1"),
            CommentDecl(
                ["This is an unnamed comment about an element."],
                13,
                about="Automobile",
            ),
        ],
    )


def documentation_model() -> StructureModel:
    return StructureModel(
        "corpus_documentation",
        doc=[
            "Documentation: an original example model of SnakeOIL (the forms of OMG training lesson 01, Documentation Example)."
        ],
        parts=[
            PartDef(
                "Automobile",
                9,
                doc=["This is the documentation of Automobile."],
            )
        ],
        aliases=[
            AliasDecl(
                "Car",
                "Automobile",
                13,
                doc=["This is the documentation of the alias."],
            ),
            AliasDecl("Torque", "ISQ::TorqueValue", 15),
        ],
    )


@pytest.mark.req("REQ-WRT-010")
@pytest.mark.parametrize(
    ("build", "golden"),
    [
        (packages_model, "corpus_packages.sysml"),
        (comments_model, "corpus_comments.sysml"),
        (documentation_model, "corpus_documentation.sysml"),
    ],
    ids=["packages", "comments", "documentation"],
)
def test_tc_wrt_010_the_package_models_are_written_as_the_golden_text(
    build: object, golden: str
) -> None:
    """TC-WRT-010: the hand-made models of training 01 give the golden texts.

    Example: `corpus_comments.sysml` with the named comment, the comment about Automobile
    and the alias body.
    """
    # Given the hand-made model of one example
    assert callable(build)
    model = build()

    # When it is written
    text = write(model)

    # Then the text equals the golden file byte for byte
    assert text == (GOLDEN / golden).read_text()
