"""End-to-end checks of the requirements translation through the translate command (stage 1)."""

import io
from pathlib import Path

import pytest

from snakeoil.translate import main

ROOT = Path(__file__).resolve().parents[3]
EXAMPLE = ROOT / "examples" / "thermostat.pyoil"
GOLDEN = ROOT / "tests" / "helpers" / "golden" / "thermostat.sysml"
HEADER = (
    "from snakeoil import Part, attribute, requirement, implies, always\n\n\n"
    "class T(Part):\n    target: attribute[float]\n    on: attribute[bool]\n\n\n"
)


def translate(path: Path) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    code = main([str(path)], stdout=out, stderr=err)
    return code, out.getvalue(), err.getvalue()


def small(tmp_path: Path, constraint: str, extra: str = "") -> tuple[int, str, str]:
    model = tmp_path / "m.pyoil"
    model.write_text(
        HEADER
        + f'@requirement(id="R1")\nclass C:\n{extra}    subject = T\n{constraint}\n'
    )
    return translate(model)


@pytest.mark.req("REQ-RQT-001")
def test_tc_rqt_001_requirement_classes_become_requirement_definitions() -> None:
    """TC-RQT-001: the example gives three requirement definitions with id and name.

    Example: `requirement def <'REQ-T-001'> TargetBelowLimit {`.
    """
    # Given the example with three requirements
    # When it is translated
    code, stdout, _ = translate(EXAMPLE)

    # Then three requirement definitions with ids and names are written
    assert code == 0
    lines = stdout.splitlines()
    for line in (
        "    requirement def <'REQ-T-001'> TargetBelowLimit {",
        "    requirement def <'REQ-T-002'> HysteresisPositive {",
        "    requirement def <'REQ-T-003'> WideHysteresisNeedsLowTarget {",
    ):
        assert line in lines


@pytest.mark.req("REQ-RQT-002")
def test_tc_rqt_002_constraints_are_translated_and_the_text_equals_the_golden_file() -> (
    None
):
    """TC-RQT-002: the whole text equals the golden file the real pilot accepted.

    Example: `t.hysteresis > 1.0 implies t.target < 20.0`.
    """
    # Given the example
    # When it is translated
    code, stdout, _ = translate(EXAMPLE)

    # Then the text equals the golden file
    assert code == 0
    assert stdout == GOLDEN.read_text()


@pytest.mark.req("REQ-RQT-003")
def test_tc_rqt_003_docstrings_become_documentation() -> None:
    """TC-RQT-003: the prose of the first two requirements is a doc comment.

    Example: `doc /* Prose hint, not verified: ... */`.
    """
    # Given the example
    # When it is translated
    _, stdout, _ = translate(EXAMPLE)

    # Then two doc lines are written, none for the third requirement
    docs = [
        line
        for line in stdout.splitlines()
        if line.startswith("        doc /*") and "Prose hint" in line
    ]
    assert len(docs) == 2
    assert "the target stays below the sensor limit" in docs[0]


@pytest.mark.req("REQ-RQT-004")
def test_tc_rqt_004_prose_gives_warnings_but_exit_code_zero() -> None:
    """TC-RQT-004: a warning on stderr for REQ-T-001 and REQ-T-002, exit code 0.

    Example: `thermostat.pyoil:...: warning: ... not verified [REQ-T-001]`.
    """
    # Given the example
    # When it is translated
    code, _, stderr = translate(EXAMPLE)

    # Then two warnings name the ids and say the prose is not verified; the exit code is 0
    assert code == 0
    warnings = [line for line in stderr.splitlines() if ": warning:" in line]
    assert len(warnings) == 2
    assert warnings[0].endswith("[REQ-T-001]") and warnings[1].endswith("[REQ-T-002]")
    assert all("not verified" in line for line in warnings)


@pytest.mark.req("REQ-RQT-005")
def test_tc_rqt_005_always_is_marked_by_a_comment() -> None:
    """TC-RQT-005: `// always` once, above the block of REQ-T-002; no `always(` in the text.

    Example: the pilot sees the plain expression.
    """
    # Given the example
    # When it is translated
    _, stdout, _ = translate(EXAMPLE)

    # Then the marker appears once, directly above a constraint block
    lines = stdout.splitlines()
    assert lines.count("        // always") == 1
    assert lines[lines.index("        // always") + 1] == "        require constraint {"
    assert "always(" not in stdout


@pytest.mark.req("REQ-SYN-004")
def test_tc_syn_004_constraint_function_form_is_translated(tmp_path: Path) -> None:
    """TC-SYN-004: a static method constraint is translated.

    Example: `return t.target > 0`.
    """
    # Given a requirement with a constraint function
    # When the model is translated
    code, stdout, _ = small(
        tmp_path,
        "    @staticmethod\n    def constraint(t: T) -> bool:\n        return t.target > 0",
    )

    # Then the constraint is in the text
    assert code == 0
    assert "            t.target > 0" in stdout.splitlines()


@pytest.mark.req("REQ-SYN-005")
def test_tc_syn_005_lambda_form_is_translated(tmp_path: Path) -> None:
    """TC-SYN-005: a lambda constraint gives the same text as the function.

    Example: `constraint = lambda t: t.target > 0`.
    """
    # Given a requirement with a lambda constraint
    # When the model is translated
    code, stdout, _ = small(tmp_path, "    constraint = lambda t: t.target > 0")

    # Then the constraint is in the text
    assert code == 0
    assert "            t.target > 0" in stdout.splitlines()


@pytest.mark.req("REQ-SYN-008")
def test_tc_syn_008_implies_is_translated(tmp_path: Path) -> None:
    """TC-SYN-008: implies(a, b) gives `a implies b`.

    Example: `implies(t.on, t.target > 0)`.
    """
    # Given a requirement with implies
    # When the model is translated
    code, stdout, _ = small(
        tmp_path, "    constraint = lambda t: implies(t.on, t.target > 0)"
    )

    # Then the implication is written
    assert code == 0
    assert "            t.on implies t.target > 0" in stdout.splitlines()


@pytest.mark.req("REQ-SYN-011")
def test_tc_syn_011_always_is_translated_as_a_marker(tmp_path: Path) -> None:
    """TC-SYN-011: always(p) gives the marker and p.

    Example: `always(t.target > 0)`.
    """
    # Given a requirement with always
    # When the model is translated
    code, stdout, _ = small(tmp_path, "    constraint = lambda t: always(t.target > 0)")

    # Then the marker and the plain expression are written
    assert code == 0
    assert "        // always" in stdout.splitlines()
    assert "            t.target > 0" in stdout.splitlines()
