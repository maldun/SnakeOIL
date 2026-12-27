"""Checks of the related values in the translation (A-88, stage 1).

Expected lines are written from the SysML v2 forms, not copied from the writer
(TR-CON-012); each faulty model holds one fault (TR-CON-013).
"""

import io
import re
from pathlib import Path

import pytest

from snakeoil.overlay.build import main as overlay
from tests.acceptance.vocabulary.test_connect_python import check, run
from tests.helpers.connect_models import (
    clean,
    line_of,
    only_error,
    part_block,
    problems,
    translate,
)
from tests.helpers.relation_models import (
    BUILT,
    BUILT_CALLS,
    GEARED,
    GEARED_BLOCK,
    INHERITED,
    INHERITED_LINES,
    imports,
    one_formula,
    one_relation,
)


@pytest.mark.req("REQ-SYN-076")
@pytest.mark.req("REQ-SYN-077")
@pytest.mark.req("REQ-SYN-078")
@pytest.mark.req("REQ-SRD-135")
@pytest.mark.req("REQ-SRD-136")
@pytest.mark.req("REQ-SWR-070")
@pytest.mark.req("REQ-SWR-071")
def test_tc_con_031_relations_and_a_formula_are_written(tmp_path: Path) -> None:
    """TC-CON-031: the example of the amendment gives the four statements in order.

    Example: `total` is declared as `chassis + motor.speed`.
    """
    # Given the example
    # When it is translated
    text = clean(tmp_path, GEARED)

    # Then Geared holds these members, in the order of the model
    assert part_block(text, "Geared") == GEARED_BLOCK


@pytest.mark.req("REQ-LIB-043")
def test_tc_con_031_the_example_runs_and_passes_the_checkers(tmp_path: Path) -> None:
    """TC-CON-031: Python runs the model; ruff, mypy, pyright and ty report nothing.

    Example: `assert_constraint` over a method with `self` (TR-CON-014).
    """
    # Given the example as a file, without a suppression
    assert "noqa" not in GEARED
    assert "type: ignore" not in GEARED
    script = tmp_path / "geared.py"
    script.write_text(GEARED)

    # When Python runs it and the four checkers read it
    result = run(script)

    # Then there is no exception and no finding
    assert (result.returncode, result.stderr) == (0, "")
    assert check(tmp_path, script) == {}


@pytest.mark.req("REQ-SRD-137")
def test_tc_con_032_members_of_general_classes(tmp_path: Path) -> None:
    """TC-CON-032: a formula reads inherited members and the parts they are.

    Example: `a.engine.speed` with `engine` declared in the general class.
    """
    # Given a relation and a formula over inherited members
    # When the model is translated
    text = clean(tmp_path, INHERITED)

    # Then both are written in `A`, which specializes `G`
    lines = text.splitlines()
    block = lines[lines.index("    part def A :> G {") :]
    assert [line for line in block if line in INHERITED_LINES] == INHERITED_LINES


FAULTY_PATHS = {
    "unknown member": ("g.weight > 0.0", "weight"),
    "ends at a part": ("g.motor > 0.0", "motor"),
    "through a port": ("g.port.signal > 0.0", "port"),
}


@pytest.mark.req("REQ-DGN-046")
@pytest.mark.parametrize("case", sorted(FAULTY_PATHS))
def test_tc_con_033_a_wrong_member_in_a_formula(tmp_path: Path, case: str) -> None:
    """TC-CON-033: a path that does not end at an attribute is one error.

    Example: `g.weight`, which no class declares.
    """
    # Given the model without the fault, which translates, and the one with it
    clean(tmp_path / "good", one_relation("g.motor.speed > 0.0"))
    formula, name = FAULTY_PATHS[case]
    source = one_relation(formula)

    # When it is translated
    line = line_of(source, "assert_constraint(lambda g")
    message = only_error(tmp_path, source, line)

    # Then the message names the member
    assert re.search(rf"\b{name}\b", message), message


@pytest.mark.req("REQ-DGN-047")
def test_tc_con_034_a_text_compared_with_a_number(tmp_path: Path) -> None:
    """TC-CON-034: `label == speed` is one error naming both.

    Example: `g.label == g.speed` with `label: attribute[str]`.
    """
    # Given the comparison of a text with a number
    source = one_relation("g.label == g.speed")

    # When it is translated
    line = line_of(source, "assert_constraint(lambda g")
    message = only_error(tmp_path, source, line)

    # Then the message names both
    for name in ("label", "speed"):
        assert re.search(rf"\b{name}\b", message), message


@pytest.mark.req("REQ-DGN-047")
def test_tc_con_034_a_text_formula_for_a_number(tmp_path: Path) -> None:
    """TC-CON-034: a `float` declared from a text is one error naming both.

    Example: `total: attribute[float] = Expression(lambda g: g.label)`.
    """
    # Given a number declared from a text
    declaration = "total: attribute[float] = Expression(lambda g: g.label)"
    source = one_formula(declaration)

    # When it is translated
    message = only_error(tmp_path, source, line_of(source, declaration))

    # Then the message names both
    for name in ("total", "label"):
        assert re.search(rf"\b{name}\b", message), message


@pytest.mark.req("REQ-DGN-048")
def test_tc_con_035_a_value_from_itself(tmp_path: Path) -> None:
    """TC-CON-035: a formula that names its own attribute is one error.

    Example: `total` declared as `total + 1.0`.
    """
    # Given an attribute declared from another one, which translates, and from itself
    clean(
        tmp_path / "good",
        one_formula("total: attribute[float] = Expression(lambda g: g.speed + 1.0)"),
    )
    declaration = "total: attribute[float] = Expression(lambda g: g.total + 1.0)"
    source = one_formula(declaration)

    # When it is translated
    message = only_error(tmp_path, source, line_of(source, declaration))

    # Then the message names the attribute
    assert re.search(r"\btotal\b", message), message


BOX = "class Box(Part):\n    speed: attribute[float]\n"
WRONG_PLACES = {
    "at module level": (
        imports("Part, assert_constraint, attribute")
        + BOX
        + "\n\nassert_constraint(lambda g: g.speed > 0.0)\n",
        "assert_constraint(lambda g",
    ),
    "in a requirement": (
        imports("Part, assert_constraint, attribute, requirement")
        + BOX
        + '\n\n@requirement(id="R1")\n'
        + "def moves(b: Box) -> bool:\n"
        + "    return assert_constraint(lambda g: g.speed > 0.0)\n",
        "return assert_constraint",
    ),
    "two arguments": (
        imports("Part, assert_constraint, attribute")
        + BOX
        + "    assert_constraint(lambda g: g.speed > 0.0, 1)\n",
        "assert_constraint(lambda g",
    ),
    "no lambda": (
        imports("Part, assert_constraint, attribute")
        + BOX
        + "    assert_constraint(True)\n",
        "assert_constraint(True)",
    ),
    "Expression in bind": (
        imports("Expression, Part, attribute, bind")
        + BOX
        + "    other: attribute[float]\n"
        + "    bind(speed, Expression(lambda g: g.other))\n",
        "bind(speed, Expression",
    ),
}


@pytest.mark.req("REQ-DGN-049")
@pytest.mark.parametrize("case", sorted(WRONG_PLACES))
def test_tc_con_036_another_place_or_shape(tmp_path: Path, case: str) -> None:
    """TC-CON-036: each of the two names elsewhere is one error at its line.

    Example: `assert_constraint` at module level.
    """
    # Given a model with this fault
    source, at = WRONG_PLACES[case]

    # When it is translated
    result = translate(tmp_path, source)

    # Then there is one error at the line and no output
    assert result.code == 1, result.err
    assert result.text is None
    errors = [line for line, kind, _ in problems(result.err) if kind == "error"]
    assert errors == [line_of(source, at)]


@pytest.mark.req("REQ-DGN-050")
@pytest.mark.parametrize("name", sorted(BUILT_CALLS))
def test_tc_con_037_the_overlay_stops_at_both(tmp_path: Path, name: str) -> None:
    """TC-CON-037: building code that calls one of the two stops at that line.

    Example: a class built in a function with `assert_constraint`.
    """
    # Given building code with the call
    source = BUILT.format(call=BUILT_CALLS[name])
    model = tmp_path / "m.pyoil"
    model.write_text(source)
    stderr = io.StringIO()

    # When the overlay runs
    code = overlay([str(model)], stderr=stderr)

    # Then it stops, names the line and the call, and writes no file
    message = stderr.getvalue()
    assert code == 1, message
    assert not (tmp_path / "m.pure.pyoil").exists()
    assert f'm.pyoil", line {line_of(source, BUILT_CALLS[name])}\n' in message
    assert name in message
