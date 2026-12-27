# SPDX-License-Identifier: MPL-2.0
"""Cases of the connecting forms that no other check noticed (F-10 of Verify)."""

import io
from pathlib import Path

import pytest

from snakeoil.translate import main

HEADER = (
    "from snakeoil import (\n"
    "    Conjugate, Out, Part, Port, PortDef, attribute, bind,\n"
    ")\n\n\n"
)
PARTS = (
    "class Motor(Part):\n    speed: attribute[float]\n\n\n"
    "class Counter(Part):\n    speed: attribute[int]\n\n\n"
    "class P(PortDef):\n    signal: Port[Out, float]\n\n\n"
    "class Inner(Part):\n    pipe: P\n\n\n"
)


def translate(folder: Path, files: dict[str, str]) -> tuple[int, list[str], str]:
    """Exit code, problems and result of `main.pyoil` of the files."""
    for name, source in files.items():
        (folder / f"{name}.pyoil").write_text(HEADER + source)
    err = io.StringIO()
    target = folder / "main.sysml"
    call = [str(folder / "main.pyoil"), "-o", str(target)]
    code = main(call, stdout=io.StringIO(), stderr=err)
    said = err.getvalue().splitlines()
    problems = [x for x in said if ": error: " in x or ": warning: " in x]
    return code, problems, target.read_text() if target.exists() else ""


def box(members: str) -> str:
    return PARTS + "class Box(Part):\n" + members


def test_a_named_second_end_is_a_malformed_bind(tmp_path: Path) -> None:
    """`bind` takes two ends by place (REQ-DGN-039).

    Example: `bind(a.speed, second=b.speed)`.
    """
    # Given a keyword argument
    source = box(
        "    a: Motor = Motor()\n    b: Motor = Motor()\n"
        "    bind(a.speed, second=b.speed)\n"
    )

    # When translated / Then one error
    code, problems, _ = translate(tmp_path, {"main": source})
    assert code == 1
    (line,) = problems
    assert "bind must be" in line


@pytest.mark.parametrize("ends", ["a.speed, b.speed", "b.speed, a.speed"])
def test_a_float_and_an_int_fit_in_both_orders(tmp_path: Path, ends: str) -> None:
    """A binding needs one of the two types to fit the other (REQ-DGN-035).

    Example: `bind` of a `float` with an `int`.
    """
    # Given two values / When bound in either order / Then no message
    source = box(
        f"    a: Motor = Motor()\n    b: Counter = Counter()\n    bind({ends})\n"
    )

    assert translate(tmp_path, {"main": source})[:2] == (0, [])


def test_a_unit_type_reached_through_two_files_keeps_its_base(tmp_path: Path) -> None:
    """`main` imports a part whose general part is typed by a unit type of a third file.

    Example: `total: attribute[float] = gear.speed`, `speed` of the general `Motor`.
    """
    # Given a unit type two files below the model
    files = {
        "units": "class Speed(float):\n    pass\n",
        "motors": "from units import Speed\n\n\n"
        "class Motor(Part):\n    speed: attribute[Speed]\n",
        "gears": "from motors import Motor\n\n\nclass Gear(Motor):\n    pass\n",
        "main": "from gears import Gear\n\n\n"
        "class Box(Part):\n    gear: Gear = Gear()\n"
        "    total: attribute[float] = gear.speed\n",
    }

    # When translated / Then the value fits its base
    assert translate(tmp_path, files)[:2] == (0, [])


def test_a_member_named_like_a_class_goes_before_the_class(tmp_path: Path) -> None:
    """The name before the dot is first a member, as Python reads it.

    A part cannot also use the class of that name (the member would hide it), so the
    order shows only in the messages: the class reading would be ambiguous here.

    Example: `Counter: Motor` beside two members of the class `Counter`.
    """
    # Given a member with the name of a class that two other members have
    source = box(
        "    Counter: Motor = Motor()\n    one: Counter = Counter()\n"
        "    two: Counter = Counter()\n"
        "    total: attribute[float] = Counter.speed\n"
    )

    # When translated
    code, problems, _ = translate(tmp_path, {"main": source})

    # Then the only error is that the member hides the class
    assert code == 1
    (line,) = problems
    assert "hides 'Counter'" in line


def test_the_last_declaration_of_an_own_name_counts(tmp_path: Path) -> None:
    """A name declared twice is its last declaration, as in Python: no error of
    `bind` besides the one of the two names.

    Example: `p: attribute[float]`, then `p: P = P()` and `bind(p, inner.pipe)`.
    """
    # Given a name declared first as a value, then as a port
    source = box(
        "    p: attribute[float]\n    p: P = P()\n    inner: Inner = Inner()\n"
        "    bind(p, inner.pipe)\n"
    )

    # When translated
    code, problems, _ = translate(tmp_path, {"main": source})

    # Then the one error is that of the two names
    assert code == 1
    (line,) = problems
    assert "both become" in line
