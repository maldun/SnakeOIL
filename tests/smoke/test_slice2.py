"""Slice 2 smoke checks with the real pilot (stage 3, owner's machine)."""

import io
import shutil
from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_model
from snakeoil.refcheck.cli import main as refcheck
from snakeoil.translate import main as translate
from snakeoil.writer import write_structure

ROOT = Path(__file__).resolve().parents[2]
EXAMPLE = ROOT / "examples" / "thermostat_structure.pyoil"
pytestmark = [
    pytest.mark.large,
    pytest.mark.skipif(
        shutil.which("podman") is None and shutil.which("docker") is None,
        reason="no container engine",
    ),
]


def pilot_verdict(path: Path) -> tuple[int, str]:
    out = io.StringIO()
    code = refcheck(["check", str(path)], root=ROOT, stdout=out)
    return code, out.getvalue()


@pytest.mark.req("REQ-WRT-003")
def test_tc_wrt_003_written_example_is_accepted_by_the_real_pilot(
    tmp_path: Path,
) -> None:
    """TC-WRT-003: the SysML written from the read example is accepted by the pilot.

    Example: verdict ACCEPTED, exit code 0.
    """
    # Given the example read and written
    diagnostics = Diagnostics()
    text = write_structure(read_model(EXAMPLE, diagnostics), diagnostics)
    target = tmp_path / "thermostat_structure.sysml"
    target.write_text(text)

    # When it is checked with the reference check
    code, output = pilot_verdict(target)

    # Then the verdict is ACCEPTED
    assert "ACCEPTED" in output
    assert code == 0


@pytest.mark.req("REQ-REF-005")
def test_smoke_trn_001_translate_output_is_accepted_by_the_real_pilot(
    tmp_path: Path,
) -> None:
    """SMOKE-TRN-001: `translate` on the example gives SysML the pilot accepts.

    Example: the structure-only thermostat of OC-1.
    """
    # Given the translate command run on the example with an output file
    target = tmp_path / "out.sysml"
    code = translate(
        [str(EXAMPLE), "-o", str(target)], stdout=io.StringIO(), stderr=io.StringIO()
    )
    assert code == 0

    # When the output is checked with the reference check
    verdict, output = pilot_verdict(target)

    # Then the verdict is ACCEPTED
    assert "ACCEPTED" in output
    assert verdict == 0
