# SPDX-License-Identifier: MPL-2.0
"""Findings of the fifth verification of G-CONNECT.VALUE (F-35, F-37, F-38)."""

from pathlib import Path

import pytest

from tests.helpers.connect_models import line_of, problems, translate

HEAD = (
    "from snakeoil import Expression, Part, assert_constraint, attribute, implies\n\n\n"
    "class Box(Part):\n"
    "    speed: attribute[float]\n"
    "    label: attribute[str]\n"
    "    open: attribute[bool]\n"
)


def relation(formula: str) -> str:
    """A box with one asserted relation."""
    return HEAD + f"    r = assert_constraint(lambda g: {formula})\n"


def method(*body: str) -> str:
    """A box with one relation in the longer form."""
    lines = "".join(f"        {line}\n" for line in body)
    return HEAD + "\n    @assert_constraint\n    def r(self) -> bool:\n" + lines


CAN_HOLD = {
    "implies": relation("implies(g.open, False)"),
    "branch": relation("False if g.open else g.speed > 1.0"),
    "guarded assert": method("if self.open:", "    assert False", "return True"),
    "or": relation("g.open or False"),
    "a declared value": HEAD
    + "    on: attribute[bool] = Expression(lambda g: False)\n",
}


@pytest.mark.req("REQ-DGN-051")
@pytest.mark.parametrize("case", sorted(CAN_HOLD))
def test_a_relation_that_can_hold_gets_no_warning(tmp_path: Path, case: str) -> None:
    """F-35: only what is false in every case can never hold.

    Example: `implies(g.open, False)` holds when not open.
    """
    # Given such a model / When translated / Then there is no message
    result = translate(tmp_path, CAN_HOLD[case])
    assert (result.code, result.err) == (0, "")


NEVER = {
    "and": (relation("g.open and False"), "r = assert_constraint"),
    "both branches": (relation("False if g.open else False"), "r = assert"),
    "return": (method("return False"), "return False"),
    "second assert": (
        method("assert self.open", "assert False", "return True"),
        "assert False",
    ),
    "after a guarded one": (
        method(
            "if self.open:", "    assert False", "assert 1 > 2 and False", "return True"
        ),
        "assert 1 > 2 and False",
    ),
}


@pytest.mark.req("REQ-DGN-051")
@pytest.mark.parametrize("case", sorted(NEVER))
def test_a_relation_that_never_holds_warns_once(tmp_path: Path, case: str) -> None:
    """F-35: what is false in every case still warns, at the line that says so.

    Example: `g.open and False`.
    """
    # Given such a model
    source, at = NEVER[case]

    # When translated
    result = translate(tmp_path, source)

    # Then there is one warning at the line
    found = [(line, kind) for line, kind, _ in problems(result.err)]
    assert (result.code, found) == (0, [(line_of(source, at), "warning")])


REFUSED = {
    "condition of a value": HEAD
    + "    total: attribute[float] = Expression(lambda g: 1.0 if g.speed else 2.0)\n",
    "minus a text": relation("-g.label > 0.0"),
    "minus a truth value": relation("-g.open > 0.0"),
    "a conditional number": relation("g.speed if g.open else 1.0"),
    "true and true": relation("True and True"),
}


@pytest.mark.req("REQ-DGN-047")
@pytest.mark.parametrize("case", sorted(REFUSED))
def test_a_formula_of_a_wrong_kind_is_refused(tmp_path: Path, case: str) -> None:
    """F-37: the planted faults that no test found.

    Example: the condition of `a if c else b` is a number.
    """
    # Given such a model / When translated / Then it is refused
    result = translate(tmp_path, REFUSED[case])
    assert (result.code, result.text) == (1, None), result.err


@pytest.mark.req("REQ-SWR-067")
def test_a_refused_name_used_twice_is_reported_once(tmp_path: Path) -> None:
    """F-38: one error for one name in one relation.

    Example: `g.result > 0.0 and g.result < 9.0`.
    """
    # Given a refused name used twice
    source = "from snakeoil import Part, assert_constraint, attribute\n\n\n"
    source += "class Box(Part):\n    result: attribute[float]\n"
    source += "    assert_constraint(lambda g: g.result > 0.0 and g.result < 9.0)\n"

    # When translated
    result = translate(tmp_path, source)

    # Then there is one error
    assert [kind for _, kind, _ in problems(result.err)] == ["error"]
