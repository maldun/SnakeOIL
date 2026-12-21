"""Checks of the translate command on the corpus derivation example (slice 9) (stage 1)."""

import io
from pathlib import Path

import pytest

from snakeoil.translate import main

ROOT = Path(__file__).resolve().parents[3]
GOLDEN = ROOT / "tests" / "helpers" / "golden"


def translate(path: Path) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    code = main([str(path)], stdout=out, stderr=err)
    return code, out.getvalue(), err.getvalue()


@pytest.mark.req("REQ-STR-035")
@pytest.mark.req("REQ-STR-036")
@pytest.mark.req("REQ-STR-037")
@pytest.mark.req("REQ-STR-038")
@pytest.mark.req("REQ-STR-039")
@pytest.mark.req("REQ-STR-040")
def test_tc_trn_009_the_derivation_example_is_translated_to_the_golden_text() -> None:
    """TC-TRN-009: `translate` on the derivation example gives exit 0 and the golden text.

    Example: `examples/corpus_derivation.pyoil`.
    """
    # Given the derivation example
    example = ROOT / "examples" / "corpus_derivation.pyoil"

    # When translate is run on it
    code, text, err = translate(example)

    # Then the exit code is 0, nothing is reported and the text equals the golden file
    assert code == 0
    assert err == ""
    assert text == (GOLDEN / "corpus_derivation.sysml").read_text()
