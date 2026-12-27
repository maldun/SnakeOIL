# SPDX-License-Identifier: MPL-2.0
"""The rows of the rule table of A-87 that have no scenario of their own."""

from pathlib import Path
from unittest.mock import patch

import pytest

from snakeoil.support.inheritance import Hierarchy
from tests.helpers.connect_models import line_of, problems, translate

HEADER = (
    "from snakeoil import (\n"
    "    Out, Part, Port, PortDef, State, StateMachine, attribute, bind, connect,\n"
    "    requirement, transition,\n"
    ")\n\n\n"
)
PORTS = "class P(PortDef):\n    signal: Port[Out, float]\n\n\n"
NUMBER = "x: attribute[float]"


def part(head: str, member: str = "pass") -> str:
    """One class with one member line."""
    return f"class {head}:\n    {member}\n\n\n"


def diamond(left: str, right: str) -> str:
    """`A(K, L)` over `G`, where `G` declares `x` and `K` and `L` have the members."""
    return (
        part("G(Part)", NUMBER)
        + part("K(G)", left)
        + part("L(G)", right)
        + part("A(K, L)")
        + part("Derived(A)")
    )


@pytest.mark.req("REQ-DGN-045")
@pytest.mark.parametrize(
    ("left", "right"),
    [("pass", NUMBER), (NUMBER, "pass"), ("pass", "pass")],
    ids=["right", "left", "none"],
)
def test_a_diamond_with_one_override_is_silent(
    tmp_path: Path, left: str, right: str
) -> None:
    """One class replaces the member of `G`: Python's choice is the only one.

    Example: only `L` declares `x` again.
    """
    # Given a diamond in which at most one middle class declares `x` again
    source = HEADER + diamond(left, right)

    # When translated
    result = translate(tmp_path, source)

    # Then there is no message
    assert (result.code, result.err) == (0, "")


@pytest.mark.req("REQ-DGN-045")
def test_a_diamond_with_two_overrides_warns_once(tmp_path: Path) -> None:
    """Neither replaces the other; the class derived from `A` adds no warning.

    Example: `K` and `L` both declare `x` again, `class Derived(A)`.
    """
    # Given a diamond in which both middle classes declare `x` again
    source = HEADER + diamond(NUMBER, NUMBER)

    # When translated
    result = translate(tmp_path, source)

    # Then one warning, at `A`, names the two
    ((line, kind, message),) = problems(result.err)
    assert (result.code, line, kind) == (0, line_of(source, "class A(K, L)"), "warning")
    assert "'K'" in message
    assert "'L'" in message


@pytest.mark.req("REQ-DGN-035")
@pytest.mark.parametrize(
    "statement",
    ["bind(a.x, b.y)", "total: attribute[float] = a.x"],
    ids=["bind", "declared"],
)
def test_an_inherited_member_of_the_wrong_kind(tmp_path: Path, statement: str) -> None:
    """The first class that declares the name decides, whatever the kind.

    Example: `x: P` in `K` hides the attribute `x` of `L`.
    """
    # Given a port `x` in `K` and an attribute `x` in `L`
    source = (
        HEADER
        + PORTS
        + part("K(Part)", "x: P")
        + part("L(Part)", NUMBER)
        + part("A(K, L)")
        + part("B(Part)", "y: attribute[float]")
        + "class Box(Part):\n    a: A = A()\n    b: B = B()\n"
        + f"    {statement}\n"
    )

    # When translated
    result = translate(tmp_path, source)

    # Then it is an error at that line, beside the warning at `A`
    errors = [n for n, kind, _ in problems(result.err) if kind == "error"]
    assert (result.code, errors) == (1, [line_of(source, statement)])


@pytest.mark.req("REQ-DGN-043")
def test_connect_gives_the_error_and_the_warning(tmp_path: Path) -> None:
    """An attribute found first is no port, and `A` still inherits the name twice.

    Example: `connect(a.x, b.y)` with `class A(K, L)`.
    """
    # Given an attribute `x` in `K` and a port `x` in `L`
    source = (
        HEADER
        + PORTS
        + part("K(Part)", NUMBER)
        + part("L(Part)", "x: P")
        + part("A(K, L)")
        + part("B(Part)", "y: P")
        + "class Box(Part):\n    a: A = A()\n    b: B = B()\n"
        + "    link = connect(a.x, b.y)\n"
    )

    # When translated
    result = translate(tmp_path, source)

    # Then both are reported
    kinds = sorted(kind for _, kind, _ in problems(result.err))
    assert (result.code, kinds) == (1, ["error", "warning"])


GUARD = (
    "class Running(StateMachine):\n"
    "    subject = A\n\n"
    "    class Slow(State):\n        initial = True\n\n"
    "    class Fast(State): ...\n\n"
    "    @transition(Slow, Fast)\n"
    "    @staticmethod\n"
    "    def speed_up(a: A) -> bool:\n"
    "        return a.engine.speed > 1.0\n"
)
CONSTRAINT = (
    '@requirement(id="R1")\n'
    "def slow(a: A) -> bool:\n"
    '    """The engine is slow."""\n'
    "    assert a.engine.speed < 9.0\n"
    "    return True\n"
)


@pytest.mark.req("REQ-SYN-075")
@pytest.mark.parametrize("use", [CONSTRAINT, GUARD], ids=["constraint", "guard"])
def test_a_path_through_an_inherited_part_of_another_file(
    tmp_path: Path, use: str
) -> None:
    """The class of `engine` is the one the file of `G` means.

    Example: `base` and the translated file each have an `Engine`.
    """
    # Given `G` with an engine in `base`, and another `Engine` in the translated file
    base = (
        HEADER
        + part("Engine(Part)", "speed: attribute[float]")
        + part("G(Part)", "engine: Engine = Engine()")
    )
    tmp_path.mkdir(exist_ok=True)
    (tmp_path / "base.pyoil").write_text(base)
    source = HEADER + "from base import G\n\n\n"
    source += part("Engine(Part)", "mass: attribute[float]") + part("A(G)") + use

    # When translated
    result = translate(tmp_path, source)

    # Then `speed` is found
    assert result.code == 0, result.err


@pytest.mark.req("REQ-DGN-045")
def test_no_order_is_asked_for_without_a_second_general_class(tmp_path: Path) -> None:
    """A name can only come twice where some class has two general classes.

    Counted, not timed: a chain of classes must not cost an order per class.

    Example: `C1(C0)` to `C29(C28)` asks for no order.
    """
    # Given a chain of part classes
    source = HEADER + part("C0(Part)", "x0: attribute[float]")
    source += "".join(
        part(f"C{i}(C{i - 1})", f"x{i}: attribute[float]") for i in range(1, 30)
    )

    # When translated
    with patch.object(Hierarchy, "order", autospec=True) as asked:
        result = translate(tmp_path, source)

    # Then no order was needed
    assert (result.code, result.err, asked.call_count) == (0, "", 0)
