# SPDX-License-Identifier: MPL-2.0
"""The bind statement: ends, imported parts, quoting, IF-002 v11 (T-65)."""

import io
from dataclasses import fields
from pathlib import Path

import pytest

from snakeoil.model import Binding
from snakeoil.translate import main

HEADER = "from snakeoil import Literal, Many, Part, attribute, bind\n\n"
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


def test_a_binding_has_the_fields_of_if_002() -> None:
    """IF-002 v11: a binding is its two ends and its line.

    Example: `Binding((("a", "x"), (None, "y")), 3)`.
    """
    # Given the type / When its fields are listed / Then they are those of IF-002
    assert [f.name for f in fields(Binding)] == ["ends", "line"]


def test_an_end_may_name_a_member_of_an_imported_part(tmp_path: Path) -> None:
    """A member typed by an imported part is an end (REQ-SRD-133).

    Example: `bind(motor.speed, motor.speed)` with `Motor` in `motors.pyoil`.
    """
    # Given the part in another file
    (tmp_path / "motors.pyoil").write_text(
        "from snakeoil import Part, attribute\n\n\n" + MOTOR
    )
    source = (
        "from motors import Motor\nfrom snakeoil import Part, bind\n\n\n"
        "class Drive(Part):\n    motor: Motor = Motor()\n    other: Motor = Motor()\n"
        "    bind(motor.speed, other.speed)\n"
    )

    # When it is translated
    code, err, text = translate(tmp_path, source)

    # Then both files are written without a problem, and the binding is there
    assert code == 0
    assert [line for line in err.splitlines() if not line.startswith("wrote ")] == []
    assert "        bind motor.speed = other.speed;" in text.splitlines()


def test_a_name_that_is_a_keyword_of_sysml_is_quoted(tmp_path: Path) -> None:
    """Each name of an end is quoted where SysML needs it (REQ-SWR-068).

    Example: the attribute `port` of the member `part`.
    """
    # Given names that SysML keeps for itself
    source = (
        HEADER
        + "class Motor(Part):\n    port: attribute[float]\n\n\n"
        + "class Drive(Part):\n    part: Motor = Motor()\n    motor: Motor = Motor()\n"
        + "    bind(part.port, motor.port)\n"
    )

    # When it is translated
    _, _, text = translate(tmp_path, source)

    # Then both are quoted
    assert "        bind 'part'.'port' = motor.'port';" in text.splitlines()


@pytest.mark.parametrize(
    "member",
    ["motor: Many[Motor, Literal[1]]", "motor: float"],
    ids=["many of one", "no part"],
)
def test_a_member_that_is_no_single_part_is_no_end(tmp_path: Path, member: str) -> None:
    """A `Many` member stays none, whatever its bounds (REQ-SYN-067).

    Example: `motor: Many[Motor, Literal[1]]`.
    """
    # Given the member and a bind through it
    source = (
        HEADER
        + MOTOR
        + f"class Drive(Part):\n    {member}\n    other: Motor = Motor()\n"
        + "    bind(motor.speed, other.speed)\n"
    )

    # When it is translated
    code, err, _ = translate(tmp_path, source)

    # Then an error names the end
    assert code == 1
    assert "motor.speed" in err


def test_a_part_usage_context_holds_a_binding(tmp_path: Path) -> None:
    """The members of a usage context follow the rules of a part class (A-29).

    Example: `bind(motor.speed, other.speed)` in a `@usage` class.
    """
    # Given a context with a bind
    source = (
        "from snakeoil import Part, attribute, bind, usage\n\n\n"
        + MOTOR
        + "@usage\nclass Plant(Part):\n    motor: Motor = Motor()\n"
        + "    other: Motor = Motor()\n    bind(motor.speed, other.speed)\n"
    )

    # When it is translated
    code, err, text = translate(tmp_path, source)

    # Then the binding is written
    assert (code, err) == (0, "")
    assert "bind motor.speed = other.speed;" in text
