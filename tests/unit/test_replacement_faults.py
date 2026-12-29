# SPDX-License-Identifier: MPL-2.0
"""What cannot replace an inherited member: the cases of A-92 without a scenario."""

from pathlib import Path

import pytest

from tests.helpers.connect_models import (
    clean,
    line_of,
    only_error,
    problems,
    translate,
)

HEADER = (
    "from snakeoil import (\n"
    "    Conjugate, Expression, In, Many, Out, Part, Port, PortDef, Ref,\n"
    "    assert_constraint, attribute, connect, port, redefines,\n"
    ")\n\n\n"
)
TYPES = (
    "class P(PortDef):\n    signal: Port[Out, float]\n\n\n"
    "class Engine(Part): ...\n\n\n"
    "class V8(Engine): ...\n\n\n"
    "class Banana(Part): ...\n\n\n"
    "class Speed(float):\n    pass\n\n\n"
)
RELATION = "same = assert_constraint(lambda g: g.x > 0.0)"
NUMBER = "x: attribute[float]"


def part(head: str, *members: str) -> str:
    """One class with its member lines."""
    body = "".join(f"    {member}\n" for member in members or ("pass",))
    return f"class {head}:\n{body}\n\n"


def pair(general: str, special: str) -> str:
    """`G` with one member and `L(G)` with another."""
    return HEADER + TYPES + part("G(Part)", general) + part("L(G)", special)


@pytest.mark.req("REQ-DGN-052")
@pytest.mark.parametrize(
    ("general", "special", "old", "new"),
    [
        ("x: P", "x: attribute[float]", "a port", "an attribute"),
        ("x: Engine", "x: attribute[float]", "a part", "an attribute"),
        ("x: attribute[float]", "x: Engine", "an attribute", "a part"),
        ("x: attribute[float]", "x: Port[In, float]", "an attribute", "a port"),
        (
            "x: attribute[float]",
            "x = assert_constraint(lambda g: g.y > 0.0)\n    y: attribute[float]",
            "an attribute",
            "a relation",
        ),
        (
            "y: attribute[float]\n    x = assert_constraint(lambda g: g.y > 0.0)",
            "x: attribute[int]",
            "a relation",
            "an attribute",
        ),
        ("x: P", "class x(Part):\n        pass", "a port", "a part"),
    ],
)
def test_every_other_kind_is_an_error(
    tmp_path: Path, general: str, special: str, old: str, new: str
) -> None:
    """The message says both kinds.

    Example: `x: P` in `G`, `x: attribute[float]` in `L(G)`.
    """
    # Given x of G declared again in L(G) as a member of another kind
    source = pair(general, special)
    first = special.splitlines()[0]
    line = source[: source.rindex(f"    {first}\n")].count("\n") + 1
    # When it is translated / Then the only error, at that line, names both kinds
    message = only_error(tmp_path, source, line)
    assert old in message
    assert new in message


@pytest.mark.req("REQ-DGN-052")
def test_the_nearest_general_class_is_named(tmp_path: Path) -> None:
    """`K` replaced the member of `G`, so `K` is what `L` meets.

    Example: `x: P` in `L(K)`, with `x` in `K(G)` and in `G`.
    """
    # Given x in G, a value again in K(G), and a port in L(K)
    source = (
        HEADER
        + TYPES
        + part("G(Part)", NUMBER)
        + part("K(G)", "x: attribute[int]")
        + part("L(K)", "x: P")
    )

    # When it is translated / Then the error names K, which L meets first, and not G
    message = only_error(tmp_path, source, line_of(source, "    x: P\n"))
    assert "'K'" in message
    assert "'G'" not in message


@pytest.mark.req("REQ-DGN-052", "REQ-DGN-053")
@pytest.mark.parametrize("order", ["A, B", "B, A"])
def test_the_member_fits_every_general_class(tmp_path: Path, order: str) -> None:
    """Of two unrelated classes the one that does not fit is named, once.

    Example: `x` a value in `A` and a part in `B`, a value in `L(A, B)`.
    """
    # Given x a value in A, a part in B, and a value in L over both, in either order
    source = (
        HEADER
        + TYPES
        + part("A(Part)", NUMBER)
        + part("B(Part)", "x: Engine")
        + part(f"L({order})", "x: attribute[int]")
    )

    # When it is translated / Then the error names B, the class it does not fit
    message = only_error(tmp_path, source, line_of(source, "x: attribute[int]"))
    assert "'B'" in message


@pytest.mark.req("REQ-DGN-053")
@pytest.mark.parametrize(
    ("general", "special"),
    [
        ("x: attribute[float]", "x: attribute[Speed]"),
        ("x: Engine", "x: Ref[V8]"),
        ("x: Many[Engine]", "x: Many[V8]"),
        ("x: P", "x: Conjugate[P]"),
        ("x: attribute[float] = 1.0", "x: attribute[float]"),
    ],
)
def test_a_derived_type_fits(tmp_path: Path, general: str, special: str) -> None:
    """A unit type fits its base, a part its general class, a port its opposite.

    Example: `x: attribute[Speed]` over `x: attribute[float]`.
    """
    assert ":>> x" in clean(tmp_path, pair(general, special))


@pytest.mark.req("REQ-DGN-053")
@pytest.mark.parametrize(
    ("general", "special", "old", "new"),
    [
        ("x: attribute[int]", "x: attribute[float]", "'int'", "'float'"),
        ("x: attribute[Speed]", "x: attribute[float]", "'Speed'", "'float'"),
        ("x: V8", "x: Engine", "'V8'", "'Engine'"),
        ("x: P", "x: Port[Out, float]", "'P'", "definition of its own"),
        ("x: Port[In, float]", "x: P", "definition of its own", "'P'"),
        (
            "x: Port[In, float]",
            "x: Port[In, float]  # again",
            "definition of its own",
            "definition of its own",
        ),
    ],
)
def test_a_wider_type_or_a_port_in_place_does_not_fit(
    tmp_path: Path, general: str, special: str, old: str, new: str
) -> None:
    """The type may only get narrower; a port declared in place never fits.

    Example: `x: attribute[float]` over `x: attribute[int]`.
    """
    # Given x declared again with a wider type, or a port declared in place
    source = pair(general, special)

    # When it is translated / Then the only error, at that line, names both types
    message = only_error(tmp_path, source, line_of(source, f"    {special}\n"))
    assert old in message
    assert new in message


@pytest.mark.req("REQ-DGN-053")
def test_a_class_of_the_same_name_in_another_file_does_not_fit(tmp_path: Path) -> None:
    """A type is the one of its file, for parts, values and ports.

    Example: `E` of `base.pyoil` and `E` of the model.
    """
    # Given E, U and Q in base.pyoil and again in the model, with G(base) and L(G) using them
    own = (
        "class E(Part): ...\n\n\n"
        "class U(Attribute):\n    pass\n\n\n"
        "class Q(PortDef):\n    s: Port[Out, float]\n\n\n"
    )
    members = ("e: E", "u: attribute[U]", "q: Q")
    header = "from snakeoil import Attribute, Out, Part, Port, PortDef, attribute\n\n\n"
    (tmp_path / "base.pyoil").write_text(header + own + part("G(Part)", *members))
    source = "from base import G\n" + header + own + part("L(G)", *members)
    # When the model is translated
    result = translate(tmp_path, source)
    found = problems(result.err)

    # Then there are three errors: the part, the value and the port do not fit
    assert (result.code, [kind for _, kind, _ in found]) == (1, ["error"] * 3)
    assert "another file" in found[0][2]
    assert all("'base'" in message for _, _, message in found[1:])


@pytest.mark.req("REQ-DGN-053")
def test_a_type_that_is_faulty_itself_gets_no_second_error(tmp_path: Path) -> None:
    """The class of the member was refused, so nothing says whether it fits.

    Example: `class Odd(Part, Part)` marked as a requirement.
    """
    # Given x: Odd replaces x: Engine, and the class Odd is refused itself
    source = HEADER.replace("redefines,", "redefines, requirement,") + (
        "class Engine(Part): ...\n\n\n"
        '@requirement(id="R")\nclass Odd(Part, Part): ...\n\n\n'
        + part("G(Part)", "x: Engine")
        + part("L(G)", "x: Odd")
    )
    # When it is translated / Then it fails, but without a second error about the fit
    result = translate(tmp_path, source)
    assert result.code == 1
    assert "does not fit" not in result.err


@pytest.mark.req("REQ-DGN-054")
def test_a_formula_replaced_further_up_counts_only_there(tmp_path: Path) -> None:
    """`K` is wrong, `L(K)` replaces the plain value of `K`.

    Example: one error, at `K`.
    """
    # Given x a formula in G, a plain value in K(G), and another plain value in L(K)
    formula = f"{NUMBER} = Expression(lambda g: g.a + 3.0)"
    source = HEADER + part("G(Part)", "a: attribute[float]", formula)
    source += part("K(G)", "x: attribute[float] = 1.0")
    source += part("L(K)", "x: attribute[float] = 2.0")
    # When it is translated / Then the only error is at K and names G
    message = only_error(tmp_path, source, line_of(source, "= 1.0"))
    assert "'G'" in message


@pytest.mark.req("REQ-DGN-054")
def test_a_formula_may_replace_a_plain_value(tmp_path: Path) -> None:
    """Only the inherited value counts.

    Example: `attribute :>> x : Real = a + 1.0;`.
    """
    source = HEADER + part("G(Part)", "a: attribute[float]", f"{NUMBER} = 1.0")
    source += part("L(G)", f"{NUMBER} = Expression(lambda g: g.a + 1.0)")
    assert "attribute :>> x : Real = a + 1.0;" in clean(tmp_path, source)


@pytest.mark.req("REQ-DGN-055")
def test_a_relation_written_as_a_method_is_warned_about_too(tmp_path: Path) -> None:
    """Each class is told once, and what it meets is the nearest one.

    Example: `same` in `G`, `K(G)` and `L(K)`: two warnings.
    """
    # Given the relation same in G, again in K(G), and as a method in L(K)
    method = (
        "@assert_constraint\n    def same(self) -> bool:\n        return self.x > 2.0"
    )
    source = HEADER + part("G(Part)", NUMBER, RELATION)
    source += part("K(G)", RELATION.replace("0.0", "1.0")) + part("L(K)", method)

    # When it is translated
    result = translate(tmp_path, source)

    # Then it succeeds with two warnings, at K naming G and at L naming K
    assert result.code == 0, result.err
    found = problems(result.err)
    assert [(line, kind) for line, kind, _ in found] == [
        (line_of(source, "g.x > 1.0"), "warning"),
        (line_of(source, "def same"), "warning"),
    ]
    assert "'G'" in found[0][2]
    assert "'K'" in found[1][2]


@pytest.mark.req("REQ-DGN-055")
def test_relations_without_a_name_are_no_replacement(tmp_path: Path) -> None:
    """A relation without a name has none in common.

    Example: `assert_constraint(...)` in `G` and in `L(G)`.
    """
    plain = RELATION.removeprefix("same = ")
    source = HEADER + part("G(Part)", NUMBER, plain) + part("L(G)", plain)
    clean(tmp_path, source)


@pytest.mark.req("REQ-DGN-052")
def test_nested_parts_and_interfaces_are_written_as_before(tmp_path: Path) -> None:
    """The limit of A-92: they replace nothing and are no fault.

    Example: `class n(Part)` and `c = connect(...)` in `G` and in `L(G)`.
    """
    # Given nested parts and a connection in G, the same again in L(G)
    body = (
        "class m(Part):\n        p: P",
        "class n(Part):\n        q: Conjugate[P]",
        "c = connect(m.p, n.q)",
    )
    source = HEADER + TYPES + part("G(Part)", *body) + part("L(G)", *body)

    # When it is translated / Then it succeeds without a message
    result = translate(tmp_path, source)
    assert (result.code, result.err) == (0, "")


@pytest.mark.req("REQ-SRD-070")
def test_a_member_of_another_name_may_redefine_with_any_type(tmp_path: Path) -> None:
    """The type is compared for a member of the same name only (maldun, T-90).

    Example: `y: Banana = redefines(G.x)` with `x: Engine` in `G`.
    """
    # Given a member y whose type does not derive from that of x
    source = pair("x: Engine", "y: Banana = redefines(G.x)")

    # When the model is translated / Then there is no problem and y redefines x
    assert "part y : Banana redefines x;" in clean(tmp_path, source)
