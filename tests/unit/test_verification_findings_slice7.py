"""Regression checks for the findings F-1 to F-3 of the slice 7 verification.

Written before the fixes. F-1: `attribute[P]` with a part class P; F-2: a usage named like
its type; F-3: a multiplicity bound beyond the integer range of the pilot.
"""

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import AttributeDef, PartDef, PartUsage, StructureModel
from snakeoil.reader import read_source
from snakeoil.writer import write_structure

HEADER = (
    "from typing import Literal\n\n"
    "from snakeoil import Attribute, Many, Part, abstract, attribute\n\n\n"
)


def read(body: str) -> tuple[StructureModel, list[Problem], str]:
    source = HEADER + body
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyoil", diagnostics)
    return model, [p for p in diagnostics.problems if p.kind == "error"], source


def line_of(source: str, snippet: str) -> int:
    assert source.count(snippet) == 1, snippet
    return source[: source.index(snippet)].count("\n") + 1


@pytest.mark.req("REQ-SRD-060")
@pytest.mark.parametrize(
    "body",
    [
        "class B(Part): ...\n\n\nclass A(Part):\n    x: attribute[B]\n",
        "class B(Part): ...\n\n\nclass L(Attribute):\n    x: attribute[B]\n",
    ],
    ids=["in a part", "in an attribute definition"],
)
def test_f1_attribute_of_a_part_class_is_an_error(body: str) -> None:
    """F-1: `attribute[B]` with B a part class is refused, with the member name and line.

    Example: `x: attribute[B]`; the pilot says an attribute must be typed by attribute definitions.
    """
    # Given a member annotated attribute[B] with B a part class
    # When it is read
    _, errors, source = read(body)

    # Then one error names the member and the type at the line
    (problem,) = errors
    assert "x" in problem.message and "B" in problem.message
    assert problem.line == line_of(source, "    x: attribute[B]")


@pytest.mark.req("REQ-SWR-036")
@pytest.mark.parametrize("name", ["engine", "Engine"])
def test_f2_a_usage_named_like_its_type_is_an_error(name: str) -> None:
    """F-2: a part usage whose SysML name equals the name of its type is an error.

    Example: `part engine : engine;` (class `engine`), which the pilot rejects.
    """
    # Given a part usage named like its part type
    model = StructureModel(
        "m",
        parts=[
            PartDef(name, 1),
            PartDef("Car", 3, [PartUsage(name, name, 4)]),
        ],
    )

    # When it is written
    diagnostics = Diagnostics()
    write_structure(model, diagnostics)

    # Then one error names the usage at its line
    (problem,) = [p for p in diagnostics.problems if p.kind == "error"]
    assert problem.line == 4 and name in problem.message


@pytest.mark.req("REQ-SWR-036")
def test_f2_an_attribute_named_like_its_attribute_definition_is_an_error() -> None:
    """F-2: the same for an attribute usage typed by an attribute definition.

    Example: `attribute status : status;` for `class status(Attribute)`.
    """
    # Given a model whose attribute is named like its attribute definition
    from snakeoil.model import AttributeType

    model = StructureModel(
        "m",
        parts=[PartDef("Car", 3, [AttributeDef("status", "status", None, 4)])],
        attribute_types=[AttributeType("status", 1)],
    )

    # When it is written
    diagnostics = Diagnostics()
    write_structure(model, diagnostics)

    # Then one error names the attribute at its line
    (problem,) = [p for p in diagnostics.problems if p.kind == "error"]
    assert problem.line == 4


@pytest.mark.req("REQ-SRD-066")
@pytest.mark.parametrize("bound", ["99999999999999999999", "2147483648"])
def test_f3_a_bound_beyond_the_integer_range_is_an_error(bound: str) -> None:
    """F-3: a bound above 2147483647 is an error naming the member (the pilot overflows).

    Example: `Many[B, Literal[99999999999999999999]]`.
    """
    # Given a member with a huge bound
    # When it is read
    _, errors, source = read(
        f"class B(Part): ...\n\n\nclass A(Part):\n    m: Many[B, Literal[{bound}]]\n"
    )

    # Then one error names the member at its line
    (problem,) = errors
    assert "m" in problem.message
    assert problem.line == line_of(source, "    m: Many")


@pytest.mark.req("REQ-SRD-066")
def test_f3_the_largest_bound_is_still_accepted() -> None:
    """F-3: 2147483647 is accepted.

    Example: `Many[B, Literal[2147483647]]`.
    """
    # Given a member with the largest bound
    # When it is read
    model, errors, _ = read(
        "class B(Part): ...\n\n\nclass A(Part):\n    m: Many[B, Literal[2147483647]]\n"
    )

    # Then there is no problem and the bound is read
    assert errors == []
    usage = next(m for p in model.parts for m in p.members if isinstance(m, PartUsage))
    assert (usage.lower, usage.upper) == (2147483647, 2147483647)


@pytest.mark.req("REQ-SRD-061")
@pytest.mark.parametrize(
    ("body", "snippet"),
    [
        ("@abstract()\nclass A(Part): ...\n", "@abstract()"),
        ("@abstract\nclass L(Attribute): ...\n", "@abstract\n"),
        ("@abstract\nclass Plain: ...\n", "@abstract\n"),
    ],
    ids=["with arguments", "on an attribute definition", "on a plain class"],
)
def test_f5_abstract_misuse_is_an_error(body: str, snippet: str) -> None:
    """F-5 (B5): `@abstract(...)` and `@abstract` on a non-part class are reported, not ignored.

    Example: `@abstract\nclass L(Attribute)` is an error naming the class.
    """
    # Given a misused @abstract
    # When it is read
    _, errors, source = read(body)

    # Then one error about @abstract names the class at the decorator line
    # (a class without a base has its own error as well, REQ-SRD-108)
    (problem,) = [e for e in errors if "abstract" in e.message]
    assert problem.line == line_of(source, snippet)
    assert [
        e for e in errors if e is not problem and "base class" not in e.message
    ] == []


@pytest.mark.req("REQ-SRD-059")
def test_f6_default_in_attribute_member_is_kept() -> None:
    """F-6 (B6): a default of an attribute definition member is read and written.

    Example: `x: attribute[int] = 3` is `attribute x : Integer default = 3;`.
    """
    # Given an attribute definition member with a default
    model, errors, _ = read("class L(Attribute):\n    x: attribute[int] = 3\n")

    # Then it is read with the default and written with it
    assert errors == []
    assert model.attribute_types[0].members[0].default == 3
    assert "attribute x : Integer default = 3;" in write_structure(model, Diagnostics())


def written(body: str) -> tuple[str, list[Problem]]:
    model, errors, _ = read(body)
    assert errors == []
    diagnostics = Diagnostics()
    text = write_structure(model, diagnostics)
    return text, [p for p in diagnostics.problems if p.kind == "error"]


PART_B = "class B(Part): ...\n\n\n"


@pytest.mark.req("REQ-SRD-066")
@pytest.mark.parametrize(
    "bound",
    [
        "Many[B, Literal[4], Literal[6], Literal[8]]",
        "Many[B, Literal[True]]",
        "Many[B, Lit[4]]",
        "Many[B, Literal[-1]]",
    ],
    ids=["three bounds", "bool", "other subscript name", "negative"],
)
def test_f4_bad_bounds_are_errors(bound: str) -> None:
    """F-4 (a, c): more than two bounds, `Literal[True]` and a foreign subscript are errors.

    Example: `Many[B, Literal[4], Literal[6], Literal[8]]` is no `[4..8]`.
    """
    # Given a part usage with a bad bound
    # When it is read
    _, errors, source = read(PART_B + f"class A(Part):\n    x: {bound}\n")

    # Then one error names the member and the bounds at its line
    assert len(errors) == 1
    assert "bounds of Many for 'x'" in errors[0].message
    assert errors[0].line == line_of(source, "    x: ")


@pytest.mark.req("REQ-SRD-061")
@pytest.mark.parametrize("form", ["Ref", "Many"])
def test_f4_part_form_of_a_non_part_is_an_error(form: str) -> None:
    """F-4 (b): `Ref[X]` / `Many[X]` with X no part class is an error with the member name.

    Example: `x: Many[Zed]`.
    """
    # Given a member of a type that is no part class
    # When it is read
    _, errors, source = read(f"class A(Part):\n    x: {form}[Zed]\n")

    # Then the error says so at the line
    assert len(errors) == 1
    assert errors[0].message == f"{form} needs a part class of the model for 'x'"
    assert errors[0].line == line_of(source, "    x: ")


@pytest.mark.req("REQ-SRD-064")
def test_f4_mixed_base_message() -> None:
    """F-4 (h): a part class with a base that is no part class names the class.

    Example: `class A(B, int): ...` with `B` a part class gives the one error
    "unsupported: 'A' has a base that is no part class".
    """
    # Given class A(B, int) with B a part class
    # When it is read
    _, errors, source = read(PART_B + "class A(B, int): ...\n")

    # Then the message is the one of the requirement
    assert [e.message for e in errors] == [
        "unsupported: 'A' has a base that is no part class"
    ]
    assert errors[0].line == line_of(source, "class A(B, int)")


@pytest.mark.req("REQ-SWR-042")
def test_f4_targets_are_written_in_lower_camel_case() -> None:
    """F-4 (d): the names after `subsets` and `redefines` are camel-cased like member names.

    Example: `subsets("my_parts")` is `subsets myParts`.
    """
    # Given a subsetting and a redefinition by snake-case names
    text, errors = written(
        "class B(Part):\n    my_eng: Many[B]\n\n\n"
        "class A(B):\n"
        "    my_eng: Many[B, Literal[2]] = redefines(B.my_eng)\n"
        "    other: Many[B] = subsets('my_eng')\n"
    )

    # Then the written targets are lower camel case
    assert errors == []
    assert "part my_eng : B[2] redefines my_eng;" in text
    assert "part other : B[*] subsets my_eng;" in text


@pytest.mark.req("REQ-SRD-059")
def test_f4_attribute_member_collision_is_an_error() -> None:
    """F-4 (e): `my_x` and `myX` in an attribute definition both become `myX`: an error.

    Example: an attribute definition with `my_x` and `myX` gives one error whose message
    says "both become 'my_x'" (A-57: one name twice).
    """
    # Given two members with the same lower camel case name
    _, errors = written(
        "class L(Attribute):\n    my_x: attribute[int]\n    my_x: attribute[int]\n"
    )

    # Then the writer reports it
    assert len(errors) == 1
    assert "both become 'my_x'" in errors[0].message


@pytest.mark.req("REQ-SWR-041")
def test_f4_upper_bound_zero_is_written() -> None:
    """F-4 (f): `Many[B, Literal[0]]` is `[0]`, not the default.

    Example: `x: Many[B, Literal[0]]` is written `part x : B[0];`.
    """
    # Given the bound 0
    text, errors = written(PART_B + "class A(Part):\n    x: Many[B, Literal[0]]\n")

    # Then it is written
    assert errors == []
    assert "part x : B[0];" in text
