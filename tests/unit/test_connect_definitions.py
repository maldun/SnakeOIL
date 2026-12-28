# SPDX-License-Identifier: MPL-2.0
"""Which definition a type or a port really has (A-84, F-1 of Verify).

A definition is the one of its file, not the one of its name: `Speed` of
`motors.pyoil` is not `Speed` of `gears.pyoil`.
"""

import io
from pathlib import Path

import pytest

from snakeoil.translate import main

HEADER = (
    "from snakeoil import (\n"
    "    Attribute, Conjugate, In, Out, Part, Port, PortDef, attribute, bind, port,\n"
    ")\n"
)


def translate(folder: Path, files: dict[str, str]) -> tuple[int, list[str]]:
    """Exit code and problems of the translation of `main.pyoil` of the files."""
    for name, source in files.items():
        (folder / f"{name}.pyoil").write_text(HEADER + source)
    err = io.StringIO()
    call = [str(folder / "main.pyoil"), "-o", str(folder / "out")]
    code = main(call, stdout=io.StringIO(), stderr=err)
    said = err.getvalue().splitlines()
    return code, [x for x in said if ": error: " in x or ": warning: " in x]


def motors(scalar: str) -> str:
    return (
        f"class Speed({scalar}):\n    pass\n\n\n"
        "class Motor(Part):\n    speed: attribute[Speed]\n"
    )


def gears(scalar: str) -> str:
    return (
        f"class Speed({scalar}):\n    pass\n\n\n"
        "class Gearbox(Part):\n    input_speed: attribute[Speed]\n"
    )


DRIVE = (
    "from motors import Motor\nfrom gears import Gearbox\n\n\n"
    "class Drive(Part):\n    motor: Motor = Motor()\n"
    "    gearbox: Gearbox = Gearbox()\n"
)


@pytest.mark.parametrize("scalars", [("float", "str"), ("float", "float")])
def test_types_of_the_same_name_in_two_files_differ(
    tmp_path: Path, scalars: tuple[str, str]
) -> None:
    """Each file defines its own `Speed`, so the two are unrelated (REQ-DGN-035).

    Example: `Speed(float)` of `motors` bound to `Speed(str)` of `gears`.
    """
    # Given two files with a `Speed` each
    files = {
        "motors": motors(scalars[0]),
        "gears": gears(scalars[1]),
        "main": DRIVE + "    bind(motor.speed, gearbox.input_speed)\n",
    }

    # When bound / Then one error that tells the two apart
    code, lines = translate(tmp_path, files)
    assert code == 1
    (line,) = lines
    assert "motors" in line
    assert "gears" in line


def test_a_declared_value_of_a_same_named_type_does_not_fit(tmp_path: Path) -> None:
    """The declared value follows the same rule (REQ-DGN-035).

    Example: `total: attribute[Speed] = motor.speed`.
    """
    # Given a `Speed` of its own file and one of the imported part
    main_file = (
        "from motors import Motor\n\n\n"
        "class Speed(float):\n    pass\n\n\n"
        "class Drive(Part):\n    motor: Motor = Motor()\n"
        "    total: attribute[Speed] = motor.speed\n"
    )

    # When translated / Then one error naming the file of the other
    code, lines = translate(tmp_path, {"motors": motors("float"), "main": main_file})
    assert code == 1
    (line,) = lines
    assert "motors" in line


def port_file(part: str) -> str:
    return (
        "class P(PortDef):\n    signal: Port[Out, float]\n\n\n"
        f"class {part}(Part):\n    link: P\n"
    )


def test_port_definitions_of_the_same_name_in_two_files_differ(tmp_path: Path) -> None:
    """Two files with a port definition `P` each (REQ-DGN-036).

    Example: `bind(a.link, b.link)`.
    """
    # Given the two definitions
    files = {
        "left": port_file("A"),
        "right": port_file("B"),
        "main": "from left import A\nfrom right import B\n\n\n"
        "class Both(Part):\n    a: A = A()\n    b: B = B()\n"
        "    bind(a.link, b.link)\n",
    }

    # When bound / Then one error naming both ends and both files
    code, lines = translate(tmp_path, files)
    assert code == 1
    (line,) = lines
    for text in ("a.link", "b.link", "left", "right"):
        assert text in line


def test_attribute_definitions_of_the_same_name_in_two_files_differ(
    tmp_path: Path,
) -> None:
    """Two `Light`, each an attribute definition (REQ-DGN-035).

    Example: `bind(a.light, b.light)`.
    """
    # Given two definitions
    light = "class Light(Attribute):\n    pass\n\n\nclass {}(Part):\n    light: attribute[Light]\n"
    files = {
        "left": light.format("A"),
        "right": light.format("B"),
        "main": "from left import A\nfrom right import B\n\n\n"
        "class Both(Part):\n    a: A = A()\n    b: B = B()\n"
        "    bind(a.light, b.light)\n",
    }

    # When bound / Then one error
    code, lines = translate(tmp_path, files)
    assert code == 1
    assert len(lines) == 1


SHARED = {
    "units": (
        "class Speed(float):\n    pass\n\n\n"
        "class P(PortDef):\n    signal: Port[Out, Speed]\n"
    ),
    "motors": (
        "from units import P, Speed\n\n\n"
        "class Motor(Part):\n    speed: attribute[Speed]\n    link: P\n"
    ),
    "gears": (
        "import units as u\n\n\n"
        "class Gearbox(Part):\n    input_speed: attribute[u.Speed]\n    link: u.P\n"
    ),
    "drives": (
        "from motors import Motor\n\n\nclass Drive(Part):\n    motor: Motor = Motor()\n"
    ),
}


def test_one_definition_reached_by_two_paths_fits(tmp_path: Path) -> None:
    """The same `Speed` and `P`, imported by two files (REQ-DGN-035, 036).

    Example: `gears` writes `u.Speed`, `motors` writes `Speed`.
    """
    # Given two parts that use one definition by two paths
    main_file = (
        "from motors import Motor\nfrom gears import Gearbox\n"
        "from units import Speed\n\n\n"
        "class Both(Part):\n    motor: Motor = Motor()\n"
        "    gearbox: Gearbox = Gearbox()\n"
        "    bind(motor.speed, gearbox.input_speed)\n"
        "    bind(motor.link, gearbox.link)\n"
        "    top: attribute[Speed] = motor.speed\n"
        "    flat: attribute[float] = gearbox.input_speed\n"
    )

    # When translated / Then no message
    assert translate(tmp_path, {**SHARED, "main": main_file}) == (0, [])


def test_a_definition_reached_through_a_chain_fits(tmp_path: Path) -> None:
    """A unit type with its base in a third file, through two imports.

    Example: `main` imports `Drive`, which imports `Motor`, which imports `Speed`.
    """
    # Given a part whose member types come from two files below
    main_file = (
        "from drives import Drive\nfrom motors import Motor\n\n\n"
        "class Both(Part):\n    drive: Drive = Drive()\n"
        "    motor: Motor = Motor()\n    total: attribute[float] = motor.speed\n"
    )

    # When translated / Then no message
    assert translate(tmp_path, {**SHARED, "main": main_file}) == (0, [])


OWN_A = (
    "class A(Part):\n    r: Port[In, float]\n    q: Port[In, float]\n\n\n"
    "class Special(A):\n    pass\n\n\n"
    "class P(PortDef):\n    signal: Port[In, float]\n\n\n"
    "class T(Part):\n    typed: P\n\n\n"
)


def box(statement: str) -> str:
    return (
        OWN_A + "class Box(Part):\n    a: A = A()\n    b: Special = Special()\n"
        "    t: T = T()\n" + f"    {statement}\n"
    )


def test_an_inherited_direct_port_is_the_same_port(tmp_path: Path) -> None:
    """A port of a general class has one definition (A-84).

    Example: `bind(a.r, b.r)` with `b` of a class derived from `A`.
    """
    # Given a port inherited by one end / When bound / Then no message
    assert translate(tmp_path, {"main": box("bind(a.r, b.r)")}) == (0, [])


def test_a_direct_port_against_a_typed_port_is_an_error(tmp_path: Path) -> None:
    """A direct port has no named definition (REQ-DGN-036).

    Example: `bind(a.r, t.typed)`.
    """
    # Given a direct and a typed port / When bound
    code, lines = translate(tmp_path, {"main": box("bind(a.r, t.typed)")})

    # Then one error naming both ends and the named definition
    assert code == 1
    (line,) = lines
    for text in ("a.r", "t.typed", "'P'"):
        assert text in line


def test_the_direct_ports_of_two_classes_differ(tmp_path: Path) -> None:
    """Two classes that write the same port have a definition each (A-84).

    Example: `bind(a.r, c.r)` with `c` of another class.
    """
    # Given two classes with the port `r`
    source = (
        "class A(Part):\n    r: Port[In, float]\n\n\n"
        "class C(Part):\n    r: Port[In, float]\n\n\n"
        "class Box(Part):\n    a: A = A()\n    c: C = C()\n    bind(a.r, c.r)\n"
    )

    # When bound / Then one error
    code, lines = translate(tmp_path, {"main": source})
    assert code == 1
    assert len(lines) == 1


def test_an_own_direct_port_is_one_error(tmp_path: Path) -> None:
    """REQ-DGN-042 alone, not REQ-DGN-036 as well.

    Example: `bind(own, inner.typed)` with `own: Port[In, float]`.
    """
    # Given an own direct port bound to a typed port
    source = (
        OWN_A + "class Box(Part):\n    own: Port[In, float]\n    inner: T = T()\n"
        "    bind(own, inner.typed)\n"
    )

    # When translated / Then one error that says to use a port definition
    code, lines = translate(tmp_path, {"main": source})
    assert code == 1
    (line,) = lines
    assert "PortDef" in line


def inheriting(part: str, feature: str, statement: str = "") -> str:
    """A file with a `Base` of its own that the class `part` derives from."""
    return (
        f"class Base(Part):\n    {feature}\n{statement}\n\n"
        f"class {part}(Base):\n    pass\n"
    )


@pytest.mark.parametrize(
    ("first", "second"),
    [
        ("r: Port[In, float]", "r: Port[Out, str]"),
        ("r: attribute[float]", "r: attribute[str]"),
    ],
    ids=["direct port", "value"],
)
def test_general_classes_of_the_same_name_in_two_files_differ(
    tmp_path: Path, first: str, second: str
) -> None:
    """An inherited feature is that of the general class of its own file (A-84).

    Example: `A` and `B` each derive from a `Base` of their own file.
    """
    # Given two parts with a general class named `Base` each
    files = {
        "left": inheriting("A", first),
        "right": inheriting("B", second),
        "main": "from left import A\nfrom right import B\n\n\n"
        "class Both(Part):\n    a: A = A()\n    b: B = B()\n    bind(a.r, b.r)\n",
    }

    # When their features are bound / Then one error
    code, lines = translate(tmp_path, files)
    assert code == 1
    assert len(lines) == 1


def test_a_port_of_a_shared_general_class_of_another_file_fits(tmp_path: Path) -> None:
    """Two classes of two files derive from one `Base` of a third (A-84).

    Example: `bind(a.r, b.r)` with `r: Port[In, float]` in `base`.
    """
    # Given one general class reached by two files
    part = "from base import Base\n\n\nclass {}(Base):\n    pass\n"
    files = {
        "base": "class Base(Part):\n    r: Port[In, float]\n",
        "left": part.format("A"),
        "right": part.format("B"),
        "main": "from left import A\nfrom right import B\n\n\n"
        "class Both(Part):\n    a: A = A()\n    b: B = B()\n    bind(a.r, b.r)\n",
    }

    # When bound / Then no message
    assert translate(tmp_path, files) == (0, [])
