# SPDX-License-Identifier: MPL-2.0
"""The minor findings F-28, F-29 and F-34 of the verifications of G-CONNECT.VALUE."""

import io
from pathlib import Path

import pytest

from snakeoil.overlay.build import main as overlay
from tests.helpers.connect_models import line_of, problems, translate

HEAD = (
    "from snakeoil import (\n"
    "    Expression, Out, Part, State, StateMachine, assert_constraint, attribute,\n"
    "    on_entry, port,\n"
    ")\n\n\n"
)
CALL = "assert_constraint(lambda g: g.speed > 0.0)"
BOX = HEAD + "class Box(Part):\n    speed: attribute[float]\n"

PLACES = {
    "port method": BOX
    + "\n    @port\n    def out(self) -> float:\n"
    + f"        return {CALL}\n",
    "helper function": BOX + f"\n\ndef help_me() -> None:\n    {CALL}\n",
    "async function": BOX
    + "\n\n@assert_constraint\nasync def holds() -> bool:\n    return True\n",
    "entry action": BOX
    + "\n\nclass Run(StateMachine):\n    subject = Box\n\n"
    + "    class On(State):\n        initial = True\n\n"
    + "        @on_entry\n        @staticmethod\n"
    + "        def start(b: Box) -> None:\n"
    + f"            {CALL}\n",
}
AT = {
    "port method": "return assert_constraint",
    "helper function": "def help_me",
    "async function": "async def holds",
    "entry action": "def start",
}


@pytest.mark.req("REQ-DGN-049")
@pytest.mark.parametrize("case", sorted(PLACES))
def test_another_place_is_an_error(tmp_path: Path, case: str) -> None:
    """F-29: a relation inside a method or a function is one error.

    Example: `return assert_constraint(...)` in a `@port` method.
    """
    # Given the relation at such a place / When translated
    result = translate(tmp_path, PLACES[case])

    # Then there is one error, and it says where a relation stands
    assert (result.code, result.text) == (1, None), result.err
    errors = [(n, m) for n, kind, m in problems(result.err) if kind == "error"]
    ((line, message),) = errors
    assert "part class" in message
    assert line <= line_of(PLACES[case], AT[case]) + 1


BUILT = """import snakeoil
from snakeoil import Part, attribute


class Motor(Part):
    speed: attribute[float]


def make():
    {setup}

    class Box(Part):
        motor: Motor
        {call}

    globals()["Box"] = Box


make()
"""

RENAMED = {
    "local name": (
        "from snakeoil import assert_constraint\n    ac = assert_constraint",
        "ac(lambda g: g.motor.speed > 0.0)",
    ),
    "renamed twice": (
        "first = snakeoil.assert_constraint\n    second = first",
        "second(lambda g: g.motor.speed > 0.0)",
    ),
    "local import": (
        "from snakeoil import assert_constraint as holds",
        "holds(lambda g: g.motor.speed > 0.0)",
    ),
    "local module": (
        "import snakeoil as so",
        "so.assert_constraint(lambda g: g.motor.speed > 0.0)",
    ),
    "vocabulary": (
        "from snakeoil import vocabulary",
        "vocabulary.assert_constraint(lambda g: g.motor.speed > 0.0)",
    ),
    "bind": ("join = snakeoil.bind", "join(Motor.speed, Motor.speed)"),
}


@pytest.mark.req("REQ-DGN-050")
@pytest.mark.parametrize("case", sorted(RENAMED))
def test_the_overlay_follows_another_name(tmp_path: Path, case: str) -> None:
    """F-28: a renaming inside building code does not get through.

    Example: `ac = assert_constraint` inside `make`.
    """
    # Given building code that calls the form under another name
    setup, call = RENAMED[case]
    model = tmp_path / "m.pyoil"
    model.write_text(BUILT.format(setup=setup, call=call))
    stderr = io.StringIO()

    # When the overlay runs
    code = overlay([str(model)], stderr=stderr)

    # Then it stops, says that the statement would be lost, and writes nothing
    assert code == 1, stderr.getvalue()
    assert "would be lost" in stderr.getvalue()
    assert not (tmp_path / "m.pure.pyoil").exists()


WRONG_END = {
    "relation": ("r = assert_constraint(lambda g: g.speed > 0.0)", "g.r", "relation"),
    "nested part": ("class Inner(Part):\n        pass", "g.Inner", "nested part"),
}


@pytest.mark.req("REQ-DGN-046")
@pytest.mark.parametrize("case", sorted(WRONG_END))
def test_a_path_names_what_it_found(tmp_path: Path, case: str) -> None:
    """F-34: a path to a relation or a nested part is not called a port.

    Example: `g.r` where `r` is a relation.
    """
    # Given a path to such a member
    member, path, kind = WRONG_END[case]
    source = BOX + f"    {member}\n"
    source += f"    total: attribute[float] = Expression(lambda g: {path})\n"

    # When translated
    result = translate(tmp_path, source)

    # Then the message names the kind of the member
    (message,) = [m for _, k, m in problems(result.err) if k == "error"]
    assert f"({kind})" in message
