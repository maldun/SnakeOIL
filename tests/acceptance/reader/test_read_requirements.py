"""Checks of the requirement reader (N-2, N-2.2, stage 1).

Sources are small complete files; the line numbers were counted by hand (TR-SL2-002).
The shared header has 18 lines; a requirement class starts at line 22 (decorator 21),
`subject = T` is line 23 and a one-line constraint is line 24.
"""

import inspect
from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import (
    BinOp,
    BoolOp,
    Compare,
    Const,
    Implies,
    Neg,
    Not,
    RequirementModel,
)
from snakeoil.model import (
    Path as ModelPath,
)
from snakeoil.reader import read_model, read_requirements, read_source

ROOT = Path(__file__).resolve().parents[3]
EXAMPLE = ROOT / "examples" / "thermostat.pyoil"

HEADER = (
    "from snakeoil import Part, Port, In, attribute, requirement, implies, always\n\n\n"  # 1-3
    "class Heater(Part):\n    power: Port[In, bool]\n\n\n"  # 4-7
    "class Sensor(Part):\n    limit: attribute[float]\n\n\n"  # 8-11
    "class T(Part):\n    sensor: Sensor\n    heater: Heater\n"  # 12-14
    "    target: attribute[float]\n    count: attribute[int]\n"  # 15-16
    "    label: attribute[str]\n    on: attribute[bool]\n"  # 17-18
    "\n\n"  # 19-20
)


def read(
    body: str, *, left_out: tuple[tuple[str, int], ...] = ()
) -> tuple[RequirementModel, Diagnostics]:
    """Read HEADER + body: first the structure, then the requirements.

    `left_out` names the unmarked functions of the body (name, line); the structure
    reader warns about each (A-67, A-72). The returned problems are those of the
    requirement reader.
    """
    source = HEADER + body
    of_structure = Diagnostics()
    structure = read_source(source, "m.pyoil", of_structure)
    found = [(p.kind, p.name, p.line) for p in of_structure.problems]
    assert found == [("warning", name, line) for name, line in left_out]
    diagnostics = Diagnostics()
    return read_requirements(source, "m.pyoil", structure, diagnostics), diagnostics


def one(expression: str):
    """The constraint tree of `constraint = lambda t: <expression>` (line 24)."""
    model, diagnostics = read(
        f'@requirement(id="R1")\nclass C:\n    subject = T\n    constraint = lambda t: {expression}\n'
    )
    assert diagnostics.problems == [], diagnostics.problems
    return model.requirements[0]


@pytest.mark.req("REQ-RQR-001")
def test_tc_rqr_001_requirement_class_gives_id_name_and_line() -> None:
    """TC-RQR-001: a decorated class is a requirement with id, name and line.

    Example: `@requirement(id="REQ-X-1") class Positive` at line 22.
    """
    # Given a requirement class at line 22
    body = '@requirement(id="REQ-X-1")\nclass Positive:\n    subject = T\n    constraint = lambda t: t.target > 0\n'

    # When the requirements are read
    model, _ = read(body)

    # Then id, name and line are read; a class without the decorator is no requirement
    assert [(r.id, r.name, r.line) for r in model.requirements] == [
        ("REQ-X-1", "Positive", 22)
    ]
    source = HEADER + "class Plain:\n    subject = T\n"
    diagnostics = Diagnostics()  # the structure reader reports the class (REQ-SRD-108)
    structure = read_source(source, "m.pyoil", diagnostics)
    plain = read_requirements(source, "m.pyoil", structure, diagnostics)
    assert plain.requirements == []


@pytest.mark.req("REQ-RQR-002")
def test_tc_rqr_002_subject_part_is_read() -> None:
    """TC-RQR-002: `subject = T` names the subject part.

    Example: subject T.
    """
    # Given a requirement with subject T
    # When it is read
    requirement = one("t.target > 0")

    # Then the subject is T
    assert requirement.subject == "T"


@pytest.mark.req("REQ-RQR-003")
def test_tc_rqr_003_class_docstring_is_the_prose() -> None:
    """TC-RQR-003: the docstring, cleaned of indentation, is the prose; none gives None.

    Example: two paragraphs keep their blank line.
    """
    # Given one requirement with a two-paragraph docstring and one without
    body = (
        '@requirement(id="R1")\nclass A:\n    """First line.\n\n    More text."""\n'
        "    subject = T\n    constraint = lambda t: t.target > 0\n\n\n"
        '@requirement(id="R2")\nclass B:\n    subject = T\n    constraint = lambda t: t.target > 0\n'
    )

    # When the requirements are read
    model, _ = read(body)

    # Then the prose is the cleaned docstring, or None
    assert model.requirements[0].prose == inspect.cleandoc(
        "First line.\n\n    More text."
    )
    assert model.requirements[1].prose is None


@pytest.mark.req("REQ-RQR-004")
def test_tc_rqr_004_constraint_function_with_optional_docstring() -> None:
    """TC-RQR-004: a static method with one parameter and one return is the constraint.

    Example: a docstring in the function is allowed and ignored; a loop is not.
    """
    # Given a function constraint with a docstring and one return
    body = (
        '@requirement(id="R1")\nclass C:\n    subject = T\n\n    @staticmethod\n'
        '    def constraint(t: T) -> bool:\n        """ignored"""\n        return t.target > 0\n'
    )
    # And one with a loop before the return (a local name is read since A-67)
    loop = "        for _ in ():\n            pass\n"
    bad = body.replace('        """ignored"""\n', loop)

    # When both are read
    model, diagnostics = read(body)
    _, bad_diagnostics = read(bad)

    # Then the first gives the comparison with parameter t
    assert (model.requirements[0].parameter, model.requirements[0].constraint) == (
        "t",
        Compare(">", ModelPath(["target"]), Const(0)),
    )
    assert diagnostics.problems == []
    # And the second is reported as unsupported
    assert [p.kind for p in bad_diagnostics.problems] == ["error"]
    assert "unsupported" in bad_diagnostics.problems[0].message.lower()


@pytest.mark.req("REQ-RQR-005")
def test_tc_rqr_005_lambda_constraint_gives_its_parameter_name() -> None:
    """TC-RQR-005: a lambda with one parameter is the constraint; its name is kept.

    Example: `lambda x: x.target > 0` has parameter x.
    """
    # Given a lambda constraint with parameter x
    body = '@requirement(id="R1")\nclass C:\n    subject = T\n    constraint = lambda x: x.target > 0\n'

    # When it is read
    model, diagnostics = read(body)

    # Then the parameter is x and the constraint is the comparison
    assert diagnostics.problems == []
    assert model.requirements[0].parameter == "x"
    assert model.requirements[0].constraint == Compare(
        ">", ModelPath(["target"]), Const(0)
    )


@pytest.mark.req("REQ-RQR-006")
def test_tc_rqr_006_parameter_annotation_must_be_the_subject() -> None:
    """TC-RQR-006: a missing or wrong annotation of the function parameter is an error.

    Example: `def constraint(t)` and `def constraint(t: Sensor)` with subject T.
    """
    template = (
        '@requirement(id="R1")\nclass C:\n    subject = T\n\n    @staticmethod\n'
        "    def constraint(t{annotation}) -> bool:\n        return t.target > 0\n"
    )

    # Given a function without annotation and one with the wrong part
    for annotation in ("", ": Sensor"):
        # When it is read
        model, diagnostics = read(template.format(annotation=annotation))

        # Then an error names the parameter t and the requirement is left out
        assert [(p.kind, p.name) for p in diagnostics.problems] == [("error", "t")]
        assert model.requirements == []


@pytest.mark.req("REQ-RQR-007")
@pytest.mark.parametrize("op", ["<", "<=", "==", "!=", ">=", ">"])
def test_tc_rqr_007_comparisons_and_chains(op: str) -> None:
    """TC-RQR-007: the six comparisons; a chain becomes two comparisons with and.

    Example: `t.target < t.count < 10`.
    """
    # Given a comparison with each operator
    # When it is read
    requirement = one(f"t.target {op} 1")

    # Then it is a Compare with that operator
    assert requirement.constraint == Compare(op, ModelPath(["target"]), Const(1))

    # And a chain gives two comparisons joined with and
    chain = one("t.target < t.count < 10").constraint
    assert chain == BoolOp(
        "and",
        [
            Compare("<", ModelPath(["target"]), ModelPath(["count"])),
            Compare("<", ModelPath(["count"]), Const(10)),
        ],
    )


@pytest.mark.req("REQ-RQR-008")
def test_tc_rqr_008_and_or_not() -> None:
    """TC-RQR-008: and, or and not of boolean expressions.

    Example: `not (t.on and t.target > 0 or t.count == 1)`.
    """
    # Given a nested logic expression
    # When it is read
    tree = one("not (t.on and t.target > 0 or t.count == 1)").constraint

    # Then the tree has not, or, and in the Python grouping
    assert tree == Not(
        BoolOp(
            "or",
            [
                BoolOp(
                    "and",
                    [ModelPath(["on"]), Compare(">", ModelPath(["target"]), Const(0))],
                ),
                Compare("==", ModelPath(["count"]), Const(1)),
            ],
        )
    )


@pytest.mark.req("REQ-RQR-009")
def test_tc_rqr_009_arithmetic_and_negation() -> None:
    """TC-RQR-009: + - * / and negation; other operators are unsupported.

    Example: `(t.count + 1) * 2 - -t.target / 4 > 0`.
    """
    # Given an arithmetic expression with a negation
    # When it is read
    tree = one("(t.count + 1) * 2 - -t.target / 4 > 0").constraint

    # Then the tree follows the grouping of the source
    expected = BinOp(
        "-",
        BinOp("*", BinOp("+", ModelPath(["count"]), Const(1)), Const(2)),
        BinOp("/", Neg(ModelPath(["target"])), Const(4)),
    )
    assert tree == Compare(">", expected, Const(0))

    # And an operator outside the set is unsupported
    model, diagnostics = read(
        '@requirement(id="R1")\nclass C:\n    subject = T\n    constraint = lambda t: t.count % 2 == 0\n'
    )
    assert model.requirements == []
    assert "unsupported" in diagnostics.problems[0].message.lower()


@pytest.mark.req("REQ-RQR-010")
def test_tc_rqr_010_literals() -> None:
    """TC-RQR-010: int, float, bool and str literals; a negative number is one literal.

    Example: `-1.5` is the constant -1.5.
    """
    # Given a constraint with literals of each kind
    tree = one(
        't.label == "x" and t.on != True and t.count >= 3 and t.target < -1.5'
    ).constraint

    # When it is read
    # Then each literal is a constant of its own kind
    assert tree == BoolOp(
        "and",
        [
            Compare("==", ModelPath(["label"]), Const("x")),
            Compare("!=", ModelPath(["on"]), Const(True)),
            Compare(">=", ModelPath(["count"]), Const(3)),
            Compare("<", ModelPath(["target"]), Const(-1.5)),
        ],
    )


@pytest.mark.req("REQ-RQR-011")
def test_tc_rqr_011_attribute_paths_follow_part_usages() -> None:
    """TC-RQR-011: a path starts at the parameter and ends at an attribute.

    Example: `t.sensor.limit`.
    """
    # Given paths of length one and two
    # When they are read
    tree = one("t.sensor.limit > t.target").constraint

    # Then the names after the parameter are the path
    assert tree == Compare(">", ModelPath(["sensor", "limit"]), ModelPath(["target"]))


@pytest.mark.req("REQ-RQR-012")
def test_tc_rqr_012_implies() -> None:
    """TC-RQR-012: implies(a, b) is an implication.

    Example: `implies(t.on, t.target > 0)`.
    """
    # Given an implication
    # When it is read
    tree = one("implies(t.on, t.target > 0)").constraint

    # Then the antecedent and the consequent are the two arguments
    assert tree == Implies(
        ModelPath(["on"]), Compare(">", ModelPath(["target"]), Const(0))
    )


@pytest.mark.req("REQ-RQR-013")
def test_tc_rqr_013_always_only_around_the_whole_constraint() -> None:
    """TC-RQR-013: always(p) outermost sets the flag; inside it is unsupported.

    Example: `always(t.target > 0)` against `t.on and always(t.target > 0)`.
    """
    # Given always around the whole constraint
    requirement = one("always(t.target > 0)")

    # When it is read
    # Then the flag is set and the constraint is the inner expression
    assert requirement.always is True
    assert requirement.constraint == Compare(">", ModelPath(["target"]), Const(0))

    # And always inside another expression is unsupported
    model, diagnostics = read(
        '@requirement(id="R1")\nclass C:\n    subject = T\n    constraint = lambda t: t.on and always(t.target > 0)\n'
    )
    assert model.requirements == []
    assert "unsupported" in diagnostics.problems[0].message.lower()


@pytest.mark.req("REQ-RQR-014")
def test_tc_rqr_014_unknown_member_is_named() -> None:
    """TC-RQR-014: a path member that does not exist is an error naming it.

    Example: `t.speed` and `t.sensor.nope`.
    """
    for expression, name in (("t.speed > 0", "speed"), ("t.sensor.nope > 0", "nope")):
        # Given a path with an unknown member
        # When it is read
        model, diagnostics = read(
            f'@requirement(id="R1")\nclass C:\n    subject = T\n    constraint = lambda t: {expression}\n'
        )

        # Then an error names the member, at the constraint line, and the requirement is left out
        assert [(p.kind, p.name, p.line) for p in diagnostics.problems] == [
            ("error", name, 24)
        ]
        assert model.requirements == []


@pytest.mark.req("REQ-RQR-015")
@pytest.mark.parametrize(
    "expression",
    [
        "abs(t.target) > 0",
        "t.heater.power",
        "len(t.label) > 0",
        "any(x for x in t.label)",
        "t.on is True",
    ],
    ids=["call", "port in a path", "other call", "comprehension", "is"],
)
def test_tc_rqr_015_unsupported_expressions_are_reported(expression: str) -> None:
    """TC-RQR-015: a construct outside the subset is an unsupported error at its line.

    Example: a call other than implies and always, a port value, a comprehension.
    """
    # Given a constraint with an unsupported construct at line 24
    # When it is read
    model, diagnostics = read(
        f'@requirement(id="R1")\nclass C:\n    subject = T\n    constraint = lambda t: {expression}\n'
    )

    # Then exactly one unsupported error at line 24 is reported
    (problem,) = diagnostics.problems
    assert (problem.kind, problem.line) == ("error", 24)
    assert "unsupported" in problem.message.lower()
    assert model.requirements == []


@pytest.mark.req("REQ-RQR-016")
def test_tc_rqr_016_missing_id_or_subject_names_the_class() -> None:
    """TC-RQR-016: no id or no subject is an error naming the class.

    Example: `@requirement()` and a class without `subject = ...`.
    """
    # Given a requirement without id and one without subject
    body = (
        "@requirement()\nclass NoId:\n    subject = T\n    constraint = lambda t: t.target > 0\n\n\n"
        '@requirement(id="R2")\nclass NoSubject:\n    constraint = lambda t: t.target > 0\n'
    )

    # When they are read
    model, diagnostics = read(body)

    # Then each error names its class and neither requirement is in the model
    assert [(p.kind, p.name) for p in diagnostics.problems] == [
        ("error", "NoId"),
        ("error", "NoSubject"),
    ]
    assert model.requirements == []


@pytest.mark.req("REQ-RDR-007")
def test_tc_rdr_007_example_gives_three_requirements() -> None:
    """TC-RDR-007: the example gives its three requirements in source order.

    Example: REQ-T-001, REQ-T-002, REQ-T-003.
    """
    # Given the example with requirements
    diagnostics = Diagnostics()
    structure = read_model(EXAMPLE, diagnostics)

    # When its requirements are read
    model = read_requirements(EXAMPLE.read_text(), str(EXAMPLE), structure, diagnostics)

    # Then the three requirements are there in source order and nothing is reported
    assert [r.id for r in model.requirements] == ["REQ-T-001", "REQ-T-002", "REQ-T-003"]
    assert diagnostics.problems == []


@pytest.mark.req("REQ-RDR-008")
def test_tc_rdr_008_example_constraints_are_expression_trees() -> None:
    """TC-RDR-008: the constraints of the example are the expected trees.

    Example: REQ-T-003 is an implication of two comparisons.
    """
    # Given the requirements of the example
    diagnostics = Diagnostics()
    structure = read_model(EXAMPLE, diagnostics)
    model = read_requirements(EXAMPLE.read_text(), str(EXAMPLE), structure, diagnostics)

    # When the trees are read
    first, second, third = model.requirements

    # Then they are the expected trees, REQ-T-002 with the always flag
    assert first.constraint == Compare(
        "<", ModelPath(["target"]), ModelPath(["sensor", "limit"])
    )
    assert (second.always, second.constraint) == (
        True,
        Compare(">", ModelPath(["hysteresis"]), Const(0.0)),
    )
    assert isinstance(third.constraint, Implies)


@pytest.mark.req("REQ-RDR-009")
def test_tc_rdr_009_wrong_requirement_is_reported_with_place_and_name() -> None:
    """TC-RDR-009: a requirement with a wrong constraint gives a problem with line and name.

    Example: an unknown member at line 24.
    """
    # Given a requirement with an unknown member
    # When it is read
    model, diagnostics = read(
        '@requirement(id="R1")\nclass C:\n    subject = T\n    constraint = lambda t: t.speed > 0\n'
    )

    # Then a problem names the member and the line, and the other requirements still read
    (problem,) = diagnostics.problems
    assert (problem.name, problem.line) == ("speed", 24)
    assert model.requirements == []
