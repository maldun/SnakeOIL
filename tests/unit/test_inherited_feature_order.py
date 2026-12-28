# SPDX-License-Identifier: MPL-2.0
"""The feature an end names is the one Python finds (F-19).

With several general classes the order is Python's method resolution order. The
expected class of each case is asked from Python, not from the reader.
"""

import io
from collections.abc import Sequence
from pathlib import Path

import pytest

from snakeoil.translate import main

HEADER = (
    "from snakeoil import (\n"
    "    Conjugate, Out, Part, Port, PortDef, attribute, bind, connect,\n"
    ")\n\n\n"
)
DEFINITIONS = (
    "class P(PortDef):\n    signal: Port[Out, float]\n\n\n"
    "class Q(PortDef):\n    signal: Port[Out, float]\n\n\n"
)
DIAMOND = {"G": "", "K": "G", "L": "G", "A": "K, L"}
SWAPPED = {"G": "", "K": "G", "L": "G", "A": "L, K"}
DEEPER = {"G": "", "K": "G", "M": "K", "L": "G", "N": "L", "A": "M, N"}
UNEVEN = {"G": "", "K": "G", "M": "K", "L": "G", "A": "M, L"}
CHAIN = {"G": "", "K": "G", "A": "K"}


def translate(folder: Path, files: dict[str, str]) -> tuple[int, list[str], str]:
    """Exit code, problems and written text for `main.pyoil` of the files."""
    for name, source in files.items():
        (folder / f"{name}.pyoil").write_text(HEADER + source)
    out, err = folder / "out.sysml", io.StringIO()
    call = [str(folder / "main.pyoil"), "-o", str(out)]
    code = main(call, stdout=io.StringIO(), stderr=err)
    said = err.getvalue().splitlines()
    found = [x for x in said if ": error: " in x or ": warning: " in x]
    return code, found, out.read_text() if out.is_file() else ""


def classes(bases: dict[str, str], members: dict[str, str]) -> str:
    """Part classes with the given bases; a class without a member is empty."""
    return "".join(
        f"class {name}({base or 'Part'}):\n    {members.get(name, 'pass')}\n\n\n"
        for name, base in bases.items()
    )


def python_finds(bases: dict[str, str], declaring: Sequence[str]) -> str:
    """Which of the declaring classes Python takes the name of `A` from."""
    made: dict[str, type] = {}
    for name, base in bases.items():
        parents = tuple(made[b] for b in base.split(", ") if b)
        made[name] = type(name, parents, {"x": name} if name in declaring else {})
    return next(str(vars(c)["x"]) for c in made["A"].__mro__ if "x" in vars(c))


def without_misfit(lines: list[str]) -> list[str]:
    """The other problems of a model whose second `x` has a type that does not fit.

    That is one error since A-92 (REQ-DGN-053); the ends are still checked.
    """
    others = [line for line in lines if "declares 'x' again" not in line]
    assert len(lines) - len(others) == 1, lines
    return others


def box(second: str, statement: str) -> str:
    """`Box` with `a: A` and `b: B`, where `B` holds `second`."""
    return (
        f"class B(Part):\n    {second}\n\n\n"
        "class Box(Part):\n    a: A = A()\n    b: B = B()\n"
        f"    {statement}\n"
    )


HIERARCHIES = pytest.mark.parametrize(
    "bases",
    [DIAMOND, SWAPPED, DEEPER, UNEVEN, CHAIN],
    ids=["diamond", "swapped", "deeper", "uneven", "chain"],
)


def last_override(bases: dict[str, str]) -> str:
    """The class that declares `x` again: `L`, or `K` in the plain chain."""
    return "L" if "L" in bases else "K"


@pytest.mark.req("REQ-DGN-043")
@HIERARCHIES
@pytest.mark.parametrize("conjugated", [False, True], ids=["plain", "conjugate"])
def test_connect_checks_the_port_python_finds(
    tmp_path: Path, bases: dict[str, str], conjugated: bool
) -> None:
    """`connect` judges the direction of the port Python finds.

    Example: `class A(K, L)` where only `L(G)` declares `x` again, conjugated.
    """
    # Given `x: P` in G and `x: Conjugate[P]` in a class below it
    again = last_override(bases)
    members = {"G": "x: P", again: "x: Conjugate[P]"}
    taken = python_finds(bases, ["G", again])
    owner_is_conjugated = taken == again
    second = "y: Conjugate[P]" if conjugated else "y: P"
    source = DEFINITIONS + classes(bases, members)

    # When connected
    code, lines, text = translate(
        tmp_path, {"main": source + box(second, "link = connect(a.x, b.y)")}
    )

    # Then it is accepted exactly if one of the two ends is conjugated
    if owner_is_conjugated != conjugated:
        assert (code, lines) == (0, [])
        assert "interface link connect a.x to b.y;" in text
    else:
        assert code == 1
        (line,) = lines
        assert f"{'both' if conjugated else 'neither'} conjugated" in line


@pytest.mark.req("REQ-DGN-036")
@HIERARCHIES
@pytest.mark.parametrize("definition", ["P", "Q"])
def test_bind_of_ports_takes_the_port_python_finds(
    tmp_path: Path, bases: dict[str, str], definition: str
) -> None:
    """`bind` compares the definition of the port Python finds.

    Example: `L` declares `x: Q` where `G` has `x: P`.
    """
    # Given `x: P` in G and `x: Q` in a class below it
    again = last_override(bases)
    taken = python_finds(bases, ["G", again])
    wanted = "Q" if taken == again else "P"
    source = DEFINITIONS + classes(bases, {"G": "x: P", again: "x: Q"})
    source += box(f"y: {definition} = {definition}()", "bind(a.x, b.y)")

    # When bound
    code, lines, _ = translate(tmp_path, {"main": source})

    # Then only a port of that definition fits
    assert code == 1  # `x: Q` cannot replace `x: P`
    faults = without_misfit(lines)
    assert len(faults) == (0 if definition == wanted else 1), lines
    assert all("bind joins 'a.x'" in fault for fault in faults)


VALUE_FORMS = pytest.mark.parametrize(
    "statement",
    ["bind(a.x, b.y)", "total: attribute[str] = a.x"],
    ids=["bind", "declared"],
)


@pytest.mark.req("REQ-DGN-035")
@HIERARCHIES
@VALUE_FORMS
def test_a_value_is_the_one_python_finds(
    tmp_path: Path, bases: dict[str, str], statement: str
) -> None:
    """The type of a value end is that of the declaration Python finds.

    Example: `L` declares `x: attribute[str]` where `G` has `attribute[float]`.
    """
    # Given `x` of float in G and of str in a class below it
    again = last_override(bases)
    assert python_finds(bases, ["G", again]) == again
    members = {"G": "x: attribute[float]", again: "x: attribute[str]"}
    source = classes(bases, members) + box("y: attribute[str]", statement)

    # When translated / Then the str fits
    code, lines, _ = translate(tmp_path, {"main": source})
    assert (code, without_misfit(lines)) == (1, [])


@pytest.mark.req("REQ-DGN-043")
def test_a_diamond_over_two_files(tmp_path: Path) -> None:
    """Each file says what its own names mean.

    Example: `G`, `K`, `L` in `base`, `A(K, L)` in the translated file.
    """
    # Given the general classes of the diamond in another file
    lower = {"G": "", "K": "G", "L": "G"}
    base = DEFINITIONS + classes(lower, {"G": "x: P", "L": "x: Conjugate[P]"})
    main_file = "from base import K, L, P\n\n\nclass A(K, L):\n    pass\n\n\n" + box(
        "y: P", "link = connect(a.x, b.y)"
    )

    # When connected
    code, lines, text = translate(tmp_path, {"base": base, "main": main_file})

    # Then the port of L is taken
    assert (code, lines) == (0, [])
    assert "interface link connect a.x to b.y;" in text


@pytest.mark.req("REQ-DGN-043")
def test_an_imported_class_keeps_its_own_general_classes(tmp_path: Path) -> None:
    """A class of the translated file with the name `G` is not the `G` of `base`.

    Example: `base` has the diamond, `main` another `G`.
    """
    # Given a diamond in `base` and an unrelated `G` in the translated file
    base = DEFINITIONS + classes(DIAMOND, {"G": "x: P", "L": "x: Conjugate[P]"})
    main_file = "from base import A, P\n\n\nclass G(Part):\n    x: P\n\n\n" + box(
        "y: P", "link = connect(a.x, b.y)"
    )

    # When connected
    code, lines, _ = translate(tmp_path, {"base": base, "main": main_file})

    # Then the port of L of `base` is taken
    assert (code, lines) == (0, [])


@pytest.mark.req("REQ-DGN-043")
def test_an_order_python_refuses_is_read_as_before(tmp_path: Path) -> None:
    """Python would not run this; the translator says nothing new.

    Example: `class A(G, K)` with `class K(G)`.
    """
    # Given an order Python refuses, where `G` declares `x: P`
    members = {"G": "x: P", "K": "x: Conjugate[P]"}
    source = DEFINITIONS + classes({"G": "", "K": "G", "A": "G, K"}, members)
    source += box("y: Conjugate[P]", "link = connect(a.x, b.y)")

    # When connected
    code, lines, _ = translate(tmp_path, {"main": source})

    # Then the port read depth first is taken: that of `G`
    assert (code, lines) == (0, [])


@pytest.mark.req("REQ-DGN-043")
@pytest.mark.parametrize(
    "bases",
    [{"A": "K", "K": "A"}, {"G": "", "A": "G, Missing"}],
    ids=["cycle", "unknown class"],
)
def test_a_cycle_or_an_unknown_general_class_ends_in_errors(
    tmp_path: Path, bases: dict[str, str]
) -> None:
    """The order of such classes is never asked for.

    Example: `class A(K)` with `class K(A)`.
    """
    # Given classes that are no part classes / When connected
    source = DEFINITIONS + classes(bases, {"K": "x: P"})
    source += box("y: P", "link = connect(a.x, b.y)")
    code, lines, text = translate(tmp_path, {"main": source})

    # Then the run ends with errors about them and writes nothing
    assert (code, text) == (1, "")
    assert any("'A'" in line for line in lines)
