"""Slice 4 smoke check with the real pilot (stage 3, owner's machine)."""

import io
import shutil
from pathlib import Path

import pytest

from snakeoil.refcheck.cli import main as refcheck
from snakeoil.translate import main as translate

ROOT = Path(__file__).resolve().parents[2]
EXAMPLE = ROOT / "examples" / "lamp_structure.pyoil"
pytestmark = [
    pytest.mark.large,
    pytest.mark.skipif(
        shutil.which("podman") is None and shutil.which("docker") is None,
        reason="no container engine",
    ),
]


@pytest.mark.req("REQ-WRT-006")
def test_smoke_trn_002_translated_lamp_example_is_accepted_by_the_real_pilot(
    tmp_path: Path,
) -> None:
    """SMOKE-TRN-002: `translate` on the lamp example gives SysML the pilot accepts.

    Example: verdict ACCEPTED, exit code 0.
    """
    # Given the lamp example translated into a file
    target = tmp_path / "lamp_structure.sysml"
    assert (
        translate(
            [str(EXAMPLE), "-o", str(target)],
            stdout=io.StringIO(),
            stderr=io.StringIO(),
        )
        == 0
    )

    # When the file is checked with the reference check
    out = io.StringIO()
    code = refcheck(["check", str(target)], root=ROOT, stdout=out)

    # Then the verdict is ACCEPTED
    assert "ACCEPTED" in out.getvalue()
    assert code == 0
