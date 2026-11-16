"""Checks of the requirement writer through write_structure (N-3, N-3.2, stage 1).

Expected SysML lines are exact strings (TR-SL2-003). The golden file was accepted by
the real pilot (TR-SL2-004).
"""

from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import (
    BinOp,
    BoolOp,
    Compare,
    Const,
    Expr,
    Implies,
    Neg,
    Not,
    PartDef,
    RequirementDef,
    RequirementModel,
    StructureModel,
)
from snakeoil.model import (
    Path as P,
)
from snakeoil.writer import write_structure
from tests.helpers.mocks.if_006_requirement_model import example_requirements
from tests.helpers.mocks.thermostat_model import thermostat_structure

GOLDEN = Path(__file__).resolve().parents[2] / "helpers" / "golden" / "thermostat.sysml"
STRUCTURE = StructureModel("m", [], [PartDef("T", 1, [])])
a, b, c = P(["a"]), P(["b"]), P(["c"])


def req(
    constraint: Expr | None = None,
    *,
    always: bool = False,
    prose: str | None = None,
    id: str = "R1",
    name: str = "C",
    parameter: str = "t",
    line: int = 5,
) -> RequirementDef:
    return RequirementDef(id, name, prose, "T", parameter, constraint, always, line)


def write(*requirements: RequirementDef) -> tuple[list[str], Diagnostics]:
    diagnostics = Diagnostics()
    text = write_structure(STRUCTURE, diagnostics, RequirementModel(list(requirements)))
    return text.splitlines(), diagnostics


def expression(tree: Expr) -> str:
    """The single expression line inside the constraint block."""
    lines, _ = write(req(tree))
    start = lines.index("        require constraint {")
    assert lines[start + 2] == "        }"
    return lines[start + 1].strip()


@pytest.mark.req("REQ-WRT-004")
def test_tc_wrt_004_example_requirements_follow_the_parts_and_equal_the_golden_file() -> (
    None
):
    """TC-WRT-004: structure and requirements of the example equal the golden file.

    Example: three requirement definitions after the part definitions.
    """
    # Given the structure and the requirement model of the example (stand-ins)
    # When write_structure is run with both
    text = write_structure(
        thermostat_structure(), Diagnostics(), example_requirements()
    )

    # Then the text equals the golden file byte for byte
    assert text.encode() == GOLDEN.read_bytes()


@pytest.mark.req("REQ-WRT-005")
def test_tc_wrt_005_every_requirement_with_prose_gives_one_warning() -> None:
    """TC-WRT-005: the example gives two warnings, one per requirement with prose.

    Example: REQ-T-003 has no prose and gets none.
    """
    # Given the example requirements
    diagnostics = Diagnostics()

    # When they are written
    write_structure(thermostat_structure(), diagnostics, example_requirements())

    # Then there is one warning for each of REQ-T-001 and REQ-T-002
    assert [(p.kind, p.name) for p in diagnostics.problems] == [
        ("warning", "REQ-T-001"),
        ("warning", "REQ-T-002"),
    ]


@pytest.mark.req("REQ-RQW-001")
def test_tc_rqw_001_requirement_definition_has_id_and_class_name() -> None:
    """TC-RQW-001: `requirement def <'REQ-T-001'> TargetBelowLimit {` and its closing brace.

    Example: the id in angle brackets, the class name quoted only if needed.
    """
    # Given one requirement and one named like a keyword
    # When they are written
    lines, _ = write(
        req(a, id="REQ-T-001", name="TargetBelowLimit"), req(a, id="R2", name="state")
    )

    # Then the definition lines are as expected
    assert "    requirement def <'REQ-T-001'> TargetBelowLimit {" in lines
    assert "    requirement def <'R2'> 'state' {" in lines


@pytest.mark.req("REQ-RQW-002")
def test_tc_rqw_002_subject_is_typed_by_the_subject_part() -> None:
    """TC-RQW-002: `subject t : T;` with the name of the constraint parameter.

    Example: parameter x gives `subject x : T;`.
    """
    # Given requirements with parameters t and x
    # When they are written
    lines, _ = write(req(a), req(a, parameter="x", id="R2", name="D"))

    # Then each has its subject line
    assert "        subject t : T;" in lines
    assert "        subject x : T;" in lines


@pytest.mark.req("REQ-RQW-003")
def test_tc_rqw_003_constraint_is_a_require_constraint_block() -> None:
    """TC-RQW-003: the block has the expression on its own line, nothing else.

    Example: `require constraint {` / expression / `}`.
    """
    # Given a requirement
    # When it is written
    lines, _ = write(req(Compare(">", a, Const(0))))

    # Then the three block lines follow the subject line
    start = lines.index("        subject t : T;")
    assert lines[start + 1 : start + 4] == [
        "        require constraint {",
        "            t.a > 0",
        "        }",
    ]


@pytest.mark.req("REQ-RQW-004")
def test_tc_rqw_004_always_gets_a_marker_comment_above_the_block() -> None:
    """TC-RQW-004: `// always` above the block, the expression without always.

    Example: always(t.a > 0) gives the marker and `t.a > 0`.
    """
    # Given a requirement with always set and one without
    # When they are written
    lines, _ = write(
        req(Compare(">", a, Const(0)), always=True), req(a, id="R2", name="D")
    )

    # Then the marker is directly above the block of the first only
    first = lines.index("        require constraint {")
    assert lines[first - 1] == "        // always"
    assert lines[first + 1] == "            t.a > 0"
    assert lines.count("        // always") == 1


@pytest.mark.req("REQ-RQW-005")
def test_tc_rqw_005_definitions_come_after_the_parts_in_source_order() -> None:
    """TC-RQW-005: requirements after the last part, in order, one blank line between.

    Example: two requirements with an empty line between them.
    """
    # Given two requirements
    # When they are written
    lines, _ = write(req(a, id="R1", name="First"), req(b, id="R2", name="Second"))

    # Then both come after the part definition, in order, separated by one blank line
    part = lines.index("    part def T {")
    first = lines.index("    requirement def <'R1'> First {")
    second = lines.index("    requirement def <'R2'> Second {")
    assert part < first < second
    assert lines[second - 2] == "    }" and lines[second - 1] == ""
    assert lines[-1] == "}"


@pytest.mark.req("REQ-RQW-006")
@pytest.mark.parametrize("op", ["<", "<=", "==", "!=", ">=", ">"])
def test_tc_rqw_006_comparisons_and_logic_words(op: str) -> None:
    """TC-RQW-006: comparisons as in the source; and, or, not as words.

    Example: `t.a != t.b`, `not t.a`.
    """
    # Given a comparison with each operator
    # When it is written
    # Then it reads as in the source
    assert expression(Compare(op, a, b)) == f"t.a {op} t.b"
    # And the logic words are written
    assert expression(BoolOp("and", [a, b, c])) == "t.a and t.b and t.c"
    assert expression(BoolOp("or", [a, b])) == "t.a or t.b"
    assert expression(Not(a)) == "not t.a"


@pytest.mark.req("REQ-RQW-007")
def test_tc_rqw_007_arithmetic_and_negation() -> None:
    """TC-RQW-007: + - * / and negation as in the source.

    Example: `t.a * t.b`, `-t.a`.
    """
    # Given each operation
    # When they are written
    # Then they read as in the source
    assert [expression(BinOp(op, a, b)) for op in "+-*/"] == [
        "t.a + t.b",
        "t.a - t.b",
        "t.a * t.b",
        "t.a / t.b",
    ]
    assert expression(Neg(a)) == "-t.a"


@pytest.mark.req("REQ-RQW-008")
def test_tc_rqw_008_literals() -> None:
    """TC-RQW-008: numbers as written, bool as true/false, str in double quotes.

    Example: the string a"b is written "a\\"b".
    """
    # Given constants of each kind
    # When they are written
    # Then they read as expected
    cases = [
        (Const(0.5), "0.5"),
        (Const(3), "3"),
        (Const(-1.5), "-1.5"),
        (Const(True), "true"),
        (Const(False), "false"),
        (Const("x"), '"x"'),
        (Const('a"b'), '"a\\"b"'),
    ]
    for constant, text in cases:
        assert expression(Compare("==", a, constant)) == f"t.a == {text}"


@pytest.mark.req("REQ-RQW-009")
def test_tc_rqw_009_implication_reads_a_implies_b() -> None:
    """TC-RQW-009: the implication of b by a is `a implies b`.

    Example: `t.a > 1 implies t.b < 2`.
    """
    # Given an implication of two comparisons
    tree = Implies(Compare(">", a, Const(1)), Compare("<", b, Const(2)))

    # When it is written
    # Then no parentheses are needed
    assert expression(tree) == "t.a > 1 implies t.b < 2"


@pytest.mark.req("REQ-RQW-010")
@pytest.mark.parametrize(
    ("tree", "text"),
    [
        (BoolOp("or", [BoolOp("and", [a, b]), c]), "t.a and t.b or t.c"),
        (BoolOp("and", [BoolOp("or", [a, b]), c]), "(t.a or t.b) and t.c"),
        (BoolOp("and", [a, BoolOp("and", [b, c])]), "t.a and (t.b and t.c)"),
        (Not(BoolOp("and", [a, b])), "not (t.a and t.b)"),
        (Not(Compare("==", a, b)), "not (t.a == t.b)"),
        (Not(a), "not t.a"),
        (BinOp("*", BinOp("+", a, b), c), "(t.a + t.b) * t.c"),
        (BinOp("+", a, BinOp("*", b, c)), "t.a + t.b * t.c"),
        (BinOp("-", a, BinOp("-", b, c)), "t.a - (t.b - t.c)"),
        (BinOp("-", BinOp("-", a, b), c), "t.a - t.b - t.c"),
        (Neg(BinOp("+", a, b)), "-(t.a + t.b)"),
        (
            BoolOp("and", [Compare("==", a, b), Compare("<", c, Const(1))]),
            "t.a == t.b and t.c < 1",
        ),
        (Compare("<", BinOp("+", a, b), c), "t.a + t.b < t.c"),
        (Implies(BoolOp("or", [a, b]), c), "t.a or t.b implies t.c"),
        (Implies(Implies(a, b), c), "(t.a implies t.b) implies t.c"),
        (Implies(a, Implies(b, c)), "t.a implies (t.b implies t.c)"),
    ],
)
def test_tc_rqw_010_parentheses_only_where_the_meaning_needs_them(
    tree: Expr, text: str
) -> None:
    """TC-RQW-010: parentheses by binding strength; not and negation parenthesize operations.

    Example: `(t.a or t.b) and t.c` but `t.a and t.b or t.c`.
    """
    # Given an expression tree
    # When it is written
    # Then the text has parentheses exactly where the rule asks for them
    assert expression(tree) == text


@pytest.mark.req("REQ-RQW-011")
def test_tc_rqw_011_paths_are_the_parameter_and_camel_case_members() -> None:
    """TC-RQW-011: `t.maxSafe`, `t.sensor.limitX`.

    Example: max_safe becomes maxSafe.
    """
    # Given paths with underscores
    # When they are written
    # Then the members are in lower camel case, separated by dots
    assert expression(P(["max_safe"])) == "t.maxSafe"
    assert expression(P(["sensor", "limit_x"])) == "t.sensor.limitX"


@pytest.mark.req("REQ-RQW-012")
def test_tc_rqw_012_prose_is_a_doc_comment_on_one_line() -> None:
    """TC-RQW-012: the prose becomes `doc /* ... */`; lines are joined; `*/` cannot end it.

    Example: "First line.\\n\\nMore text." gives `doc /* First line. More text. */`.
    """
    # Given a requirement with two-paragraph prose and one with a comment end in it
    # When they are written
    lines, _ = write(
        req(a, prose="First line.\n\nMore text."),
        req(a, prose="ends */ here", id="R2", name="D"),
    )

    # Then the doc lines are on one line each, the comment end is broken
    assert "        doc /* First line. More text. */" in lines
    assert "        doc /* ends * / here */" in lines
    assert not any("*/ here" in line for line in lines)


@pytest.mark.req("REQ-RQW-013")
def test_tc_rqw_013_prose_gives_a_warning_naming_the_id() -> None:
    """TC-RQW-013: one warning per requirement with prose; none without.

    Example: warning name REQ-T-001, message says the prose is not verified.
    """
    # Given one requirement with prose and one without
    # When they are written
    _, diagnostics = write(
        req(a, prose="p", id="REQ-T-001"), req(a, id="REQ-T-002", name="D")
    )

    # Then exactly one warning names REQ-T-001 and says the prose is not verified
    (problem,) = diagnostics.problems
    assert (problem.kind, problem.name) == ("warning", "REQ-T-001")
    assert "not verified" in problem.message
