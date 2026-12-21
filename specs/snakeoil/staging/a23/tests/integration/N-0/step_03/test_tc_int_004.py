"""N-0 step 3: the real vocabulary joins the chain (TC-INT-004; makes IF-001 real)."""

import ast
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from tests.helpers.fake_pilot import transcript
from tests.helpers.integration_chain import run_chain
from tests.helpers.mocks.if_002_structure_model import example_model
from tests.helpers.mocks.if_003_sysml_text import ReplayedText
from tests.helpers.mocks.if_004_problem_record import FakeDiagnostics

import snakeoil
from snakeoil.refcheck.report import parse_transcript

ROOT = Path(__file__).resolve().parents[4]


@pytest.mark.req("IF-001")
def test_tc_int_004_the_examples_check_against_the_real_vocabulary(
    tmp_path: Path,
) -> None:
    """TC-INT-004: strict mypy is clean and every imported name exists.

    Example: `StateMachine` of the Snake example.
    """
    # Given the examples as Python files
    copies = [
        Path(shutil.copy(ROOT / "examples" / f"{n}.pyoil", tmp_path / f"{n}.py"))
        for n in ("thermostat_structure", "snake")
    ]

    # When strict mypy checks them and the chain runs
    done = subprocess.run(
        [
            sys.executable,
            "-m",
            "mypy",
            "--strict",
            "--cache-dir",
            str(tmp_path / "cache"),
            *map(str, copies),
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    imported = {
        alias.name
        for path in copies
        for node in ast.walk(ast.parse(path.read_text()))
        if isinstance(node, ast.ImportFrom) and node.module == "snakeoil"
        for alias in node.names
    }
    _, report = run_chain(
        example_model(),
        FakeDiagnostics(),
        ReplayedText().translate,
        lambda _: parse_transcript(transcript("accepted_clean.txt")),
    )

    # Then there is no finding, no missing name, and the chain ends accepted
    assert done.returncode == 0, done.stdout
    assert imported and [n for n in imported if not hasattr(snakeoil, n)] == []
    assert report.accepted
