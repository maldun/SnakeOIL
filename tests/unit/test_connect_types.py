# SPDX-License-Identifier: MPL-2.0
"""The types and directions of the ends of connections (T-70)."""

import io
from pathlib import Path

import pytest

from snakeoil.translate import main

HEADER = (
    "from snakeoil import (\n"
    "    Attribute, Conjugate, Out, Part, Port, PortDef, attribute, bind,\n"
    ")\n"
    "from snakeoil.lib import isq\n"
    "from snakeoil.lib.isq import TorqueValue\n"
    "from snakeoil.lib.scalar_values import Integer, Real\n\n\n"
    "class Light(Attribute):\n    pass\n\n\n"
    "class Heavy(Attribute):\n    pass\n\n\n"
)


def translate(folder: Path, source: str) -> tuple[int, list[str]]:
    """Exit code and the messages of the translation of the model."""
    model = folder / "model.pyoil"
    model.write_text(source)
    err = io.StringIO()
    code = main([str(model)], stdout=io.StringIO(), stderr=err)
    return code, err.getvalue().splitlines()


def pair(first: str, second: str, statement: str = "bind(a.value, b.value)") -> str:
    """Two parts with a value each of the given types, and one statement."""
    return (
        HEADER
        + f"class A(Part):\n    value: attribute[{first}]\n\n\n"
        + f"class B(Part):\n    value: attribute[{second}]\n\n\n"
        + "class Both(Part):\n    a: A = A()\n    b: B = B()\n"
        + f"    {statement}\n"
    )


@pytest.mark.parametrize(
    ("first", "second"),
    [
        ("Integer", "int"),
        ("int", "Integer"),
        ("Real", "float"),
        ("Integer", "Real"),
        ("TorqueValue", "isq.TorqueValue"),
        ("Light", "Light"),
    ],
)
def test_types_that_are_the_same_or_specialize_fit(
    tmp_path: Path, first: str, second: str
) -> None:
    """A library name is the type it stands for (REQ-DGN-035).

    Example: `Integer` bound to `int`.
    """
    # Given two types that fit / When bound / Then no message
    assert translate(tmp_path, pair(first, second)) == (0, [])


@pytest.mark.parametrize(
    ("first", "second"),
    [("bool", "int"), ("Light", "Heavy"), ("TorqueValue", "float")],
)
def test_unrelated_types_are_one_error(tmp_path: Path, first: str, second: str) -> None:
    """Neither fits the other, as in SysML (REQ-DGN-035).

    Example: a `bool` bound to an `int`.
    """
    # Given unrelated types / When bound
    code, lines = translate(tmp_path, pair(first, second))

    # Then one error names both
    assert code == 1
    (line,) = lines
    assert f"'{first}'" in line
    assert f"'{second}'" in line


MOTOR_FILE = (
    "from snakeoil import Part, Port, PortDef, Out, attribute\n\n\n"
    "class Speed(float):\n    pass\n\n\n"
    "class Motor(Part):\n    speed: attribute[Speed]\n"
)


@pytest.mark.parametrize(("target", "code"), [("float", 0), ("int", 1), ("str", 1)])
def test_a_unit_type_of_an_imported_part_keeps_its_base(
    tmp_path: Path, target: str, code: int
) -> None:
    """The file need not import the unit type (REQ-DGN-035).

    Example: `Speed(float)` of a motor file into a `float` attribute.
    """
    # Given a part of another file whose value has a unit type of that file
    (tmp_path / "motor.pyoil").write_text(MOTOR_FILE)
    source = (
        "from motor import Motor\nfrom snakeoil import Part, attribute\n\n\n"
        "class Drive(Part):\n    motor: Motor = Motor()\n"
        f"    shown: attribute[{target}] = motor.speed\n"
    )

    # When it is translated / Then only a type that fits is silent
    found, lines = translate(tmp_path, source)
    errors = [line for line in lines if ": error: " in line]
    assert (found, len(errors)) == (code, code)


def test_ports_with_two_faults_give_one_message(tmp_path: Path) -> None:
    """Unrelated definitions are reported before the direction (REQ-DGN-036).

    Example: `P` bound to `Conjugate[Q]`.
    """
    # Given ports of two definitions and of opposite direction
    source = (
        HEADER
        + "class P(PortDef):\n    signal: Port[Out, float]\n\n\n"
        + "class Q(PortDef):\n    signal: Port[Out, float]\n\n\n"
        + "class Inner(Part):\n    pipe: Conjugate[Q] = Q()\n\n\n"
        + "class Box(Part):\n    reader: P = P()\n    inner: Inner = Inner()\n"
        + "    bind(reader, inner.pipe)\n"
    )

    # When bound
    code, lines = translate(tmp_path, source)

    # Then one error names the definitions
    assert code == 1
    (line,) = lines
    assert "'P'" in line
    assert "'Q'" in line
