# SPDX-License-Identifier: MPL-2.0
"""Ends named by the class, and connect through a part member (T-67)."""

import io
import runpy
from pathlib import Path

import pytest

from snakeoil.translate import main

HEADER = (
    "from snakeoil import (\n"
    "    Conjugate, Many, Literal, Out, Part, Port, PortDef, Ref, attribute, bind,\n"
    "    connect,\n"
    ")\n\n\n"
)
MOTOR = "class Motor(Part):\n    speed: attribute[float]\n\n\n"
PORTS = (
    "class P(PortDef):\n    signal: Port[Out, float]\n\n\n"
    "class Skill(Part):\n    reader: Conjugate[P] = P()\n    level: attribute[float]\n\n\n"
)
USER = "    class User(Part):\n        out_code: P\n\n"


def translate(folder: Path, source: str) -> tuple[int, str, str]:
    """Exit code, standard error and output of the translation of the source."""
    model = folder / "model.pyoil"
    model.write_text(source)
    output = folder / "model.sysml"
    err = io.StringIO()
    code = main([str(model), "-o", str(output)], stdout=io.StringIO(), stderr=err)
    text = output.read_text("utf-8") if output.exists() else ""
    return code, err.getvalue(), text


def errors(err: str) -> list[str]:
    """The lines of the standard error that are errors."""
    return [line for line in err.splitlines() if ": error: " in line]


def test_a_class_two_members_have_names_both(tmp_path: Path) -> None:
    """A class held by two members is one error naming them (REQ-DGN-032).

    Example: `Motor.speed` with `left` and `right`.
    """
    # Given two members of one class
    source = (
        HEADER
        + MOTOR
        + "class Drive(Part):\n    left: Motor = Motor()\n    right: Motor = Motor()\n"
        + "    total: attribute[float] = Motor.speed\n"
    )

    # When it is translated
    code, err, _ = translate(tmp_path, source)

    # Then one error names both members
    assert code == 1
    (message,) = errors(err)
    assert "'left'" in message
    assert "'right'" in message


@pytest.mark.parametrize("other", ["Ref[Motor]", "Many[Motor, Literal[2]]"])
def test_a_ref_or_many_member_does_not_make_a_class_ambiguous(
    tmp_path: Path, other: str
) -> None:
    """Only a single part member can be an end (REQ-SYN-067, 068).

    Example: `motor: Motor` beside `spare: Ref[Motor]`.
    """
    # Given one single member and one that is no end
    source = (
        HEADER
        + MOTOR
        + f"class Drive(Part):\n    motor: Motor = Motor()\n    spare: {other}\n"
        + "    bind(Motor.speed, motor.speed)\n"
    )

    # When it is translated
    code, err, text = translate(tmp_path, source)

    # Then the class names the single member, so both ends are the same
    assert (code, errors(err)) == (0, [])
    assert "both ends of bind are the same" in err
    assert "        bind motor.speed = motor.speed;" in text.splitlines()


def test_connect_reaches_an_inherited_port_of_a_part_member(tmp_path: Path) -> None:
    """The port behind the dot may be inherited (A-83).

    Example: `verifier: Verifier` with `class Verifier(Skill)`.
    """
    # Given a part member whose port comes from a general type
    source = (
        HEADER
        + PORTS
        + "class Verifier(Skill):\n    pass\n\n\n"
        + "class Flow(Part):\n    verifier: Verifier = Verifier()\n\n"
        + USER
        + "    check = connect(User.out_code, Verifier.reader)\n"
    )

    # When it is translated
    code, err, text = translate(tmp_path, source)

    # Then the interface names the member
    assert (code, errors(err)) == (0, [])
    assert "interface check connect User.out_code to verifier.reader;" in text


@pytest.mark.parametrize(
    ("member", "end"),
    [
        ("verifier: Ref[Skill]", "verifier.reader"),
        ("verifier: Many[Skill, Literal[2]]", "verifier.reader"),
        ("verifier: Skill = Skill()", "verifier.level"),
        ("verifier: Skill = Skill()", "verifier.nothing"),
    ],
)
def test_what_is_no_end_of_connect(tmp_path: Path, member: str, end: str) -> None:
    """A `Ref` or `Many` member, an attribute and an unknown name are no ends.

    Example: `connect(User.out_code, verifier.level)` (REQ-SRD-020, A-79).
    """
    # Given the member and the end
    source = (
        HEADER
        + PORTS
        + f"class Flow(Part):\n    {member}\n\n"
        + USER
        + f"    check = connect(User.out_code, {end})\n"
    )

    # When it is translated
    code, err, _ = translate(tmp_path, source)

    # Then one error names the end
    assert code == 1
    (message,) = errors(err)
    assert f"'{end}'" in message


def test_the_forms_named_by_class_run_as_python(tmp_path: Path) -> None:
    """The class form is valid Python (REQ-SYN-073).

    Example: `connect(User.out_code, Skill.reader)` in a class body.
    """
    # Given each end named by the class
    source = (
        HEADER
        + MOTOR
        + PORTS
        + "class Flow(Part):\n    motor: Motor\n    verifier: Skill = Skill()\n"
        + "    bind(Motor.speed, motor.speed)\n"
        + "    shown: attribute[float] = Motor.speed\n\n"
        + USER
        + "    check = connect(User.out_code, Skill.reader)\n"
    )

    model = tmp_path / "model.py"
    model.write_text(source.replace("Literal, ", ""))

    # When Python runs it
    names = runpy.run_path(str(model))

    # Then there is no exception
    assert "Flow" in names
