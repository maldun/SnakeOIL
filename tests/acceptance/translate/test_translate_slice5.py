"""Check of the translate command on the action look-alike (slice 5) (system level, stage 1)."""

import io
from pathlib import Path

import pytest

from snakeoil.translate import main

ROOT = Path(__file__).resolve().parents[3]
EXAMPLE = ROOT / "examples" / "lamp_actions.pyoil"
GOLDEN = ROOT / "tests" / "helpers" / "golden" / "lamp_actions.sysml"


@pytest.mark.req("REQ-STR-016")
@pytest.mark.req("REQ-STR-017")
@pytest.mark.req("REQ-STR-018")
@pytest.mark.req("REQ-STR-019")
@pytest.mark.req("REQ-STR-020")
def test_tc_trn_005_the_action_example_is_translated_to_the_golden_text() -> None:
    """TC-TRN-005: `translate` on the action look-alike gives exit 0 and the golden text.

    Example: an action with nested actions, flows, a usage, performs in parts and interfaces.
    """
    # Given the action look-alike
    out, err = io.StringIO(), io.StringIO()

    # When translate is run on it
    code = main([str(EXAMPLE)], stdout=out, stderr=err)

    # Then the exit code is 0, nothing is reported and the text equals the golden file
    assert code == 0
    assert err.getvalue() == ""
    assert out.getvalue() == GOLDEN.read_text()
