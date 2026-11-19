"""Stage 4 check of the Flashlight structure half with the real pilot (TC-REF-004).

The port of the OMG example stays in `third_party/omg-ports/` (EPL-2.0, never committed,
owner decision 2026-11-16). Without it the check is skipped, not passed (TR-SL4-002).
"""

import io
import shutil
from pathlib import Path

import pytest

from snakeoil.refcheck.cli import main as refcheck
from snakeoil.translate import main as translate

ROOT = Path(__file__).resolve().parents[3]
PORT = ROOT / "third_party" / "omg-ports" / "flashlight_structure.pyio"
pytestmark = [
    pytest.mark.large,
    pytest.mark.skipif(not PORT.exists(), reason="the Flashlight port is not fetched"),
    pytest.mark.skipif(
        shutil.which("podman") is None and shutil.which("docker") is None,
        reason="no container engine",
    ),
]


@pytest.mark.req("REQ-REF-004")
def test_tc_ref_004_the_flashlight_structure_half_is_accepted_by_the_real_pilot(
    tmp_path: Path,
) -> None:
    """TC-REF-004: the Flashlight port, translated, is accepted by the pilot.

    Example: verdict ACCEPTED, exit code 0 (structure half; actions are slice 5).
    """
    # Given the Flashlight port translated into a file
    target = tmp_path / "flashlight_structure.sysml"
    code = translate(
        [str(PORT), "-o", str(target)], stdout=io.StringIO(), stderr=io.StringIO()
    )
    assert code == 0

    # When the file is checked with the reference check
    out = io.StringIO()
    verdict = refcheck(["check", str(target)], root=ROOT, stdout=out)

    # Then the verdict is ACCEPTED
    assert "ACCEPTED" in out.getvalue()
    assert verdict == 0
