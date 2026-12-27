# SPDX-License-Identifier: MPL-2.0
"""Cases of A-88 that no scenario covers: places, shapes, limits and unit types."""

import io
from pathlib import Path

import pytest

from snakeoil.overlay.build import main as overlay
from tests.helpers.connect_models import clean, problems, translate

HEAD = (
    "from snakeoil import (\n"
    "    Expression, Part, assert_constraint, attribute, usage,\n"
    ")\n\n\n"
)
BOX = HEAD + "class Box(Part):\n    speed: attribute[float]\n"
FORMULA = "assert_constraint(lambda g: g.speed > 0.0)"


def errors(folder: Path, source: str) -> list[str]:
    """The error messages of a model that must be refused."""
    result = translate(folder, source)
    assert (result.code, result.text) == (1, None), result.err
    return [message for _, kind, message in problems(result.err) if kind == "error"]


PLACES = {
    "nested part class": BOX + f"\n    class Inner(Part):\n        {FORMULA}\n",
    "usage context": HEAD + "@usage\nclass Scene(Part):\n" + f"    {FORMULA}\n",
    "value of a top-level name": BOX + f"\n\nrule = {FORMULA}\n",
    "called decorator": BOX
    + "\n    @assert_constraint()\n"
    + "    def moves(self) -> bool:\n        return self.speed > 0.0\n",
}


@pytest.mark.req("REQ-DGN-049")
@pytest.mark.parametrize("case", sorted(PLACES))
def test_a_relation_is_not_left_out_elsewhere(tmp_path: Path, case: str) -> None:
    """Where a relation is not read, the run stops.

    Example: `assert_constraint` in a nested part class.
    """
    # Given a relation at such a place / When translated / Then it is an error
    assert errors(tmp_path, PLACES[case])


@pytest.mark.req("REQ-SYN-077")
def test_local_names_that_double_stop_at_the_limit(tmp_path: Path) -> None:
    """A written-out relation above the limit of parts is an error, not a long run.

    Example: forty local names, each the sum of the one before with itself.
    """
    # Given local names that double the expression forty times
    lines = ["a0 = self.speed + self.speed"]
    lines += [f"a{n} = a{n - 1} + a{n - 1}" for n in range(1, 40)]
    lines += ["assert a39 > 0.0", "return True"]
    body = "".join(f"        {line}\n" for line in lines)
    source = BOX + "\n    @assert_constraint\n    def big(self) -> bool:\n" + body

    # When translated / Then the limit stops it
    (message,) = errors(tmp_path, source)
    assert "big" in message


@pytest.mark.req("REQ-DGN-047")
def test_a_unit_type_is_told_as_its_base(tmp_path: Path) -> None:
    """A unit type over `str` is a text.

    Example: `class Label(str)` compared with a number.
    """
    # Given an attribute of a unit type over str compared with a number
    source = HEAD + "class Label(str):\n    pass\n\n\n"
    source += "class Box(Part):\n    name: attribute[Label]\n"
    source += "    assert_constraint(lambda g: g.name == 1.0)\n"

    # When translated / Then it is an error that says so
    (message,) = errors(tmp_path, source)
    assert "text" in message


@pytest.mark.req("REQ-SYN-076")
def test_a_relation_on_a_truth_value(tmp_path: Path) -> None:
    """A condition with `not` and `and` is written as it is.

    Example: `not g.open and g.speed > 0.0`.
    """
    # Given a truth value in a relation
    source = BOX + "    open: attribute[bool]\n"
    source += "    assert_constraint(lambda g: not g.open and g.speed > 0.0)\n"

    # When translated / Then it is written
    text = clean(tmp_path, source)
    assert "assert constraint { not open and speed > 0.0 }" in text


ALIASED = """from snakeoil import Part, attribute
from snakeoil import assert_constraint as holds


def make():
    class Box(Part):
        speed: attribute[float]
        holds(lambda g: g.speed > 0.0)

    globals()["Box"] = Box


make()
"""


@pytest.mark.req("REQ-DGN-050")
def test_the_overlay_knows_an_alias(tmp_path: Path) -> None:
    """Another name for `assert_constraint` does not get through.

    Example: `from snakeoil import assert_constraint as holds`.
    """
    # Given building code that uses the other name
    model = tmp_path / "m.pyoil"
    model.write_text(ALIASED)
    stderr = io.StringIO()

    # When the overlay runs / Then it stops and writes nothing
    assert overlay([str(model)], stderr=stderr) == 1, stderr.getvalue()
    assert not (tmp_path / "m.pure.pyoil").exists()
