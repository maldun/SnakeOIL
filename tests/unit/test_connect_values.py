# SPDX-License-Identifier: MPL-2.0
"""Values on members and the placeholder of a part value (G-CONNECT.VALUE, T-64)."""

import io
from pathlib import Path

import pytest

from snakeoil import Part, attribute
from snakeoil.translate import main

HEADER = "from snakeoil import Part, Port, PortDef, Out, Ref, Many, attribute, bind\n\n"
MOTOR = "class Motor(Part):\n    speed: attribute[float]\n\n\n"


def errors(tmp_path: Path, body: str) -> tuple[int, str]:
    """Exit code and standard error of the translation of the model."""
    model = tmp_path / "model.pyoil"
    model.write_text(HEADER + MOTOR + body)
    err = io.StringIO()
    code = main([str(model)], stdout=io.StringIO(), stderr=err)
    return code, err.getvalue()


@pytest.mark.parametrize(
    "member",
    ["m: Ref[Motor] = Motor()", "m: Many[Motor] = Motor()", "m: Motor = Motor(x=1)"],
    ids=["reference", "multiplicity", "keyword"],
)
def test_only_the_plain_call_on_a_part_member_is_a_value(
    tmp_path: Path, member: str
) -> None:
    """A value that would be dropped stays an error.

    Example: `m: Ref[Motor] = Motor()`.
    """
    # Given the member / When translated / Then an error names it
    code, err = errors(tmp_path, f"class Drive(Part):\n    {member}\n")
    assert code == 1
    assert "'m'" in err


@pytest.mark.parametrize("name", ["bind", "Bind"])
def test_a_member_named_bind_is_still_a_member(tmp_path: Path, name: str) -> None:
    """A member may be named like the function; the name is quoted as a keyword.

    Example: `bind: Motor` in a model that imports `bind`.
    """
    # Given the member / When translated / Then there is no message
    code, err = errors(tmp_path, f"class Drive(Part):\n    {name}: Motor = Motor()\n")
    assert (code, err) == (0, "")


def test_a_member_of_a_general_class_gives_a_placeholder() -> None:
    """Inherited annotations count, a default value is returned as itself.

    Example: `Electric().speed` with `speed` annotated in `Base`.
    """

    # Given a part that inherits its members
    class Base(Part):
        speed: attribute[float]
        limit: attribute[float] = 2.0

    class Electric(Base):
        pass

    motor = Electric()

    # When a member is asked for
    placeholder: object = motor.speed

    # Then the placeholder keeps instance and name, and the default stays
    assert (vars(placeholder)["instance"], vars(placeholder)["name"]) == (
        motor,
        "speed",
    )
    assert motor.limit == 2.0
