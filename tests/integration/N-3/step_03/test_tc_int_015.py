"""N-3 step 3: the real behavior writer (TC-INT-015; IF-007 into IF-008)."""

import io
import shutil
from pathlib import Path

import pytest
from tests.helpers.mocks.if_003_sysml_text import ReplayedText
from tests.helpers.mocks.if_007_behavior_model import snake_model

from snakeoil.diagnostics import Diagnostics
from snakeoil.refcheck.cli import main as refcheck
from snakeoil.writer import write_structure

ROOT = Path(__file__).resolve().parents[4]


@pytest.mark.req("IF-007")
@pytest.mark.req("IF-008")
def test_tc_int_015_the_real_behavior_writer() -> None:
    """TC-INT-015: the Snake stand-ins give the expected file.

    Example: `snake.sysml`.
    """
    # Given the Snake structure with the stand-in machines / When it is written
    text = write_structure(snake_model(), Diagnostics())

    # Then the text is the expected one
    assert text == ReplayedText().translate("snake")


@pytest.mark.large
@pytest.mark.skipif(
    shutil.which("podman") is None and shutil.which("docker") is None,
    reason="no container engine",
)
@pytest.mark.req("REQ-WRT-003")
def test_tc_int_015_the_real_pilot_accepts_the_written_text(tmp_path: Path) -> None:
    """TC-INT-015: verdict ACCEPTED.

    Example: exit code 0.
    """
    # Given the written text in a file
    target = tmp_path / "snake.sysml"
    target.write_text(write_structure(snake_model(), Diagnostics()))

    # When the real pilot checks it
    out = io.StringIO()
    code = refcheck(["check", str(target)], root=ROOT, stdout=out)

    # Then it is accepted
    assert "ACCEPTED" in out.getvalue() and code == 0
