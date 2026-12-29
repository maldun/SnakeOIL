# SPDX-License-Identifier: MPL-2.0
"""A member declared again: the cases of A-92 that have no scenario of their own."""

from pathlib import Path

import pytest

from snakeoil import model
from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_source
from snakeoil.writer import write_structure
from tests.helpers.connect_models import clean, line_of, only_error, translate

HEADER = (
    "from snakeoil import (\n"
    "    Out, Part, Port, PortDef, assert_constraint, attribute, redefines, subsets,\n"
    ")\n\n\n"
)
NUMBER = "x: attribute[float]"


def part(head: str, *members: str) -> str:
    """One class with its member lines."""
    body = "".join(f"    {member}\n" for member in members or ("pass",))
    return f"class {head}:\n{body}\n\n"


def replaced(source: str, owner: str, name: str = "x") -> list[str]:
    """What the member of that part replaces, as the reader records it."""
    diagnostics = Diagnostics()
    read = read_source(HEADER + source, "m.pyoil", diagnostics)
    assert not [p for p in diagnostics.problems if p.kind == "error"]
    members = next(p for p in read.parts if p.name == owner).members
    found = next(m for m in members if getattr(m, "name", None) == name)
    return list(getattr(found, "replaces", []))


@pytest.mark.req("REQ-SRD-138")
def test_a_member_of_a_class_further_up_names_the_direct_general_type() -> None:
    """The file may not know the class further up, but it names the direct one.

    Example: `x` of `G`, declared again in `L(K)` with `K(G)`: `["K"]`.
    """
    source = part("G(Part)", NUMBER) + part("K(G)") + part("L(K)", NUMBER)
    assert replaced(source, "L") == ["K"]


@pytest.mark.req("REQ-SRD-138")
@pytest.mark.parametrize(
    ("left", "right", "expected"),
    [
        ("pass", "pass", ["K"]),
        (NUMBER, "pass", ["K"]),
        ("pass", NUMBER, ["M"]),
        (NUMBER, NUMBER, ["K", "M"]),
    ],
    ids=["none", "left", "right", "both"],
)
def test_a_diamond_replaces_what_no_other_class_replaced(
    left: str, right: str, expected: list[str]
) -> None:
    """Only classes of which neither derives from the other count as two.

    Example: `L(K, M)` over `G`, where only `M` declares `x` again: `["M"]`.
    """
    # Given a diamond over G, with x declared again on the left, the right, both or none
    source = (
        part("G(Part)", NUMBER)
        + part("K(G)", left)
        + part("M(G)", right)
        + part("L(K, M)", NUMBER)
    )
    # Then L replaces x of every side that declared it, else of K
    assert replaced(source, "L") == expected


@pytest.mark.req("REQ-SRD-138")
def test_a_new_name_replaces_nothing() -> None:
    """Only an inherited name is replaced.

    Example: `y` in `L(G)`, where `G` has only `x`.
    """
    source = part("G(Part)", NUMBER) + part("L(G)", "y: attribute[float]")
    assert replaced(source, "L", "y") == []


@pytest.mark.req("REQ-SRD-138")
def test_a_member_of_a_nested_part_replaces_nothing() -> None:
    """A nested part is written as before (limit of A-92).

    Example: `x` inside `class inner` of `L(G)`.
    """
    # Given a nested part inside L(G) that declares x
    source = part("G(Part)", NUMBER) + part(
        "L(G)", "class inner(Part):", "    x: attribute[float]"
    )

    # When it is read
    diagnostics = Diagnostics()
    read = read_source(HEADER + source, "m.pyoil", diagnostics)

    # Then there is no problem, and the x of the nested part replaces nothing
    assert not diagnostics.problems
    (nested,) = read.parts[1].members
    assert isinstance(nested, model.NestedPart)
    (inner,) = nested.members
    assert isinstance(inner, model.AttributeDef)
    assert inner.replaces == []


@pytest.mark.req("REQ-STR-048")
def test_a_general_class_of_another_file_is_replaced(tmp_path: Path) -> None:
    """The class with the name is two files away; only `K` is imported.

    Example: `attribute :>> x : Real;`.
    """
    # Given G in g.pyoil, K(G) in k.pyoil, and L(K) that imports only K
    header = "from snakeoil import Part, attribute\n\n\n"
    (tmp_path / "g.pyoil").write_text(header + part("G(Part)", NUMBER))
    (tmp_path / "k.pyoil").write_text("from g import G\n\n\n" + part("K(G)"))
    source = "from k import K\nfrom snakeoil import attribute\n\n\n"
    # When L is translated
    result = translate(tmp_path, source + part("L(K)", NUMBER))

    # Then x is written as a redefinition
    assert result.code == 0, result.err
    assert result.text is not None
    assert "        attribute :>> x : Real;" in result.text.splitlines()


@pytest.mark.req("REQ-STR-048")
def test_redefines_of_the_same_name_is_written_once(tmp_path: Path) -> None:
    """`redefines(G.e)` on a member `e` says it already.

    Example: `part e : E redefines e;`, without `:>>`.
    """
    # Given e of G, declared again in L(G) with redefines(G.e)
    source = part("E(Part)") + part("G(Part)", "e: E")

    # When it is translated
    text = clean(
        tmp_path,
        "from snakeoil import Part, redefines\n\n\n"
        + source
        + part("L(G)", "e: E = redefines(G.e)"),
    )
    # Then the redefinition is written once, without :>>
    assert "        part e : E redefines e;" in text.splitlines()


@pytest.mark.req("REQ-STR-049")
def test_redefines_of_one_of_two_general_types_replaces_both(tmp_path: Path) -> None:
    """The mark names one class, but the member stands for both.

    Example: `part :>> A::e, B::e : E;` for `e: E = redefines(A.e)` in `L(A, B)`.
    """
    # Given e in A and in B, and L(A, B) with redefines(A.e)
    # When it is translated
    text = clean(
        tmp_path,
        "from snakeoil import Part, redefines\n\n\n"
        + part("E(Part)")
        + part("A(Part)", "e: E")
        + part("B(Part)", "e: E")
        + part("L(A, B)", "e: E = redefines(A.e)"),
    )
    # Then e replaces both
    assert "        part :>> A::e, B::e : E;" in text.splitlines()


@pytest.mark.req("REQ-STR-048")
def test_a_mark_with_another_name_stays_beside_the_replacement(tmp_path: Path) -> None:
    """The member replaces its own name and subsets another one.

    Example: `part :>> e : E subsets f;`.
    """
    source = part("E(Part)") + part("G(Part)", "e: E")
    # Given e of G declared again in L(G), marked subsets("f")
    # When it is translated
    text = clean(
        tmp_path,
        "from snakeoil import Part, subsets\n\n\n"
        + source
        + part("L(G)", "f: E", 'e: E = subsets("f")'),
    )
    # Then e redefines its own name and subsets f
    assert "        part :>> e : E subsets f;" in text.splitlines()


@pytest.mark.req("REQ-SWR-072")
def test_the_writer_writes_every_kind_and_quotes_the_names() -> None:
    """Ports declared in place too, and names SysML cannot hold unquoted.

    Example: `attribute :>> 'in' : Real;`, `port :>> p : L_p_Port;`.
    """
    # Given an attribute, a port and a port declared in place that replace members of A and part
    members: list[model.Member] = [
        model.AttributeDef("in", "float", None, 3, replaces=["A"]),
        model.PortDecl("p", "out", "float", 4, replaces=["A"]),
        model.SignaturePort("s", [("v", "float")], None, 5, replaces=["A", "part"]),
    ]
    part_def = model.PartDef("L", 2, members, general_types=["A", "part"])
    # When the part is written
    text = write_structure(model.StructureModel("m", [], [part_def]), Diagnostics())
    lines = text.splitlines()

    # Then every kind is written :>>, and the names that need it are quoted
    assert "        attribute :>> 'in' : Real;" in lines
    assert "        port :>> p : L_p_Port;" in lines
    assert "        port :>> A::s, 'part'::s : L_s_Port;" in lines


@pytest.mark.req("REQ-SWR-066", "REQ-SWR-072")
def test_a_member_named_like_a_replaced_type_is_reported(tmp_path: Path) -> None:
    """In `:>> A::x, B::x` the name `A` would mean the member `A`.

    Example: `L(A, B)` with `x` and a member `A: attribute[float]`.
    """
    # Given L(A, B) declares x again and has a member named A
    source = (
        "from snakeoil import Part, attribute\n\n\n"
        + part("A(Part)", NUMBER)
        + part("B(Part)", NUMBER)
        + part("L(A, B)", NUMBER, "A: attribute[float]")
    )
    # When it is translated / Then the only error is at the member A and says it hides A
    message = only_error(tmp_path, source, line_of(source, "A: attribute[float]"))
    assert "hides 'A'" in message
