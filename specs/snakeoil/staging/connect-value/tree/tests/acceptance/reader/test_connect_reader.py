"""Check of the ends named by a member in the structure reader (N-2.1, stage 1)."""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import Binding, StructureModel
from snakeoil.reader import read_source
from tests.helpers.connect_models import GEARBOX, HEADER, line_of

HEAD = HEADER.replace("connect,", "connect, Many, Ref,")
BIND = "bind(motor.speed, gearbox.input_speed)"
SPEED = "class Motor(Part):\n    speed: attribute[float]\n\n\n"
INHERITED = (
    "class Drive(Part):\n    speed: attribute[float]\n\n\nclass Motor(Drive): ...\n\n\n"
)
GEAR = "    gearbox: Gearbox = Gearbox()\n"
MOTOR_BEFORE = "    motor: Motor = Motor()\n" + GEAR + f"    {BIND}\n"
EXPECTED = (("motor", "speed"), ("gearbox", "input_speed"))


def model(body: str, motor: str = SPEED) -> str:
    return HEAD + motor + GEARBOX + "class Bound(Part):\n" + body


def read(source: str) -> tuple[StructureModel, Diagnostics]:
    diagnostics = Diagnostics()
    return read_source(source, "m.pyoil", diagnostics), diagnostics


def bindings(structure: StructureModel) -> list[Binding]:
    (part,) = [p for p in structure.parts if p.name == "Bound"]
    return [m for m in part.members if isinstance(m, Binding)]


@pytest.mark.req("REQ-SYN-067")
@pytest.mark.req("REQ-SRD-133")
@pytest.mark.parametrize("motor", [SPEED, INHERITED], ids=["own", "inherited"])
def test_tc_con_003_an_end_named_by_a_member_before_the_statement(motor: str) -> None:
    """TC-CON-003: a member declared before the bind gives an end with its name.

    Example: `speed` of `Motor`, also inherited from its general type.
    """
    # Given the member before the statement
    source = model(MOTOR_BEFORE, motor)

    # When it is read
    structure, diagnostics = read(source)

    # Then one binding with the member names, at the line of the statement
    assert diagnostics.problems == []
    (binding,) = bindings(structure)
    assert binding.ends == EXPECTED
    assert binding.line == line_of(source, BIND)


@pytest.mark.req("REQ-SYN-067")
@pytest.mark.req("REQ-SRD-133")
@pytest.mark.parametrize(
    "body",
    [
        GEAR + f"    {BIND}\n    motor: Motor = Motor()\n",
        "    motor: Ref[Motor]\n" + GEAR + f"    {BIND}\n",
        "    motor: Many[Motor]\n" + GEAR + f"    {BIND}\n",
    ],
    ids=["declared after", "Ref", "Many"],
)
def test_tc_con_003_an_end_that_is_no_end(body: str) -> None:
    """TC-CON-003: a later, a `Ref` and a `Many` member are not ends.

    Example: `motor: Ref[Motor]` and `bind(motor.speed, ...)`.
    """
    # Given the same model with the member in its place before the statement is read
    assert [b.ends for b in bindings(read(model(MOTOR_BEFORE))[0])] == [EXPECTED]

    # And the variant
    source = model(body)

    # When it is read
    _, diagnostics = read(source)

    # Then one error naming the end at the line of the statement
    ((line, kind, message),) = [
        (p.line, p.kind, p.message) for p in diagnostics.problems
    ]
    assert (line, kind) == (line_of(source, BIND), "error")
    assert "motor.speed" in message
