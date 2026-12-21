"""The translations mean what the hand-written reference files say (TC-REF-011, amendment A-31).

The files in tests/helpers/references/ were written by an author who saw the model files and
the rules of the dialect, but neither the translator nor its output.
"""

import io
import shutil
import sys
from pathlib import Path

import pytest

from snakeoil.translate import main as translate

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools"))
from model_compare import compare
from model_names import to_original_style

pytestmark = [
    pytest.mark.large,
    pytest.mark.skipif(
        shutil.which("podman") is None and shutil.which("docker") is None,
        reason="no container engine",
    ),
]

REFERENCES = ROOT / "tests" / "helpers" / "references"
NAMES = sorted(
    p.stem
    for p in (ROOT / "examples").glob("*.pyoil")
    if p.stem.startswith(("corpus_", "lamp_"))
)


@pytest.mark.req("REQ-REF-011")
def test_tc_ref_011_every_translation_equals_its_reference(tmp_path: Path) -> None:
    """TC-REF-011: the model of each translation equals the model of its reference file.

    Example: corpus_parts.
    """
    # Given every corpus and lamp example and its translation
    assert len(NAMES) == 10
    pairs = []
    for name in NAMES:
        translated = tmp_path / f"{name}.sysml"
        status = translate(
            [str(ROOT / "examples" / f"{name}.pyoil"), "-o", str(translated)],
            stdout=io.StringIO(),
            stderr=io.StringIO(),
        )
        assert status == 0, name
        translated.write_text(to_original_style(translated.read_text("utf-8")), "utf-8")
        pairs.append((REFERENCES / f"{name}.sysml", translated))

    # When each is compared with its reference
    found = dict(zip(NAMES, compare(pairs), strict=True))

    # Then none differs
    assert {name: d for name, d in found.items() if d} == {}
