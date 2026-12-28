# SPDX-License-Identifier: MPL-2.0
"""A name declared again below a class that renamed it, and two lines to one name (A-96).

The cases that have no scenario of their own: what the reader records (F-1, F-2).
"""

from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import Member
from snakeoil.reader import read_source
from snakeoil.support.inheritance import Hierarchy
from tests.helpers.connect_models import clean, line_of, only_error

HEADER = "from snakeoil import Conjugate, Out, Part, Port, PortDef, attribute, redefines\n\n\n"
NUMBER = "x: attribute[float]"
ENGINES = "class E(Part): ...\n\n\nclass F(E): ...\n\n\n"


def part(head: str, *members: str) -> str:
    """One class with its member lines."""
    body = "".join(f"    {member}\n" for member in members or ("pass",))
    return f"class {head}:\n{body}\n\n"


def read(source: str) -> dict[str, list[Member]]:
    """The members of each class of the source, by the name of the class."""
    diagnostics = Diagnostics()
    found = read_source(HEADER + source, "m.pyoil", diagnostics)
    assert not [p for p in diagnostics.problems if p.kind == "error"]
    return {p.name: p.members for p in found.parts}


def member(parts: dict[str, list[Member]], owner: str, name: str) -> Member:
    """The member of that name of that class."""
    return next(m for m in parts[owner] if getattr(m, "name", None) == name)


def replaced(parts: dict[str, list[Member]], owner: str, name: str) -> list[str]:
    """What the member replaces, as the reader records it."""
    return list(getattr(member(parts, owner, name), "replaces", []))


def mark(parts: dict[str, list[Member]], owner: str, name: str) -> str | None:
    """The member that a part member redefines, as the reader records it."""
    return getattr(member(parts, owner, name), "redefines", None)


RENAMED = ENGINES + part("G(Part)", "e: E") + part("L(G)", "h: F = redefines(G.e)")


@pytest.mark.req("REQ-SRD-138")
def test_a_class_that_renamed_the_member_is_replaced_by_the_one_that_declares_it() -> (
    None
):
    """`L` hands down no `e`, so the member of `N` replaces the one of `G`.

    Example: `h: F = redefines(G.e)` in `L(G)`, then `e: F` in `N(L)`: `["G"]`.
    """
    # Given N(L), where L redefines e of G under the name h
    parts = read(RENAMED + part("N(L)", "e: F"))

    # When the reader has noted what the member replaces
    found = replaced(parts, "N", "e")

    # Then it is the class that declares the member, not the direct general type
    assert found == ["G"]


@pytest.mark.req("REQ-SRD-138")
def test_a_class_between_that_still_hands_down_the_name_is_named() -> None:
    """Only a rename in between changes the answer; other classes do not.

    Example: `K(L)` below the renaming `L`, then `e: F` in `N(K)`: `["G"]`.
    """
    # Given N(K), K(L) and L redefines e of G under the name h
    source = RENAMED + part("K(L)") + part("N(K)", "e: F")

    # When the reader has noted what the member replaces
    found = replaced(read(source), "N", "e")

    # Then it is still the class that declares the member
    assert found == ["G"]


@pytest.mark.req("REQ-SRD-138")
def test_another_general_type_that_declares_the_name_is_named_as_well() -> None:
    """A second general type that declares `e` itself is replaced too.

    Example: `N(L, B)` with `e` in `B`, and `L` renaming `e` of `G`: `["B", "G"]`.
    """
    # Given N(L, B), where B declares e and L renamed e of G
    source = RENAMED + part("B(Part)", "e: E") + part("N(L, B)", "e: F")

    # When the reader has noted what the member replaces
    found = replaced(read(source), "N", "e")

    # Then both declarations are replaced, each by the class that hands it down
    assert found == ["G", "B"]


@pytest.mark.req("REQ-SRD-138")
def test_a_member_of_a_class_that_is_no_general_type_names_that_class() -> None:
    """`redefines(L.e)` where `L` hands down no `e` names `G` (REQ-SWR-043).

    Example: `y: F = redefines(L.e)` in `N(L)`: the mark is `G::e`.
    """
    # Given a member y of N(L) that is marked with redefines(L.e)
    parts = read(RENAMED + part("N(L)", "y: F = redefines(L.e)"))

    # When the reader has checked the mark
    found = mark(parts, "N", "y")

    # Then the mark names the class that declares e
    assert found == "G::e"


@pytest.mark.req("REQ-SRD-138")
def test_a_mark_that_the_general_type_hands_down_stays_as_written() -> None:
    """A class that still hands down `e` needs no other name.

    Example: `y: F = redefines(G.e)` in `N(G)`: the mark is `e`.
    """
    # Given a member y of N(G) that is marked with redefines(G.e)
    parts = read(
        ENGINES + part("G(Part)", "e: E") + part("N(G)", "y: F = redefines(G.e)")
    )

    # When the reader has checked the mark
    found = mark(parts, "N", "y")

    # Then the mark is the name as written
    assert found == "e"


@pytest.mark.req("REQ-SRD-138")
def test_two_lines_to_one_declaration_are_both_replaced() -> None:
    """F-2: `M` leads to `A` and `B`, `N` to `A`; both are replaced.

    Example: `L(M, N)` with `M(B, A)` and `N(A)`: `["M", "N"]`.
    """
    # Given L(M, N), M(B, A), N(A), where A and B declare x
    source = (
        part("A(Part)", NUMBER)
        + part("B(Part)", NUMBER)
        + part("M(B, A)", "y: attribute[float]")
        + part("N(A)")
        + part("L(M, N)", NUMBER)
    )

    # When the reader has noted what the member replaces
    found = replaced(read(source), "L", "x")

    # Then each direct general type that leads to a declaration is named
    assert found == ["M", "N"]


@pytest.mark.req("REQ-SRD-138")
def test_two_lines_to_the_same_declaration_are_one() -> None:
    """A diamond is one declaration, so one name.

    Example: `L(K, M)` over `G`, `x` only in `G`: `["K"]`.
    """
    # Given L(K, M) with K(G) and M(G), where only G declares x
    source = (
        part("G(Part)", NUMBER) + part("K(G)") + part("M(G)") + part("L(K, M)", NUMBER)
    )

    # When the reader has noted what the member replaces
    found = replaced(read(source), "L", "x")

    # Then one name is enough
    assert found == ["K"]


@pytest.mark.req("REQ-SRD-138")
def test_two_general_types_that_both_renamed_the_member_are_both_replaced() -> None:
    """F-8, A-96 table row 4: `L(K1, K2)`, both renamed `e`; the declaring classes.

    Example: `K1(A)` and `K2(B)` redefine `e` as `h`: `L` replaces `["A", "B"]`.
    """
    # Given L(K1, K2) with K1(A) and K2(B) that redefine the member e under the name h
    source = (
        ENGINES
        + part("A(Part)", "e: E")
        + part("B(Part)", "e: E")
        + part("K1(A)", "h: F = redefines(A.e)")
        + part("K2(B)", "h: F = redefines(B.e)")
        + part("L(K1, K2)", "e: F")
    )

    # When the reader has noted what the member replaces
    found = replaced(read(source), "L", "e")

    # Then each class that declares the member is named
    assert found == ["A", "B"]


@pytest.mark.req("REQ-SRD-138")
def test_a_declaration_that_another_general_type_hands_down_is_named_once() -> None:
    """F-8, the diamond: `B(A)` still hands down `e`, so `K` adds no second name.

    Example: `L(K, B)` with `K(A)` renaming `e`: `["B"]`, written `:>> e`.
    """
    # Given L(K, B) with K(A) that renamed e, and B(A) that did not
    source = (
        ENGINES
        + part("A(Part)", "e: E")
        + part("K(A)", "h: F = redefines(A.e)")
        + part("B(A)")
        + part("L(K, B)", "e: F")
    )

    # When the reader has noted what the member replaces
    found = replaced(read(source), "L", "e")

    # Then only the general type that hands the name down is named
    assert found == ["B"]


@pytest.mark.req("REQ-SWR-043")
def test_a_mark_on_the_old_name_below_the_renaming_class_says_it_once(
    tmp_path: Path,
) -> None:
    """F-8: `e: F = redefines(L.e)` below `L` is `part :>> G::e : F;`, no `redefines`.

    Example: `N(L)` with `e: F = redefines(L.e)`, `L` having renamed `e` of `G`.
    """
    # Given N(L) with a member e that is marked with redefines(L.e)
    source = HEADER + RENAMED + part("N(L)", "e: F = redefines(L.e)")

    # When it is translated
    lines = clean(tmp_path, source).splitlines()

    # Then the name says what the mark says
    assert "        part :>> G::e : F;" in lines, lines


@pytest.mark.req("REQ-SWR-043")
def test_a_mark_above_the_renaming_class_is_written_with_the_class() -> None:
    """A-97: the question is asked at the part that holds the mark.

    Example: `y: F = redefines(Car.engine)` in `X(Sport)`, `Sport` renamed `engine`.
    """
    # Given X(Sport), where Sport renamed the member engine of Car, and a mark on Car
    source = (
        ENGINES
        + part("Car(Part)", "engine: E")
        + part("Sport(Car)", "v8: F = redefines(Car.engine)")
        + part("X(Sport)", "y: F = redefines(Car.engine)")
    )

    # When the reader has checked the marks
    parts = read(source)

    # Then X names the class that declares the member; Sport keeps the plain name
    assert mark(parts, "X", "y") == "Car::engine"
    assert mark(parts, "Sport", "v8") == "engine"


TRUCK = part("Truck(Part)", "engine: attribute[float]")
CAR = ENGINES + part("Car(Part)", "engine: E")
SPORT = CAR + part("Sport(Car)", "v8: F = redefines(Car.engine)")


@pytest.mark.req("REQ-SWR-043")
@pytest.mark.parametrize("generals", ["Sport, Truck", "Truck, Sport"])
def test_a_mark_whose_plain_name_is_that_of_an_unrelated_class_names_the_class(
    generals: str,
) -> None:
    """A-98, F-10: `Truck` has an `engine` of its own, so the plain name is not the mark's.

    Example: `y: F = redefines(Sport.engine)` in `X(Sport, Truck)`: `Car::engine`.
    """
    # Given X(Sport, Truck), where Sport renamed the engine of Car and Truck has its own
    source = SPORT + TRUCK + part(f"X({generals})", "y: F = redefines(Sport.engine)")

    # When the reader has checked the mark
    found = mark(read(source), "X", "y")

    # Then the plain name would reach the member of Truck, so the class is written
    assert found == "Car::engine"


@pytest.mark.req("REQ-SWR-043")
def test_a_mark_on_a_class_with_an_unrelated_class_beside_it_names_the_class() -> None:
    """A-98, F-10: no renaming at all, `engine` of `Truck` is found before that of `Car`.

    Example: `y: F = redefines(Car.engine)` in `X(Truck, Car)`: `Car::engine`.
    """
    # Given X(Truck, Car) with an engine in both
    source = CAR + TRUCK + part("X(Truck, Car)", "y: F = redefines(Car.engine)")

    # When the reader has checked the mark
    found = mark(read(source), "X", "y")

    # Then the plain name would be that of Truck, so the class is written
    assert found == "Car::engine"


@pytest.mark.req("REQ-SWR-043")
def test_a_mark_stays_plain_if_another_general_type_still_hands_the_name_down() -> None:
    """F-11 (`any` became `all`): `Van(Car)` hands `engine` down, `Sport` does not.

    Example: `y: F = redefines(Car.engine)` in `X(Sport, Van)`: `engine`.
    """
    # Given X(Sport, Van) where Sport renamed the engine of Car and Van(Car) did not
    source = (
        SPORT + part("Van(Car)") + part("X(Sport, Van)", "y: F = redefines(Car.engine)")
    )

    # When the reader has checked the mark
    found = mark(read(source), "X", "y")

    # Then the name reaches X from the class of the mark, and is written as it is
    assert found == "engine"


@pytest.mark.req("REQ-SWR-043")
def test_a_mark_stays_plain_if_a_class_below_the_declaring_one_declares_the_name_again() -> (
    None
):
    """A-98: a declaration below the class of the mark is still that member.

    Example: `N(Car)` declares `engine` again, `y: F = redefines(Car.engine)` in `X(N)`: `engine`.
    """
    # Given X(N) with N(Car) that declares engine again
    source = (
        CAR + part("N(Car)", "engine: F") + part("X(N)", "y: F = redefines(Car.engine)")
    )

    # When the reader has checked the mark
    found = mark(read(source), "X", "y")

    # Then the name that reaches X replaces that of Car, and is written as it is
    assert found == "engine"


@pytest.mark.req("REQ-SWR-043")
def test_the_class_of_a_mark_is_found_from_the_class_it_names_not_from_the_part() -> (
    None
):
    """F-11: `L(K1, K2)`, both renamed `e`, and `redefines(K2.e)`: the one of `B`.

    Example: `m: F = redefines(K2.e)` in `L(K1, K2)`: `B::e`, not `A::e`.
    """
    # Given L(K1, K2) with K1(A) and K2(B) that renamed e, and a mark on K2.e
    source = (
        ENGINES
        + part("A(Part)", "e: E")
        + part("B(Part)", "e: E")
        + part("K1(A)", "h: F = redefines(A.e)")
        + part("K2(B)", "h: F = redefines(B.e)")
        + part("L(K1, K2)", "m: F = redefines(K2.e)")
    )

    # When the reader has checked the mark
    found = mark(read(source), "L", "m")

    # Then the class that K2 got the member from is written
    assert found == "B::e"


@pytest.mark.req("REQ-SWR-043")
def test_a_mark_without_the_part_that_holds_it_asks_the_class_it_names() -> None:
    """F-11: with no part, `mark_target` asks the class of the mark (A-96).

    Example: `mark_target(L, "e")` with `L` having renamed `e` of `G`: `G::e`.
    """
    # Given the classes G and L, where L redefines e of G under the name h
    parts = {
        p.name: p for p in read_source(HEADER + RENAMED, "m.pyoil", Diagnostics()).parts
    }
    hierarchy = Hierarchy(parts, {}, {})

    # When the mark is asked without the part that holds it
    plain, written = (
        hierarchy.mark_target(parts["G"], "e"),
        hierarchy.mark_target(parts["L"], "e"),
    )

    # Then a class that declares the name gives it as it is, one that renamed it the class
    assert (plain, written) == ("e", "G::e")


# F-5 of the first Verify of G-REDEFINE: behaviour that no test pinned down

PORTS = (
    "class P(PortDef):\n    signal: Port[Out, float]\n\n\n"
    "class m(Part):\n    p: P\n\n\n"
)


@pytest.mark.req("REQ-DGN-052")
def test_a_bound_value_may_replace_a_plain_one(tmp_path: Path) -> None:
    """A value that is bound to a member is no plain value; the type stays the same.

    Example: `v: attribute[float] = e.n` in `L(G)` over `v: attribute[float] = 1.0`.
    """
    # Given G with a plain value and L(G) with a bound one
    source = (
        "from snakeoil import Part, attribute\n\n\n"
        + part("E(Part)", "n: attribute[float]")
        + part("G(Part)", "v: attribute[float] = 1.0")
        + part("L(G)", "e: E = E()", "v: attribute[float] = e.n")
    )

    # When it is translated
    text = clean(tmp_path, source)

    # Then the member replaces the inherited one and keeps the bound value
    assert "        attribute :>> v : Real = e.n;" in text.splitlines()


@pytest.mark.req("REQ-DGN-052")
def test_an_interface_is_named_by_its_kind_in_the_message(tmp_path: Path) -> None:
    """The message names an interface as one, not as another kind of member.

    Example: `c = connect(m.p, n.q)` in `L(G)` over an attribute `c` in `G`.
    """
    # Given G with an attribute c and L(G) with an interface c
    header = "from snakeoil import Conjugate, Out, Part, Port, PortDef, attribute, connect\n\n\n"
    nested = "class m(Part):\n        p: P", "class n(Part):\n        q: Conjugate[P]"
    source = (
        header
        + PORTS.split("class m")[0]
        + part("G(Part)", "c: attribute[float]")
        + part("L(G)", *nested, "c = connect(m.p, n.q)")
    )

    # When it is translated
    message = only_error(tmp_path, source, line_of(source, "c = connect"))

    # Then the new kind is named
    assert "as an interface" in message


@pytest.mark.req("REQ-DGN-052")
def test_the_type_of_a_member_with_two_replaced_types_may_not_be_hidden(
    tmp_path: Path,
) -> None:
    """`:>> A::e, B::e : F` would find a member `F` of the class, not the type.

    Example: `e: F` and `F: attribute[float]` in `L(A, B)`.
    """
    # Given L(A, B) that declares e again and has a member named like its type
    source = (
        HEADER
        + ENGINES
        + part("A(Part)", "e: E")
        + part("B(Part)", "e: E")
        + part("L(A, B)", "e: F", "F: attribute[float]")
    )

    # When it is translated
    message = only_error(tmp_path, source, line_of(source, "F: attribute"))

    # Then the member is refused for hiding the type used inside the class
    assert "hides 'F', which is used inside it" in message
