"""Checks of the structure reader for amendment A-20 (N-2, N-2.1, stage 1): package form problems.

Findings F-1 to F-4 and F-6 of the slice 8 verification. Sources are small complete files;
expected line numbers are found with `line_of`, the line of a unique snippet (TR-SL8-002).
Problems are asserted by kind, line and the names in the message, not by wording.
"""

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import AttributeDef, PartDef, StructureModel
from snakeoil.reader import read_source

HEADER = (
    "import snakeoil.lib.isq as isq\n"
    "from snakeoil import (\n"
    "    Attribute, Part, PortDef, attribute, comment, doc, private, public,\n"
    "    public_import,\n"
    ")\n"
    "from snakeoil.lib.isq import TorqueValue\n"
    "from snakeoil.lib.scalar_values import Integer\n\n\n"
)
BARE = "from snakeoil import Attribute, Part, attribute, comment, doc\n\n\n"


def read(body: str, header: str = HEADER) -> tuple[StructureModel, Diagnostics, str]:
    source = header + body
    diagnostics = Diagnostics()
    return read_source(source, "m.pyoil", diagnostics), diagnostics, source


def line_of(source: str, snippet: str) -> int:
    assert source.count(snippet) == 1, snippet
    return source[: source.index(snippet)].count("\n") + 1


def last_line_of(source: str, snippet: str) -> int:
    return source[: source.rindex(snippet)].count("\n") + 1


def of_kind(diagnostics: Diagnostics, kind: str) -> list[Problem]:
    return [p for p in diagnostics.problems if p.kind == kind]


def errors(diagnostics: Diagnostics) -> list[Problem]:
    return of_kind(diagnostics, "error")


def warnings(diagnostics: Diagnostics) -> list[Problem]:
    return of_kind(diagnostics, "warning")


def names(problem: Problem) -> str:
    return f"{problem.name} {problem.message}"


def part(model: StructureModel, name: str) -> PartDef:
    found = [p for p in model.parts if p.name == name]
    assert len(found) == 1, name
    return found[0]


@pytest.mark.req("REQ-SRD-087")
def test_tc_srd_087_an_unknown_library_member_is_an_error() -> None:
    """TC-SRD-087: a name the stub of the library module does not define is reported.

    Example: `from snakeoil.lib.isq import Nope`; the pilot rejects `ISQ::Nope`.
    """
    # Given an import of Nope, an attribute typed isq.Nope and an alias of isq.Nope
    model, diagnostics, source = read(
        "from snakeoil.lib.isq import Nope\n\n\n"
        "class Axle(Part):\n"
        "    torque: attribute[isq.Nope]\n\n\n"
        "Bad = isq.Nope\n",
        header=HEADER.replace("from snakeoil.lib.isq import TorqueValue\n", ""),
    )

    # When it is read
    # Then three errors name Nope at their lines; no import and no alias are in the model
    found = errors(diagnostics)
    assert [p.line for p in found] == [
        line_of(source, "from snakeoil.lib.isq import Nope"),
        line_of(source, "    torque: attribute[isq.Nope]"),
        line_of(source, "Bad = isq.Nope"),
    ]
    assert all("Nope" in names(p) for p in found)
    assert [i.name for i in model.imports] == ["Integer"]
    assert model.aliases == []


@pytest.mark.req("REQ-SRD-087")
def test_tc_srd_087_known_library_members_are_no_problem() -> None:
    """TC-SRD-087 (counter case): every member of the two stubs is accepted.

    Example: `from snakeoil.lib.scalar_values import Boolean, Real, String` and `isq.TorqueValue`
    as a type give no problem; the imports are TorqueValue, Integer, Boolean, Real, String.
    """
    # Given imports of each member of isq and scalar_values, and isq.TorqueValue as a type
    model, diagnostics, _ = read(
        "from snakeoil.lib.scalar_values import Boolean, Real, String\n\n\n"
        "class Axle(Part):\n"
        "    torque: attribute[isq.TorqueValue]\n"
    )

    # When it is read
    # Then no problem
    assert diagnostics.problems == []
    assert [i.name for i in model.imports] == [
        "TorqueValue",
        "Integer",
        "Boolean",
        "Real",
        "String",
    ]


@pytest.mark.req("REQ-SRD-079")
@pytest.mark.req("REQ-SRD-088")
def test_tc_srd_088_a_taken_comment_or_alias_name_is_an_error() -> None:
    """TC-SRD-088: comments, aliases, definitions and imports share one set of names.

    Example: `Comment1 = comment("a")` twice; `Automobile = comment("a")` after the part.
    """
    # Given five clashes, each after the first holder of the name
    model, diagnostics, source = read(
        "class Automobile(Part): ...\n\n\n"
        'Comment1 = comment("first")\n'
        'Comment1 = comment("second")\n'
        'Automobile = comment("clash with a part")\n'
        "Car = Automobile\n"
        'Car = comment("clash with an alias")\n'
        'Note = comment("a note")\n'
        "Note = Automobile\n"
        "TorqueValue = Automobile\n"
    )

    # When it is read
    # Then one error at each clash, naming the clashing name
    found = errors(diagnostics)
    expected = [
        ("Comment1", last_line_of(source, 'Comment1 = comment("')),
        ("Automobile", line_of(source, 'Automobile = comment("clash with a part")')),
        ("Car", line_of(source, 'Car = comment("clash with an alias")')),
        ("Note", line_of(source, "Note = Automobile")),
        ("TorqueValue", line_of(source, "TorqueValue = Automobile")),
    ]
    assert [p.line for p in found] == [line for _, line in expected]
    for problem, (name, _) in zip(found, expected, strict=True):
        assert name in names(problem)
    # The first holder of each name stays
    assert [c.name for c in model.comments] == ["Comment1", "Note"]
    assert [c.text for c in model.comments] == [["first"], ["a note"]]
    assert [a.name for a in model.aliases] == ["Car"]


@pytest.mark.req("REQ-SRD-077")
def test_tc_srd_089_visibility_on_a_nested_part_or_twice_is_an_error() -> None:
    """TC-SRD-089: `@private` on a nested part class and `@private @public` on one class.

    A nested part class is a part usage, no definition; one class has one visibility.

    Example: `@private` on the nested `Wheel` and `@private @public` on `Both` give two errors,
    one naming `Wheel` and one naming `Both`.
    """
    # Given a nested part class marked private, and a part class marked private and public
    model, diagnostics, source = read(
        "class Car(Part):\n"
        "    @private\n"
        "    class Wheel(Part): ...\n\n\n"
        "@private\n"
        "@public\n"
        "class Both(Part): ...\n"
    )

    # When it is read
    # Then two errors, naming Wheel and Both, at the lines of their marks or classes
    found = errors(diagnostics)
    assert len(found) == 2
    assert "Wheel" in names(found[0])
    assert found[0].line in {
        line_of(source, "    @private\n"),
        line_of(source, "    class Wheel(Part)"),
    }
    assert "Both" in names(found[1])
    assert found[1].line in {
        line_of(source, "\n@private\n") + 1,
        line_of(source, "@public\n"),
        line_of(source, "class Both(Part)"),
    }
    assert part(model, "Both").visibility is None


@pytest.mark.req("REQ-SRD-092")
def test_tc_srd_090_an_alias_is_no_type_name() -> None:
    """TC-SRD-090: an alias used as a base class or a member type is reported with its name.

    Example: `B = A` then `class C(B)`; the message names the alias B.
    """
    # Given aliases of a part, an attribute definition and a library member, used as types
    _, diagnostics, source = read(
        "class A(Part): ...\n\n\n"
        "class M(Attribute): ...\n\n\n"
        "B = A\n"
        "M2 = M\n"
        "T2 = TorqueValue\n\n\n"
        "class C(B): ...\n\n\n"
        "class D(Part):\n"
        "    b: B\n"
        "    m: attribute[M2]\n"
        "    t: attribute[T2]\n"
    )

    # When it is read
    # Then four errors, each naming its alias and saying it is an alias
    found = errors(diagnostics)
    expected = [
        ("B", line_of(source, "class C(B)")),
        ("B", line_of(source, "    b: B")),
        ("M2", line_of(source, "    m: attribute[M2]")),
        ("T2", line_of(source, "    t: attribute[T2]")),
    ]
    assert [p.line for p in found] == [line for _, line in expected]
    for problem, (name, _) in zip(found, expected, strict=True):
        assert name in names(problem)
        assert "alias" in problem.message


@pytest.mark.req("REQ-SRD-091")
def test_tc_srd_091_a_name_used_before_its_definition_is_an_error() -> None:
    """TC-SRD-091: an alias target, `about=` of comment and of doc must be defined above.

    Example: `B = A` before `class A(Part)`; strict mypy rejects the same model.
    """
    # Given an alias, a comment and a doc that each name something defined further down
    model, diagnostics, source = read(
        "B = A\n"
        'comment("early", about=A)\n'
        'doc("early", about=Car)\n\n\n'
        "class A(Part): ...\n\n\n"
        "Car = A\n"
    )

    # When it is read
    # Then three errors naming A, A and Car at the three early lines
    found = errors(diagnostics)
    expected = [
        ("A", line_of(source, "B = A")),
        ("A", line_of(source, 'comment("early", about=A)')),
        ("Car", line_of(source, 'doc("early", about=Car)')),
    ]
    assert [p.line for p in found] == [line for _, line in expected]
    for problem, (name, _) in zip(found, expected, strict=True):
        assert name in names(problem)
    # The message of the doc says that Car is defined later, not that doc needs an alias
    assert "later" in found[2].message
    assert [a.name for a in model.aliases] == ["Car"]
    assert model.comments == []


@pytest.mark.req("REQ-SRD-094")
@pytest.mark.parametrize(
    ("statement", "name"),
    [
        ("import snakeoil.lib.isq\n", "snakeoil.lib.isq"),
        ("import snakeoil.lib as lib\n", "snakeoil.lib"),
        ("from snakeoil.lib import *\n", "*"),
        ("from snakeoil.lib.isq import *\n", "*"),
        ("from snakeoil.lib.isq import TorqueValue as T\n", "TorqueValue"),
    ],
)
def test_tc_srd_092_unsupported_library_import_forms_are_errors(
    statement: str, name: str
) -> None:
    """TC-SRD-092: library imports other than the three forms are reported.

    The forms are `from snakeoil.lib.<module> import <name>`, `from snakeoil.lib import <module>
    [as <alias>]` and `import snakeoil.lib.<module> as <alias>`.

    Example: `import snakeoil.lib.isq` (no alias) is one error naming `snakeoil.lib.isq`, and
    nothing is imported.
    """
    # Given one unsupported import form
    model, diagnostics, source = read(
        statement + "\n\nclass A(Part): ...\n", header=BARE
    )

    # When it is read
    # Then one error at its line naming it; nothing is imported
    (error,) = errors(diagnostics)
    assert error.line == line_of(source, statement)
    assert name in names(error)
    assert model.imports == []


@pytest.mark.req("REQ-SRD-073")
def test_tc_srd_093_module_alias_forms_are_read() -> None:
    """TC-SRD-093: `from snakeoil.lib import isq as q` and a second alias of one module.

    Example: `q.TorqueValue` and `units.TorqueValue` are both `ISQ::TorqueValue`.
    """
    # Given two aliases of the module isq
    model, diagnostics, _ = read(
        "from snakeoil.lib import isq as q\n"
        "import snakeoil.lib.isq as units\n\n\n"
        "class Axle(Part):\n"
        "    a: attribute[q.TorqueValue]\n"
        "    b: attribute[units.TorqueValue]\n",
        header=BARE,
    )

    # When it is read
    # Then both attributes have the qualified library type and there is no problem
    assert diagnostics.problems == []
    members = [m for m in part(model, "Axle").members if isinstance(m, AttributeDef)]
    assert [(m.name, m.type) for m in members] == [
        ("a", "ISQ::TorqueValue"),
        ("b", "ISQ::TorqueValue"),
    ]


@pytest.mark.req("REQ-SRD-078")
def test_tc_srd_094_an_alias_of_an_alias_is_read() -> None:
    """TC-SRD-094: `C = B` where B is an alias gives an alias of the alias.

    Example: `alias C for B;` (accepted by the pilot).
    """
    # Given an alias of a part and an alias of that alias
    model, diagnostics, _ = read("class A(Part): ...\n\n\nB = A\nC = B\n")

    # When it is read
    # Then two aliases with their targets and no problem
    assert diagnostics.problems == []
    assert [(a.name, a.target) for a in model.aliases] == [("B", "A"), ("C", "B")]


@pytest.mark.req("REQ-SRD-089")
def test_tc_srd_095_a_string_that_is_no_docstring_is_a_warning() -> None:
    """TC-SRD-095: a string statement after the first statement of a body is ignored with a warning.

    Example: a "late docstring" after a member of a part.
    """
    # Given a part with a late string, and a second string statement at module level
    model, diagnostics, source = read(
        "class A(Part):\n"
        "    x: attribute[int]\n"
        '    """Late text."""\n\n\n'
        '"""Second module text."""\n',
        header='"""Module doc."""\n' + BARE,
    )

    # When it is read
    # Then two warnings at the two strings, no error; the module keeps its documentation
    assert errors(diagnostics) == []
    assert [p.line for p in warnings(diagnostics)] == [
        line_of(source, '    """Late text."""'),
        line_of(source, '"""Second module text."""'),
    ]
    assert model.doc == ["Module doc."]
    assert part(model, "A").doc == []


@pytest.mark.req("REQ-SRD-090")
def test_tc_srd_096_a_second_doc_of_one_alias_is_a_warning() -> None:
    """TC-SRD-096: a second `doc(..., about=X)` replaces the first and gives a warning.

    Example: `doc("first", about=Car)` and `doc("second", about=Car)` give one warning naming
    `Car`, and the alias has the text `second`.
    """
    # Given two doc statements about the alias Car
    model, diagnostics, source = read(
        "class A(Part): ...\n\n\n"
        "Car = A\n"
        'doc("first", about=Car)\n'
        'doc("second", about=Car)\n'
    )

    # When it is read
    # Then one warning naming Car at the second doc; the alias has the second text
    assert errors(diagnostics) == []
    (warning,) = warnings(diagnostics)
    assert "Car" in names(warning)
    assert warning.line == line_of(source, 'doc("second", about=Car)')
    assert model.aliases[0].doc == ["second"]


@pytest.mark.req("REQ-SRD-093")
def test_tc_srd_097_a_foreign_import_is_a_warning() -> None:
    """TC-SRD-097: imports of other modules are not part of the model; typing is allowed.

    Example: `import os`, `from . import x`; `from typing import Literal` is silent.
    """
    # Given four imports, two of them foreign
    _, diagnostics, source = read(
        "from __future__ import annotations\n"
        "from typing import Literal\n"
        "import os\n"
        "from . import helper\n\n\n"
        "class A(Part): ...\n",
        header=BARE,
    )

    # When it is read
    # Then two warnings, at `import os` naming os and at the relative import
    assert errors(diagnostics) == []
    found = warnings(diagnostics)
    assert [p.line for p in found] == [
        line_of(source, "import os"),
        line_of(source, "from . import helper"),
    ]
    assert "os" in names(found[0])


@pytest.mark.req("REQ-SRD-079")
def test_tc_srd_098_a_dotted_alias_target_is_an_error() -> None:
    """TC-SRD-098: `x = isq.TorqueValue.x` names no definition and no library member.

    Before A-20 it vanished without a message.

    Example: `Bad = isq.TorqueValue.x` is one error naming `Bad`, and the model has no alias.
    """
    # Given an alias whose target has two dots
    model, diagnostics, source = read("Bad = isq.TorqueValue.x\n")

    # When it is read
    # Then one error naming Bad at its line, and no alias
    (error,) = errors(diagnostics)
    assert "Bad" in names(error)
    assert error.line == line_of(source, "Bad = isq.TorqueValue.x")
    assert model.aliases == []
