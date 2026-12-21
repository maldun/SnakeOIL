"""Slice 7 smoke check with the real pilot (stage 3, owner's machine)."""

import io
import shutil
from pathlib import Path

import pytest

from snakeoil.refcheck.cli import main as refcheck
from snakeoil.translate import main as translate

ROOT = Path(__file__).resolve().parents[2]
pytestmark = [
    pytest.mark.large,
    pytest.mark.skipif(
        shutil.which("podman") is None and shutil.which("docker") is None,
        reason="no container engine",
    ),
]


@pytest.mark.req("REQ-WRT-009")
@pytest.mark.req("REQ-REF-007")
@pytest.mark.parametrize(
    "name", ["parts", "generalization", "subsetting", "redefinition"]
)
def test_smoke_trn_005_translated_corpus_examples_are_accepted_by_the_real_pilot(
    name: str, tmp_path: Path
) -> None:
    """SMOKE-TRN-005: `translate` on a corpus structure example gives SysML the pilot accepts.

    Example: verdict ACCEPTED, exit code 0.
    """
    # Given the example translated into a file
    target = tmp_path / f"corpus_{name}.sysml"
    source = ROOT / "examples" / f"corpus_{name}.pyoil"
    assert (
        translate(
            [str(source), "-o", str(target)], stdout=io.StringIO(), stderr=io.StringIO()
        )
        == 0
    )

    # When the file is checked with the reference check
    out = io.StringIO()
    code = refcheck(["check", str(target)], root=ROOT, stdout=out)

    # Then the verdict is ACCEPTED
    assert "ACCEPTED" in out.getvalue()
    assert code == 0
