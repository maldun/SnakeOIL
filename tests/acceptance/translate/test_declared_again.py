# SPDX-License-Identifier: MPL-2.0
"""A member declared again, through the translate command (A-92, stage 1).

Expected lines, messages and exit codes are written by hand from the requirement texts
(TR-DEM-001). Problems are asserted by kind, line, name and effect (TR-DEM-002); a
warning is counted (TR-CON-009). Each model is written into a folder of its own.
"""

import re
from pathlib import Path

import pytest

from tests.helpers import redeclared_models as models
from tests.helpers.connect_models import (
    clean,
    line_of,
    only_error,
    part_block,
    problems,
    translate,
)


def names_all(message: str, *names: str) -> None:
    """Every name stands in the message as a word of its own."""
    for name in names:
        assert re.search(rf"\b{name}\b", message), (name, message)


@pytest.mark.req("REQ-STR-048")
def test_tc_str_048_a_member_declared_again_is_a_redefinition(tmp_path: Path) -> None:
    """TC-STR-048: attribute, part and port of `L(G)` replace those of `G`.

    Example: `attribute :>> power : Integer default = 40;`.
    """
    # Given a general part and a derived one that declares all three again
    # When it is translated
    text = clean(tmp_path, models.FITTING)

    # Then the three members of the derived part are redefinitions
    block = part_block(text, "L :> G")
    for line in models.FITTING_LINES:
        assert line in block, text


@pytest.mark.req("REQ-STR-049")
def test_tc_str_049_a_name_of_two_general_types_replaces_both(tmp_path: Path) -> None:
    """TC-STR-049: `m` of `A` and of `B`, declared again in `L(A, B)`.

    Example: `attribute :>> A::m, B::m : Real default = 3.0;`.
    """
    # Given two classes with `m` and a class of both that declares it again
    # When it is translated
    text = clean(tmp_path, models.TWO)

    # Then one member redefines both
    assert models.TWO_LINE in part_block(text, "L :> A, B"), text


@pytest.mark.req("REQ-STR-050")
def test_tc_str_050_a_plain_value_is_a_default(tmp_path: Path) -> None:
    """TC-STR-050: the number is a default, the bound end is not.

    Example: `attribute power : Integer default = 60;`.
    """
    # Given a class with a number and a bound end, and a subclass in a second file
    (tmp_path / "base.pyoil").write_text(models.BASE_FILE)

    # When each file is translated
    base = translate(tmp_path, models.BASE_FILE, "base")
    sub = translate(tmp_path, models.SUB_FILE, "sub")

    # Then the number is written `default =`, the bound end `=`
    # (the second run writes both files and names them: `wrote ...`, no problem line)
    assert (base.code, base.err, sub.code) == (0, "", 0), sub.err
    assert all(line.startswith("wrote ") for line in sub.err.splitlines()), sub.err
    assert base.text is not None and sub.text is not None
    assert "attribute power : Integer default = 60;" in base.text
    assert "attribute shown : Real = motor.speed;" in base.text
    assert "attribute :>> power : Integer default = 100;" in sub.text


@pytest.mark.req("REQ-DGN-052")
def test_tc_dgn_052_a_replacement_of_another_kind(tmp_path: Path) -> None:
    """TC-DGN-052: an attribute declared again as a port.

    Example: `x: attribute[float]` in `G`, `x: P` in `L(G)`.
    """
    # Given the model; When it is translated
    source = models.OTHER_KIND
    message = only_error(tmp_path, source, line_of(source, "x: P"))

    # Then the one error names the class, the member and the general class
    names_all(message, "L", "x", "G")


@pytest.mark.req("REQ-DGN-053")
@pytest.mark.parametrize(
    ("general", "special", "old", "new"),
    [case[1:] for case in models.MISFITS],
    ids=[case[0] for case in models.MISFITS],
)
def test_tc_dgn_053_a_type_that_does_not_fit(
    tmp_path: Path, general: str, special: str, old: str, new: str
) -> None:
    """TC-DGN-053: a part, a value and a port of a type that is not derived.

    Example: `x: Engine` in `G`, `x: Banana` in `L(G)`.
    """
    # Given the model; When it is translated
    source = models.pair(general, special)
    message = only_error(tmp_path, source, line_of(source, f"    {special}\n"))

    # Then the one error names the member and both types
    names_all(message, "x", old, new)


@pytest.mark.req("REQ-DGN-053")
def test_tc_dgn_053_int_fits_float(tmp_path: Path) -> None:
    """TC-DGN-053, fourth model: a `float` declared `int` is translated.

    Example: `attribute :>> x : Integer;`.
    """
    # Given the model; When it is translated
    text = clean(tmp_path, models.FITTING_INT)

    # Then no message, and the member is a redefinition
    assert "        attribute :>> x : Integer;" in part_block(text, "L :> G"), text


@pytest.mark.req("REQ-DGN-054")
@pytest.mark.parametrize(
    "source", [models.BOUND, models.FORMULA], ids=["bound", "formula"]
)
def test_tc_dgn_054_a_formula_cannot_be_replaced(tmp_path: Path, source: str) -> None:
    """TC-DGN-054: a bound end and a formula declared again.

    Example: `x = motor.speed` in `G`, `x = 1.0` in `L(G)`.
    """
    # Given the model; When it is translated
    message = only_error(tmp_path, source, line_of(source, "x: attribute[float] = 1.0"))

    # Then the one error names the member and the general class
    names_all(message, "x", "G")


@pytest.mark.req("REQ-DGN-055")
def test_tc_dgn_055_two_relations_of_one_name(tmp_path: Path) -> None:
    """TC-DGN-055: both relations are written, with one warning.

    Example: `positive` in `G` and again in `L(G)`.
    """
    # Given the model; When it is translated
    result = translate(tmp_path, models.RELATIONS)

    # Then exit code 0 and both relations are in the text
    assert result.code == 0, result.err
    assert result.text is not None
    assert "assert constraint positive { x > 0.0 }" in result.text
    assert "assert constraint positive { x > 1.0 }" in result.text

    # And exactly one warning, at the line of the second, naming it
    line = line_of(models.RELATIONS, "g.x > 1.0")
    ((found, kind, message),) = problems(result.err)
    assert (found, kind) == (line, "warning"), message
    names_all(message, "positive")
