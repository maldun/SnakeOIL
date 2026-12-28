# SPDX-License-Identifier: MPL-2.0
"""The faults of the ends of connections (T-69)."""

import io
from pathlib import Path

import pytest

from snakeoil.translate import main

HEADER = (
    "from snakeoil import (\n"
    "    Out, Part, Port, PortDef, attribute, bind, connect,\n"
    ")\n\n\n"
    "class P(PortDef):\n    signal: Port[Out, float]\n\n\n"
    "class Motor(Part):\n    speed: attribute[float]\n    plug: P\n\n\n"
    "class Drive(Part):\n"
)
MOTOR = "    motor: Motor = Motor()\n"


def translate(folder: Path, body: str) -> tuple[int, list[str]]:
    """Exit code and the messages of the translation of the class body."""
    model = folder / "model.pyoil"
    model.write_text(HEADER + body)
    err = io.StringIO()
    code = main([str(model)], stdout=io.StringIO(), stderr=err)
    return code, err.getvalue().splitlines()


def only_message(folder: Path, body: str) -> str:
    """The one error of a model that does not translate."""
    code, lines = translate(folder, body)
    assert code == 1
    (line,) = lines
    assert ": error: " in line
    return line


def test_an_own_typed_port_without_a_value_shows_it(tmp_path: Path) -> None:
    """The value to add is the call of the port definition (REQ-DGN-034).

    Example: `reader: P` shows `reader: P = P()`.
    """
    # Given an own port without a value / When bind names it
    message = only_message(
        tmp_path, "    reader: P\n" + MOTOR + "    bind(reader, motor.plug)\n"
    )

    # Then the value is shown
    assert "reader: P = P()" in message


def test_an_unknown_feature_is_reported_before_the_missing_value(
    tmp_path: Path,
) -> None:
    """One fault gives one message: the end that does not exist (REQ-DGN-031).

    Example: `motor.sped` on `motor: Motor`.
    """
    # Given a member without a value and an unknown feature
    body = "    motor: Motor\n    a: attribute[float]\n    b: attribute[float] = motor.sped\n"

    # When it is translated
    message = only_message(tmp_path, body)

    # Then only the unknown end is named
    assert "motor.sped" in message
    assert "Motor()" not in message


def test_the_class_form_needs_no_value(tmp_path: Path) -> None:
    """`Motor.speed` does not name the member by its name (REQ-DGN-033).

    Example: `bind(Motor.speed, ...)` with `motor: Motor`.
    """
    # Given a member without a value, named by its class
    body = "    motor: Motor\n    other: Motor = Motor()\n    shown: attribute[float] = Motor.speed\n"

    # When it is translated with one such member only
    code, lines = translate(tmp_path, body.replace("    other: Motor = Motor()\n", ""))

    # Then there is no message
    assert (code, lines) == (0, [])


def test_a_value_bound_to_an_own_port_names_both(tmp_path: Path) -> None:
    """An own port and a value of a member do not fit (REQ-DGN-038).

    Example: `bind(reader, motor.speed)`.
    """
    # Given an own port and a value / When bound
    body = "    reader: P = P()\n" + MOTOR + "    bind(reader, motor.speed)\n"
    message = only_message(tmp_path, body)

    # Then both ends are named
    assert "'reader'" in message
    assert "'motor.speed'" in message


@pytest.mark.parametrize(
    "statement",
    [
        "    x: attribute[float] = bind(motor.speed, motor.speed)\n",
        "    bind(motor.speed, second=motor.speed)\n",
        "\n    class Inside(Part):\n        bind(motor.speed)\n",
        "\n\nx = bind(1, 2)\n",
        "\n\nx: int = bind(1, 2)\n",
    ],
    ids=["annotated", "keyword", "nested", "top assigned", "top annotated"],
)
def test_every_malformed_bind_is_one_error_naming_it(
    tmp_path: Path, statement: str
) -> None:
    """Every other shape of `bind` is the same error (REQ-DGN-039).

    Example: a keyword end.
    """
    # Given a malformed bind / When translated / Then one error naming bind
    assert "bind" in only_message(tmp_path, MOTOR + statement)


@pytest.mark.parametrize(
    ("statement", "ends"),
    [
        ("bind(motor.speed, motor.speed)", ["'motor.speed'"]),
        ("bind(motor.speed, motor.plug)", ["'motor.speed'", "'motor.plug'"]),
    ],
    ids=["same end", "two features"],
)
def test_one_bind_through_one_member_without_a_value_is_one_message(
    tmp_path: Path, statement: str, ends: list[str]
) -> None:
    """Both ends lack the same value: one message names them (REQ-DGN-033).

    Example: `bind(motor.speed, motor.speed)` with `motor: Motor`.
    """
    # Given a member without a value behind both ends / When bound
    message = only_message(tmp_path, f"    motor: Motor\n    {statement}\n")

    # Then the value and every end are named once
    assert "motor: Motor = Motor()" in message
    assert [message.count(end) for end in ends] == [1] * len(ends)


def test_an_unknown_second_end_keeps_its_own_message(tmp_path: Path) -> None:
    """Only the same fault is merged (REQ-DGN-031, REQ-DGN-033).

    Example: `bind(motor.speed, motor.sped)` with `motor: Motor`.
    """
    # Given one known and one unknown end through the member / When translated
    code, lines = translate(
        tmp_path, "    motor: Motor\n    bind(motor.speed, motor.sped)\n"
    )

    # Then each fault has its message
    assert code == 1
    assert len(lines) == 2
