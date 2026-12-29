# SPDX-License-Identifier: MPL-2.0
"""Declared values: an attribute that equals a value of a part member (T-66)."""

import io
from pathlib import Path

import pytest

from snakeoil.translate import main

HEADER = "from snakeoil import Part, Port, PortDef, Out, Ref, attribute\n\n\n"
MOTOR = "class Motor(Part):\n    speed: attribute[float]\n\n\n"


def translate(folder: Path, source: str) -> tuple[int, str, str]:
    """Exit code, standard error and output of the translation of the source."""
    model = folder / "model.pyoil"
    model.write_text(source)
    output = folder / "model.sysml"
    err = io.StringIO()
    code = main([str(model), "-o", str(output)], stdout=io.StringIO(), stderr=err)
    text = output.read_text("utf-8") if output.exists() else ""
    return code, err.getvalue(), text


def test_a_bound_value_may_be_inherited_in_an_imported_part(tmp_path: Path) -> None:
    """The value of an imported general type is found (REQ-SRD-132, 133).

    Example: `shown: attribute[float] = fast.speed` with `Fast(Motor)` imported.
    """
    # Given the parts in another file
    (tmp_path / "motors.pyoil").write_text(
        "from snakeoil import Part, attribute\n\n\n"
        + MOTOR
        + "class Fast(Motor):\n    pass\n"
    )
    source = (
        "from motors import Fast\nfrom snakeoil import Part, attribute\n\n\n"
        "class Drive(Part):\n    fast: Fast = Fast()\n"
        "    shown: attribute[float] = fast.speed\n"
    )

    # When it is translated
    code, _, text = translate(tmp_path, source)

    # Then the attribute has the value
    assert code == 0
    assert "        attribute shown : Real = fast.speed;" in text.splitlines()


def test_the_names_of_a_bound_value_are_quoted(tmp_path: Path) -> None:
    """Each name is quoted where SysML needs it (REQ-SWR-069).

    Example: the attribute `port` of the member `part`.
    """
    # Given names that SysML keeps for itself
    source = (
        HEADER
        + "class Motor(Part):\n    port: attribute[float]\n\n\n"
        + "class Drive(Part):\n    part: Motor = Motor()\n"
        + "    shown: attribute[float] = part.port\n"
    )

    # When it is translated
    _, _, text = translate(tmp_path, source)

    # Then both are quoted
    assert "        attribute shown : Real = 'part'.'port';" in text.splitlines()


@pytest.mark.parametrize(
    ("member", "value", "shown"),
    [
        ("motor: Motor = Motor()", "motor.speed * 2.0", "shown"),
        ("motor: Ref[Motor]", "motor.speed", "motor.speed"),
        ("motor: Motor = Motor()", "motor.plug", "motor.plug"),
        ("motor: Motor = Motor()", "motor.speed.more", "shown"),
    ],
    ids=["formula", "reference member", "a port", "deeper name"],
)
def test_only_a_single_value_of_a_part_member_is_read(
    tmp_path: Path, member: str, value: str, shown: str
) -> None:
    """Anything else stays an error that names it (REQ-SYN-066).

    Example: `shown: attribute[float] = motor.speed * 2.0`.
    """
    # Given a motor with a value and a port, and the declared value
    source = (
        HEADER
        + "class P(PortDef):\n    signal: Port[Out, float]\n\n\n"
        + "class Motor(Part):\n    speed: attribute[float]\n    plug: P\n\n\n"
        + f"class Drive(Part):\n    {member}\n"
        + f"    shown: attribute[float] = {value}\n"
    )

    # When it is translated
    code, err, _ = translate(tmp_path, source)

    # Then one error names it
    assert code == 1
    assert shown in err
    assert len(err.splitlines()) == 1


def test_an_attribute_definition_takes_no_bound_value(tmp_path: Path) -> None:
    """A member of an attribute definition keeps its literal default only.

    Example: `x: attribute[float] = other.x` in `class V(Attribute)`.
    """
    # Given an attribute definition with such a value
    source = (
        "from snakeoil import Attribute, attribute\n\n\n"
        "class V(Attribute):\n    x: attribute[float] = other.x\n"
    )

    # When it is translated
    code, err, _ = translate(tmp_path, source)

    # Then it is an error
    assert code == 1
    assert "'x'" in err


def test_a_port_that_redeclares_an_inherited_value_is_none(tmp_path: Path) -> None:
    """The nearest declaration of a name counts, not one of a general type.

    Example: `x` is an attribute of `Base` and a port of `Motor(Base)`.
    """
    # Given a name that the special part declares as a port
    source = (
        HEADER
        + "class P(PortDef):\n    signal: Port[Out, float]\n\n\n"
        + "class Base(Part):\n    x: attribute[float]\n\n\n"
        + "class Motor(Base):\n    x: P\n\n\n"
        + "class Drive(Part):\n    motor: Motor = Motor()\n"
        + "    shown: attribute[float] = motor.x\n"
    )

    # When it is translated
    code, err, _ = translate(tmp_path, source)

    # Then one error names the end, one the port that replaces a value (A-92)
    assert code == 1
    end, replacement = err.splitlines()
    assert "'motor.x' is no value" in end
    assert "'Motor' declares 'x' as a port" in replacement


@pytest.mark.parametrize(
    "owner",
    [
        "class Drive(Part):\n    class inner(Part):\n",
        "@usage\nclass drive(Part):\n    class inner(Part):\n",
    ],
    ids=["nested part", "usage context"],
)
def test_a_value_is_bound_inside_a_nested_part_and_a_context(
    tmp_path: Path, owner: str
) -> None:
    """The rule is the same wherever a part body is (REQ-SRD-132).

    Example: `shown: attribute[float] = motor.speed` in a nested part.
    """
    # Given the declared value one level down
    source = (
        "from snakeoil import Part, attribute, usage\n\n\n"
        + MOTOR
        + owner
        + "        motor: Motor = Motor()\n"
        + "        shown: attribute[float] = motor.speed\n"
    )

    # When it is translated
    code, err, text = translate(tmp_path, source)

    # Then the attribute has the value
    assert (code, err) == (0, "")
    assert "attribute shown : Real = motor.speed;" in text
