"""Checks of the structure reader for slice 8 (N-2, N-2.1, stage 1): package forms.

Sources are small complete files; expected line numbers are found with `line_of`, the line
of a unique snippet, so the scenarios do not depend on counting (TR-SL8-002).
"""

from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import AttributeDef, PartDef, StructureModel
from snakeoil.reader import read_model, read_source

ROOT = Path(__file__).resolve().parents[3]
HEADER = (
    "import snakeoil.lib.isq as isq\n"
    "from snakeoil import (\n"
    "    Attribute, Part, PortDef, attribute, comment, doc, private, public,\n"
    "    public_import,\n"
    ")\n"
    "from snakeoil.lib.isq import TorqueValue\n"
    "from snakeoil.lib.scalar_values import Integer\n\n\n"
)


def read(body: str, header: str = HEADER) -> tuple[StructureModel, Diagnostics, str]:
    source = header + body
    diagnostics = Diagnostics()
    return read_source(source, "m.pyoil", diagnostics), diagnostics, source


def line_of(source: str, snippet: str) -> int:
    assert source.count(snippet) == 1, snippet
    return source[: source.index(snippet)].count("\n") + 1


def errors(diagnostics: Diagnostics) -> list[Problem]:
    return [p for p in diagnostics.problems if p.kind == "error"]


def part(model: StructureModel, name: str) -> PartDef:
    found = [p for p in model.parts if p.name == name]
    assert len(found) == 1, name
    return found[0]


def example(name: str) -> StructureModel:
    diagnostics = Diagnostics()
    model = read_model(ROOT / "examples" / f"corpus_{name}.pyoil", diagnostics)
    assert diagnostics.problems == []
    return model


@pytest.mark.req("REQ-SRD-071")
def test_tc_srd_071_library_imports_are_read() -> None:
    """TC-SRD-071: `from snakeoil.lib.<module> import <name>` is a private import.

    Example: isq gives ISQ, scalar_values gives ScalarValues.
    """
    # Given the two imports of the header at their lines
    # When it is read
    model, diagnostics, source = read("class A(Part): ...\n")

    # Then two private imports in source order, and no problem
    assert diagnostics.problems == []
    assert [(i.package, i.name, i.public) for i in model.imports] == [
        ("ISQ", "TorqueValue", False),
        ("ScalarValues", "Integer", False),
    ]
    assert [i.line for i in model.imports] == [
        line_of(source, "from snakeoil.lib.isq import TorqueValue"),
        line_of(source, "from snakeoil.lib.scalar_values import Integer"),
    ]


@pytest.mark.req("REQ-SRD-072")
def test_tc_srd_072_an_unknown_library_module_is_an_error() -> None:
    """TC-SRD-072: a module of snakeoil.lib without an entry in the table is reported.

    Example: `from snakeoil.lib.mass import Kilogram`.
    """
    # Given an import of the module mass
    # When it is read
    model, diagnostics, source = read(
        "from snakeoil.lib.mass import Kilogram\n\n\nclass A(Part): ...\n"
    )

    # Then one error names the module at its line, and the import is not in the model
    (error,) = errors(diagnostics)
    assert "mass" in error.message
    assert error.line == line_of(source, "from snakeoil.lib.mass import Kilogram")
    assert all(i.name != "Kilogram" for i in model.imports)


@pytest.mark.req("REQ-SRD-073")
def test_tc_srd_073_a_module_alias_gives_the_qualified_name() -> None:
    """TC-SRD-073: `isq.TorqueValue` is the type ISQ::TorqueValue and adds no import.

    Example: `torque: attribute[isq.TorqueValue]`.
    """
    # Given a part with a member typed by the qualified name
    model, diagnostics, _ = read(
        "class Axle(Part):\n    torque: attribute[isq.TorqueValue]\n"
    )

    # When it is read
    # Then the member has the qualified type; the module alias is no import
    assert diagnostics.problems == []
    (member,) = part(model, "Axle").members
    assert isinstance(member, AttributeDef)
    assert member.type == "ISQ::TorqueValue"
    assert [i.name for i in model.imports] == ["TorqueValue", "Integer"]


@pytest.mark.req("REQ-SRD-074")
def test_tc_srd_074_an_unknown_module_alias_is_an_error() -> None:
    """TC-SRD-074: `unknown.Mass` without such an import is reported with the name.

    Example: `x: attribute[unknown.Mass]`.
    """
    # Given a member that uses a module alias nobody imported
    _, diagnostics, source = read(
        "class Axle(Part):\n    x: attribute[unknown.Mass]\n"
    )

    # When it is read
    # Then one error names unknown at the line of the member
    (error,) = errors(diagnostics)
    assert "unknown" in error.message
    assert error.line == line_of(source, "    x: attribute[unknown.Mass]")


@pytest.mark.req("REQ-SRD-075")
def test_tc_srd_075_public_import_makes_an_import_public() -> None:
    """TC-SRD-075: `public_import(TorqueValue)` makes that import public, the other stays private.

    Example: `public import ISQ::TorqueValue;`.
    """
    # Given the header imports and public_import for one of them
    model, diagnostics, _ = read("public_import(TorqueValue)\n")

    # When it is read
    # Then TorqueValue is public and Integer is private
    assert diagnostics.problems == []
    assert {i.name: i.public for i in model.imports} == {
        "TorqueValue": True,
        "Integer": False,
    }


@pytest.mark.req("REQ-SRD-076")
def test_tc_srd_076_visibility_marks_are_read() -> None:
    """TC-SRD-076: @private and @public set the visibility of part, attribute and port classes.

    Example: `@private class Automobile(Part)`.
    """
    # Given marked and unmarked definitions
    model, diagnostics, _ = read(
        "@private\nclass A(Part): ...\n\n\n"
        "@public\nclass B(Part): ...\n\n\n"
        "class C(Part): ...\n\n\n"
        "@private\nclass L(Attribute): ...\n\n\n"
        "@private\nclass Q(PortDef): ...\n"
    )

    # When it is read
    # Then the visibilities are as marked and no problem is reported
    assert diagnostics.problems == []
    assert [(p.name, p.visibility) for p in model.parts] == [
        ("A", "private"),
        ("B", "public"),
        ("C", None),
    ]
    assert [a.visibility for a in model.attribute_types] == ["private"]
    assert [d.visibility for d in model.port_defs] == ["private"]


@pytest.mark.req("REQ-SRD-077")
def test_tc_srd_077_misused_visibility_marks_are_errors() -> None:
    """TC-SRD-077: arguments, a wrong kind of class and public_import of a non-import are errors.

    Example: `public_import(Missing)`.
    """
    # Given three misuses
    _, diagnostics, source = read(
        "@private()\nclass A(Part): ...\n\n\n"
        "from snakeoil import Action\n\n\n"
        "@private\nclass S(Action): ...\n\n\n"
        "public_import(Missing)\n"
    )

    # When it is read
    # Then three errors, one at each misuse
    found = errors(diagnostics)
    assert sorted(e.line for e in found) == sorted(
        [
            line_of(source, "@private()"),
            line_of(source, "@private\nclass S(Action)"),
            line_of(source, "public_import(Missing)"),
        ]
    )


@pytest.mark.req("REQ-SRD-078")
def test_tc_srd_078_aliases_are_read() -> None:
    """TC-SRD-078: `Car = Automobile` and `Torque = isq.TorqueValue` are aliases.

    Example: alias Car for Automobile; alias Torque for ISQ::TorqueValue;
    """
    # Given a part and two aliases
    model, diagnostics, source = read(
        "class Automobile(Part): ...\n\n\n"
        "Car = Automobile\n"
        "Torque = isq.TorqueValue\n"
    )

    # When it is read
    # Then both aliases are there in source order with their targets and lines
    assert diagnostics.problems == []
    assert [(a.name, a.target) for a in model.aliases] == [
        ("Car", "Automobile"),
        ("Torque", "ISQ::TorqueValue"),
    ]
    assert [a.line for a in model.aliases] == [
        line_of(source, "Car = Automobile"),
        line_of(source, "Torque = isq.TorqueValue"),
    ]


@pytest.mark.req("REQ-SRD-079")
def test_tc_srd_079_a_bad_alias_is_an_error() -> None:
    """TC-SRD-079: an unknown target and a taken name are reported, a good alias is kept.

    Example: `Car = Unknown`.
    """
    # Given an unknown target, a good alias and a second alias with the same name
    model, diagnostics, source = read(
        "class Automobile(Part): ...\n\n\n"
        "Car = Unknown\n"
        "Auto = Automobile\n"
        "Auto = Automobile\n"
    )

    # When it is read
    # Then the errors are at the first and the third statement; one Auto alias remains
    found = errors(diagnostics)
    assert len(found) == 2
    assert "Unknown" in found[0].message
    assert found[0].line == line_of(source, "Car = Unknown")
    assert "Auto" in found[1].message
    third = source.count("\n", 0, source.rindex("Auto = Automobile")) + 1
    assert found[1].line == third
    assert [a.name for a in model.aliases] == ["Auto"]


@pytest.mark.req("REQ-SRD-080")
def test_tc_srd_080_docstrings_are_documentation() -> None:
    """TC-SRD-080: module and class docstrings are the documentation; blank ones are none.

    Example: the docstring of Automobile.
    """
    # Given documented, undocumented and blank-documented definitions
    model, diagnostics, _ = read(
        "class Automobile(Part):\n    '''Documentation of Automobile.'''\n\n\n"
        "class Status(Attribute):\n    '''Documentation of Status.'''\n\n\n"
        "class Link(PortDef):\n    '''Documentation of Link.'''\n\n\n"
        "class Plain(Part): ...\n\n\n"
        "class Blank(Part):\n    '''\n    '''\n",
        header='"""Documentation of the package."""\n\n' + HEADER,
    )

    # When it is read
    # Then the package and three definitions have their lines; Plain and Blank have none
    assert diagnostics.problems == []
    assert model.doc == ["Documentation of the package."]
    assert part(model, "Automobile").doc == ["Documentation of Automobile."]
    assert model.attribute_types[0].doc == ["Documentation of Status."]
    assert model.port_defs[0].doc == ["Documentation of Link."]
    assert part(model, "Plain").doc == []
    assert part(model, "Blank").doc == []


@pytest.mark.req("REQ-SRD-081")
def test_tc_srd_081_documentation_keeps_its_lines() -> None:
    """TC-SRD-081: the lines stay in order, an empty line stays, the indentation is removed.

    Example: `First line.`, an empty line, `Second.`.
    """
    # Given a docstring of three lines inside an indented class body
    model, _, _ = read(
        "class A(Part):\n"
        '    """First line.\n\n    Second.\n    """\n'
    )

    # When it is read
    # Then the three lines are there without the indentation
    assert part(model, "A").doc == ["First line.", "", "Second."]


@pytest.mark.req("REQ-SRD-082")
def test_tc_srd_082_comments_are_read() -> None:
    """TC-SRD-082: `comment("t")` and `Name = comment("t")` are comments, the second one named.

    Example: `Comment1 = comment("Named.")`.
    """
    # Given an unnamed and a named comment
    model, diagnostics, source = read(
        'comment("Unnamed.")\nComment1 = comment("Named.")\n'
    )

    # When it is read
    # Then two comments in source order with their names and lines
    assert diagnostics.problems == []
    assert [(c.name, c.text, c.about) for c in model.comments] == [
        (None, ["Unnamed."], None),
        ("Comment1", ["Named."], None),
    ]
    assert [c.line for c in model.comments] == [
        line_of(source, 'comment("Unnamed.")'),
        line_of(source, 'Comment1 = comment("Named.")'),
    ]


@pytest.mark.req("REQ-SRD-083")
def test_tc_srd_083_a_comment_about_an_element() -> None:
    """TC-SRD-083: `comment("t", about=X)` is about a part, or about an alias inside the alias.

    Example: `comment("About.", about=Automobile)`.
    """
    # Given a part, an alias and a comment about each
    model, diagnostics, _ = read(
        "class Automobile(Part): ...\n\n\n"
        "Car = Automobile\n"
        'comment("About.", about=Automobile)\n'
        'comment("Alias.", about=Car)\n'
    )

    # When it is read
    # Then the first is a model comment about Automobile, the second sits in the alias
    assert diagnostics.problems == []
    assert [(c.text, c.about) for c in model.comments] == [(["About."], "Automobile")]
    assert model.aliases[0].comments == [["Alias."]]


@pytest.mark.req("REQ-SRD-084")
def test_tc_srd_084_documentation_of_an_alias() -> None:
    """TC-SRD-084: `doc("t", about=Car)` is the documentation of the alias Car.

    Example: `doc("Alias doc.", about=Car)`.
    """
    # Given a part, an alias and a doc about the alias
    model, diagnostics, _ = read(
        "class Automobile(Part): ...\n\n\n"
        "Car = Automobile\n"
        'doc("Alias doc.", about=Car)\n'
    )

    # When it is read
    # Then the alias has the documentation
    assert diagnostics.problems == []
    assert model.aliases[0].doc == ["Alias doc."]


@pytest.mark.req("REQ-SRD-085")
def test_tc_srd_085_bad_comment_and_doc_are_errors() -> None:
    """TC-SRD-085: a non-string text, an unknown `about` and a doc about a part are errors.

    Example: `comment(5)`.
    """
    # Given three bad statements
    _, diagnostics, source = read(
        "class Automobile(Part): ...\n\n\n"
        "comment(5)\n"
        'comment("t", about=Missing)\n'
        'doc("t", about=Automobile)\n'
    )

    # When it is read
    # Then three errors, one at each statement
    assert sorted(e.line for e in errors(diagnostics)) == [
        line_of(source, "comment(5)"),
        line_of(source, 'comment("t", about=Missing)'),
        line_of(source, 'doc("t", about=Automobile)'),
    ]


@pytest.mark.req("REQ-SRD-086")
def test_tc_srd_086_an_imported_name_is_an_attribute_type() -> None:
    """TC-SRD-086: after a library import its name types an attribute; an unknown name is an error.

    Example: `torque: attribute[TorqueValue]`.
    """
    # Given a part with an imported type and an unknown type
    model, diagnostics, source = read(
        "class Axle(Part):\n"
        "    torque: attribute[TorqueValue]\n"
        "    mass: attribute[Unknown]\n"
    )

    # When it is read
    # Then torque has the type TorqueValue and one error names Unknown at its line
    axle = part(model, "Axle")
    torque = next(m for m in axle.members if isinstance(m, AttributeDef))
    assert torque.type == "TorqueValue"
    (error,) = errors(diagnostics)
    assert "Unknown" in error.message
    assert error.line == line_of(source, "    mass: attribute[Unknown]")


@pytest.mark.req("REQ-RDR-015")
def test_tc_rdr_015_the_package_examples_are_read_as_a_whole() -> None:
    """TC-RDR-015: the three package originals give the elements of training 01.

    Example: `examples/corpus_packages.pyoil`.
    """
    # Given the three originals
    # When each is read
    packages = example("packages")
    comments = example("comments")
    documentation = example("documentation")

    # Then packages: the public import, the private part, both aliases and the package doc
    assert [(i.package, i.name, i.public) for i in packages.imports] == [
        ("ISQ", "TorqueValue", True)
    ]
    assert [(p.name, p.visibility) for p in packages.parts] == [
        ("Automobile", "private")
    ]
    assert [(a.name, a.target) for a in packages.aliases] == [
        ("Car", "Automobile"),
        ("Torque", "ISQ::TorqueValue"),
    ]
    assert packages.doc != []

    # And comments: the named comment, the comment about Automobile, the comment about Car
    assert [(c.name, c.about) for c in comments.comments] == [
        ("Comment1", None),
        (None, "Automobile"),
    ]
    assert comments.aliases[0].name == "Car"
    assert comments.aliases[0].comments == [["This is a comment annotating its alias."]]

    # And documentation: the part and the alias Car have their documentation
    assert part(documentation, "Automobile").doc == [
        "This is the documentation of Automobile."
    ]
    assert documentation.aliases[0].doc == ["This is the documentation of the alias."]
