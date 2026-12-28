"""Checks of formulas that make no sense and of a relation's docstring (A-89, stage 1).

Expected lines are written from the requirement texts and the SysML v2 forms
(TR-CON-012); each faulty model holds one fault, beside a model without it
(TR-CON-013).
"""

import re
from pathlib import Path

import pytest

from tests.helpers.connect_models import clean, line_of, problems, translate

HEAD = (
    "from snakeoil import Expression, Part, always, assert_constraint, attribute\n\n\n"
    "class Box(Part):\n"
    "    speed: attribute[float]\n"
    "    label: attribute[str]\n"
    "    open: attribute[bool]\n"
)


def relation(formula: str) -> str:
    """A box with one asserted relation."""
    return HEAD + f"    r = assert_constraint(lambda g: {formula})\n"


def declared(formula: str) -> str:
    """A box with one number declared from a formula."""
    return HEAD + f"    total: attribute[float] = Expression(lambda g: {formula})\n"


def method(*body: str) -> str:
    """A box with one relation in the longer form."""
    lines = "".join(f"        {line}\n" for line in body)
    return HEAD + "\n    @assert_constraint\n    def r(self) -> bool:\n" + lines


# the fault, the line it is reported at, and the same model without the fault
FAULTS = {
    "a number as relation": (
        relation("g.speed + 1.0"),
        "r = assert_constraint",
        relation("g.speed > 1.0"),
    ),
    "a text as relation": (
        relation("g.label"),
        "r = assert_constraint",
        relation("g.open"),
    ),
    "a text plus a number": (
        declared("g.label + g.speed"),
        "total: attribute",
        declared("g.speed + g.speed"),
    ),
    "a number as condition": (
        method("if self.speed:", "    assert self.open", "return True"),
        "def r(self)",
        method("if self.open:", "    assert self.open", "return True"),
    ),
    "branches of two kinds": (
        declared("g.speed if g.open else g.label"),
        "total: attribute",
        declared("g.speed if g.open else 1.0"),
    ),
    "always in a value": (
        declared("always(g.speed)"),
        "total: attribute",
        declared("g.speed"),
    ),
}


@pytest.mark.req("REQ-DGN-047")
@pytest.mark.parametrize("case", sorted(FAULTS))
def test_tc_con_039_kinds_that_do_not_fit(tmp_path: Path, case: str) -> None:
    """TC-CON-039: a formula whose kinds do not fit is one error at its line.

    Example: `assert_constraint(lambda g: g.speed + 1.0)` is no truth value.
    """
    # Given the model without the fault, which translates
    source, at, good = FAULTS[case]
    clean(tmp_path / "good", good)

    # When the model with the fault is translated
    result = translate(tmp_path, source)

    # Then there is one error at the line and no output
    assert result.code == 1, result.err
    assert result.text is None
    found = [(line, kind) for line, kind, _ in problems(result.err)]
    assert found == [(line_of(source, at), "error")]


DOCUMENTED = method('"""It moves."""', "return self.speed > 0.0")


@pytest.mark.req("REQ-SRD-080")
@pytest.mark.req("REQ-SWR-049")
def test_tc_con_040_the_docstring_of_a_relation(tmp_path: Path) -> None:
    """TC-CON-040: the docstring is the documentation inside the constraint.

    Example: `It moves.` on the method `r`.
    """
    # Given a relation with a docstring
    # When it is translated, without a message
    text = clean(tmp_path, DOCUMENTED)

    # Then the constraint holds the doc before its formula
    assert (
        "        assert constraint r {\n"
        "            doc /* It moves. */\n"
        "            speed > 0.0\n"
        "        }\n"
    ) in text


@pytest.mark.req("REQ-DGN-051")
def test_tc_dgn_051_a_relation_that_is_always_true(tmp_path: Path) -> None:
    """TC-DGN-051: a constantly true relation is one error.

    Example: `assert_constraint(lambda g: True)`.
    """
    # Given a relation that says nothing
    source = relation("True")

    # When it is translated
    result = translate(tmp_path, source)

    # Then there is one error at the line, naming it, and no output
    assert result.code == 1, result.err
    assert result.text is None
    ((line, kind, message),) = problems(result.err)
    assert (line, kind) == (line_of(source, "r = assert_constraint"), "error")
    assert re.search(r"\br\b", message), message


NEVER = {
    "lambda": (relation("False"), "r = assert_constraint"),
    "assert": (method("assert False", "return True"), "assert False"),
}


@pytest.mark.req("REQ-DGN-051")
@pytest.mark.parametrize("case", sorted(NEVER))
def test_tc_dgn_051_a_relation_that_never_holds(tmp_path: Path, case: str) -> None:
    """TC-DGN-051: a constantly false relation is written, with one warning.

    Example: `assert False` in the longer form.
    """
    # Given a relation that can never hold
    source, at = NEVER[case]

    # When it is translated
    result = translate(tmp_path, source)

    # Then it is written with one warning at that line, naming the relation
    assert result.code == 0, result.err
    assert result.text is not None
    ((line, kind, message),) = problems(result.err)
    assert (line, kind) == (line_of(source, at), "warning")
    assert re.search(r"\br\b", message), message
