# SPDX-License-Identifier: MPL-2.0
"""Checks of the requirement writer for the demand forms (N-3.2, stage 1)."""

import io
from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import (
    Compare,
    Cond,
    Condition,
    Const,
    Expr,
    Not,
    PartDef,
    RequirementDef,
    RequirementModel,
    RequirementValue,
    StructureModel,
)
from snakeoil.model import (
    Path as ModelPath,
)
from snakeoil.translate import main
from snakeoil.writer import write_structure

STRUCTURE = StructureModel("m", [], [PartDef("T", 1, [])])


def write(value_name: str) -> Diagnostics:
    """Write one requirement with the value `<value_name> = 1`."""
    requirement = RequirementDef(
        "R1",
        "C",
        None,
        "T",
        "t",
        Compare(">", ModelPath(["a"]), Const(0)),
        False,
        5,
        values=[RequirementValue(value_name, Const(1), 6)],
    )
    diagnostics = Diagnostics()
    write_structure(STRUCTURE, diagnostics, RequirementModel([requirement]))
    return diagnostics


@pytest.mark.req("REQ-RQW-024")
def test_tc_rqw_024_a_value_named_like_a_library_feature() -> None:
    """TC-RQW-024: a value may not have the name of an inherited library feature.

    Example: `portions = 1` is one error naming `portions`.
    """
    # Given a requirement with the value portions / When it is written
    diagnostics = write("portions")

    # Then one error names it
    (problem,) = diagnostics.problems
    assert (problem.kind, problem.name, problem.line) == ("error", "portions", 5)
    assert "library" in problem.message


@pytest.mark.req("REQ-RQW-024")
def test_tc_rqw_024_another_name_is_no_error() -> None:
    """TC-RQW-024: counter case.

    Example: `helpings = 1`.
    """
    # Given / When / Then
    assert write("helpings").problems == []


@pytest.mark.req("REQ-RQW-024")
def test_tc_rqw_024_nothing_is_written_after_the_error(tmp_path: Path) -> None:
    """TC-RQW-024: the translate command writes no result (TR-DEM-002).

    Example: exit code 1 and no output file.
    """
    # Given a model file with the value portions
    model, output = tmp_path / "m.pyoil", tmp_path / "out.sysml"
    model.write_text(
        "from snakeoil import Part, attribute, requirement\n\n\n"
        "class Clock(Part):\n    limit: attribute[float]\n\n\n"
        '@requirement(id="R1")\nclass Meal:\n    portions = 1\n\n'
        "    def constraint(self, c: Clock) -> bool:\n        return c.limit > 0.0\n"
    )

    # When it is translated
    stdout, stderr = io.StringIO(), io.StringIO()
    code = main([str(model), "-o", str(output)], stdout=stdout, stderr=stderr)

    # Then there is an error naming portions and no result
    assert code == 1
    assert "[portions]" in stderr.getvalue()
    assert (output.exists(), stdout.getvalue()) == (False, "")


def block_lines(condition: Condition) -> list[str]:
    """The lines written for a requirement with this one condition."""
    requirement = RequirementDef(
        "R1", "C", None, "T", "t", None, False, 5, conditions=[condition]
    )
    text = write_structure(STRUCTURE, Diagnostics(), RequirementModel([requirement]))
    lines = text.splitlines()
    start = lines.index("        require constraint {")
    return lines[start - 1 : start + 3]


@pytest.mark.req("REQ-RQW-017")
def test_tc_rqt_006_a_condition_marked_always_has_the_comment() -> None:
    """TC-RQT-006: `// always` stands above the block of a condition marked always.

    Example: a condition `a` marked always.
    """
    # Given a condition marked always / When it is written
    lines = block_lines(Condition(ModelPath(["a"]), True, 6))

    # Then the comment is directly above its block
    assert lines == [
        "        // always",
        "        require constraint {",
        "            t.a",
        "        }",
    ]


@pytest.mark.req("REQ-RQW-019")
def test_tc_rqt_007_a_conditional_as_an_operand_has_parentheses() -> None:
    """TC-RQT-007: a conditional inside another operator is in parentheses.

    Example: `not (if a ? b else c)`.
    """
    # Given a conditional under `not`
    conditional: Expr = Cond(ModelPath(["a"]), ModelPath(["b"]), ModelPath(["c"]))

    # When it is written
    lines = block_lines(Condition(Not(conditional), False, 6))

    # Then the conditional keeps its parentheses
    assert lines[2] == "            not (if t.a ? t.b else t.c)"
