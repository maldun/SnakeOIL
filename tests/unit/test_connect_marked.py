# SPDX-License-Identifier: MPL-2.0
"""A member with `subsets(...)` or `redefines(...)` named by a connection (F-4).

Both values are None when the model runs, so `main.speed` raises in Python
(REQ-SYN-073).
"""

import io
from pathlib import Path

import pytest

from snakeoil.translate import main

HEADER = (
    "from snakeoil import (\n"
    "    Many, Out, Part, Port, PortDef, attribute, bind, connect, redefines,\n"
    "    subsets,\n"
    ")\n\n\n"
    "class P(PortDef):\n    signal: Port[Out, float]\n\n\n"
    "class Motor(Part):\n    speed: attribute[float]\n    link: P\n\n\n"
    "class Gear(Part):\n    input: attribute[float]\n\n\n"
    "class Base(Part):\n    motor: Motor\n\n\n"
)
MARKS = ['subsets("motors")', "redefines(Base.motor)"]


def derived(mark: str, statement: str, extra: str = "") -> str:
    return (
        HEADER
        + "class Derived(Base):\n    motors: Many[Motor]\n"
        + f"    main: Motor = {mark}\n{extra}"
        + "    gear: Gear = Gear()\n"
        + f"    {statement}\n"
    )


def translate(folder: Path, source: str) -> tuple[int, list[str]]:
    """Exit code and problems of the translation of the model."""
    model = folder / "model.pyoil"
    model.write_text(source)
    err = io.StringIO()
    call = [str(model), "-o", str(folder / "model.sysml")]
    code = main(call, stdout=io.StringIO(), stderr=err)
    said = err.getvalue().splitlines()
    return code, [x for x in said if ": error: " in x or ": warning: " in x]


@pytest.mark.parametrize("mark", MARKS)
@pytest.mark.parametrize(
    "statement",
    [
        "bind(main.speed, gear.input)",
        "shown: attribute[float] = main.speed",
        "bind(main.speed, main.speed)",
        "check = connect(main.link, Motor.link)",
    ],
    ids=["bind", "declared value", "both ends", "connect"],
)
def test_a_marked_member_named_by_its_name_is_one_error(
    tmp_path: Path, mark: str, statement: str
) -> None:
    """The message says why and offers the class form, not a value (REQ-SYN-073).

    Example: `bind(main.speed, gear.input)` with `main: Motor = subsets("motors")`.
    """
    # Given a marked member / When a connection names it
    code, lines = translate(tmp_path, derived(mark, statement))

    # Then one error that keeps the mark
    assert code == 1
    (line,) = lines
    assert "main" in line
    assert "None" in line
    assert "Motor." in line
    assert "= Motor()" not in line


@pytest.mark.parametrize("mark", MARKS)
def test_the_class_form_stays_valid(tmp_path: Path, mark: str) -> None:
    """`Motor.speed` runs in Python and names the one motor.

    Example: `bind(Motor.speed, gear.input)`.
    """
    # Given a marked member / When the class form names it / Then it translates
    assert translate(tmp_path, derived(mark, "bind(Motor.speed, gear.input)")) == (
        0,
        [],
    )


@pytest.mark.parametrize("mark", MARKS)
def test_no_class_form_is_offered_when_it_is_ambiguous(
    tmp_path: Path, mark: str
) -> None:
    """With a second motor `Motor.speed` names no member.

    Example: `spare: Motor = Motor()` beside `main`.
    """
    # Given two motors
    source = derived(
        mark, "bind(main.speed, gear.input)", "    spare: Motor = Motor()\n"
    )

    # When the marked one is named / Then no hint to the class form
    code, lines = translate(tmp_path, source)
    assert code == 1
    (line,) = lines
    assert "Motor." not in line


@pytest.mark.req("REQ-SYN-073")
@pytest.mark.parametrize("mark", MARKS)
def test_no_class_form_is_offered_when_a_member_hides_the_class(
    tmp_path: Path, mark: str
) -> None:
    """With a member named `Motor`, `Motor.speed` means that member.

    Example: `Motor: Gear = Gear()` beside `main`.
    """
    # Given a member with the name of the class of the marked one
    source = derived(mark, "bind(main.speed, gear.input)", "    Motor: Gear = Gear()\n")

    # When the marked one is named
    code, lines = translate(tmp_path, source)

    # Then its error offers no class form
    assert code == 1
    (line,) = [x for x in lines if "None" in x]
    assert "main.speed" in line
    assert "Motor." not in line


@pytest.mark.parametrize("mark", MARKS)
def test_a_marked_member_no_connection_names_stays_valid(
    tmp_path: Path, mark: str
) -> None:
    """The mark alone is no fault.

    Example: a model with `main` and no `bind`.
    """
    assert translate(tmp_path, derived(mark, "more: attribute[float]")) == (0, [])
