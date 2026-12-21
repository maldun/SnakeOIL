"""Slice 9 smoke check with the real pilot (stage 3, owner's machine)."""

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


def check(target: Path) -> tuple[int, str]:
    out = io.StringIO()
    code = refcheck(["check", str(target)], root=ROOT, stdout=out)
    return code, out.getvalue()


@pytest.mark.req("REQ-WRT-011")
@pytest.mark.req("REQ-REF-009")
def test_smoke_trn_007_the_translated_derivation_example_is_accepted_by_the_real_pilot(
    tmp_path: Path,
) -> None:
    """SMOKE-TRN-007: `translate` on the derivation example gives SysML the pilot accepts.

    Example: verdict ACCEPTED, exit code 0; also with the derivation usage named `link`.
    """
    # Given the example translated into a file
    target = tmp_path / "corpus_derivation.sysml"
    source = ROOT / "examples" / "corpus_derivation.pyoil"
    assert (
        translate(
            [str(source), "-o", str(target)], stdout=io.StringIO(), stderr=io.StringIO()
        )
        == 0
    )

    # When the file and a variant with a named derivation usage are checked
    named = tmp_path / "named.sysml"
    text = target.read_text()
    assert "#derivation connection : StopDerivation" in text
    named.write_text(
        text.replace(
            "#derivation connection : StopDerivation",
            "#derivation connection link : StopDerivation",
        )
    )

    # Then the verdict is ACCEPTED for each
    for path in (target, named):
        code, output = check(path)
        assert "ACCEPTED" in output
        assert code == 0
