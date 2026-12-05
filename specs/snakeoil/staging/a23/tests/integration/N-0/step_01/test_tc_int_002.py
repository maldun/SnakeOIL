"""N-0 step 1: the real development environment runs the skeleton (TC-INT-002)."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[4]
SKELETON = """
from tests.helpers.integration_chain import run_chain
from tests.helpers.mocks.if_002_structure_model import example_model
from tests.helpers.mocks.if_003_sysml_text import ReplayedText
from tests.helpers.mocks.if_004_problem_record import FakeDiagnostics
from tests.helpers.mocks.if_005_check_report import accepted_report

_, report = run_chain(
    example_model(), FakeDiagnostics(), ReplayedText().translate, lambda _: accepted_report()
)
raise SystemExit(0 if report.accepted else 1)
"""


@pytest.mark.req("REQ-ENV-005")
@pytest.mark.parametrize(
    ("extra", "works"), [("", True), ("raise SystemExit(3)", False)]
)
def test_tc_int_002_the_skeleton_runs_through_dev(
    extra: str, works: bool, tmp_path: Path
) -> None:
    """TC-INT-002: `./dev exec` runs the chain and passes its exit code on.

    Example: a failing script gives a non-zero exit code.
    """
    # Given the chain of step 0 as a script, once with a failure in front
    script = tmp_path / "skeleton.py"
    script.write_text(extra + "\n" + SKELETON)
    env = {**os.environ, "DEV_MODE": "local", "PYTHONPATH": f"{ROOT / 'src'}:{ROOT}"}

    # When it is run through the real environment
    done = subprocess.run(
        [str(ROOT / "dev"), "exec", sys.executable, str(script)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )

    # Then the exit code follows the script
    assert (done.returncode == 0) is works, done.stderr
