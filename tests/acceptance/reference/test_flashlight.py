"""Stage 4 check of the Flashlight example with the real pilot (TC-REF-004), structure half and full.

The port of the OMG example stays in `third_party/omg-ports/` (EPL-2.0, never committed,
owner decision 2026-11-16). Without a port the check is skipped, not passed (TR-SL4-002, TR-SL5-002).
"""

import io
import shutil
import sys
from pathlib import Path

import pytest

from snakeoil.refcheck.cli import main as refcheck
from snakeoil.translate import main as translate

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools"))
from model_names import to_original_style

PORTS = ROOT / "third_party" / "omg-ports"
PORT = PORTS / "flashlight_structure.pyoil"
FULL_PORT = PORTS / "flashlight.pyoil"
pytestmark = [
    pytest.mark.large,
    pytest.mark.skipif(
        shutil.which("podman") is None and shutil.which("docker") is None,
        reason="no container engine",
    ),
]


@pytest.mark.skipif(not PORT.exists(), reason="the Flashlight port is not fetched")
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


@pytest.mark.skipif(
    not FULL_PORT.exists(), reason="the full Flashlight port is not fetched"
)
@pytest.mark.req("REQ-REF-004")
def test_tc_ref_004_the_full_flashlight_example_is_accepted_by_the_real_pilot(
    tmp_path: Path,
) -> None:
    """TC-REF-004: the full Flashlight port (structure and actions), translated, is accepted.

    Example: verdict ACCEPTED, exit code 0; the deviations of docs/deviations.md are the only differences.
    """
    # Given the full Flashlight port translated into a file
    target = tmp_path / "flashlight.sysml"
    code = translate(
        [str(FULL_PORT), "-o", str(target)], stdout=io.StringIO(), stderr=io.StringIO()
    )
    assert code == 0

    # When the file is checked with the reference check
    out = io.StringIO()
    verdict = refcheck(["check", str(target)], root=ROOT, stdout=out)

    # Then the verdict is ACCEPTED, with the action elements of the example in the text
    assert "ACCEPTED" in out.getvalue()
    assert verdict == 0
    text = to_original_style(target.read_text())
    assert "action illuminateRegion : IlluminateRegion;" in text
    assert "succession flow onOffCmdFlow" in text
    assert "perform illuminateRegion.onOffCmdFlow;" in text
