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
    model = read_source(source, "m.pyio", diagnostics)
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

    # Then one error names the class at the decorator line
    assert len(errors) == 1
    assert "abstract" in errors[0].message
    assert errors[0].line == line_of(source, snippet)


@pytest.mark.req("REQ-SRD-059")
def test_f6_default_in_attribute_member_is_kept() -> None:
    """F-6 (B6): a default of an attribute definition member is read and written.

    Example: `x: attribute[int] = 3` is `attribute x : Integer = 3;`.
    """
    # Given an attribute definition member with a default
    model, errors, _ = read("class L(Attribute):\n    x: attribute[int] = 3\n")

    # Then it is read with the default and written with it
    assert errors == []
    assert model.attribute_types[0].members[0].default == 3
    assert "attribute x : Integer = 3;" in write_structure(model, Diagnostics())
