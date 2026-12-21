"""Slice 3 smoke check with the real pilot (stage 3, owner's machine)."""

import io
import shutil
from pathlib import Path

import pytest

from snakeoil.refcheck.cli import main as refcheck
from snakeoil.translate import main as translate

ROOT = Path(__file__).resolve().parents[2]
EXAMPLE = ROOT / "examples" / "thermostat.pyoil"
pytestmark = [
    pytest.mark.large,
    pytest.mark.skipif(
        shutil.which("podman") is None and shutil.which("docker") is None,
        reason="no container engine",
    ),
]


@pytest.mark.req("REQ-RQT-002")
def test_smoke_rqt_001_translated_requirements_are_accepted_by_the_real_pilot(
    tmp_path: Path,
) -> None:
    """SMOKE-RQT-001: the example with requirements translates to SysML the pilot accepts.

    Example: three requirement definitions with doc, subject, marker and constraints.
    """
    # Given the example translated to a file
    target = tmp_path / "thermostat.sysml"
    code = translate(
        [str(EXAMPLE), "-o", str(target)], stdout=io.StringIO(), stderr=io.StringIO()
    )
    assert code == 0

    # When the output is checked with the reference check
    out = io.StringIO()
    verdict = refcheck(["check", str(target)], root=ROOT, stdout=out)

    # Then the verdict is ACCEPTED
    assert "ACCEPTED" in out.getvalue()
    assert verdict == 0
