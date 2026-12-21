"""Check of the translate command on the lamp example (system level, stage 1)."""

import io
from pathlib import Path

import pytest

from snakeoil.translate import main

ROOT = Path(__file__).resolve().parents[3]
EXAMPLE = ROOT / "examples" / "lamp_structure.pyoil"
GOLDEN = ROOT / "tests" / "helpers" / "golden" / "lamp_structure.sysml"


@pytest.mark.req("REQ-STR-011")
@pytest.mark.req("REQ-STR-012")
@pytest.mark.req("REQ-STR-013")
@pytest.mark.req("REQ-STR-014")
@pytest.mark.req("REQ-STR-015")
def test_tc_trn_004_the_lamp_example_is_translated_to_the_golden_text() -> None:
    """TC-TRN-004: `translate` on the lamp example gives exit 0 and the golden text.

    Example: attribute definitions, port definitions, typed and conjugated ports, nested parts, one interface.
    """
    # Given the lamp example
    out, err = io.StringIO(), io.StringIO()

    # When translate is run on it
    code = main([str(EXAMPLE)], stdout=out, stderr=err)

    # Then the exit code is 0, nothing is reported and the text equals the golden file
    assert code == 0
    assert err.getvalue() == ""
    assert out.getvalue() == GOLDEN.read_text()
