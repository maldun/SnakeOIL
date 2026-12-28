"""The statements of `Derivation Constraints` with the pinned pilot (TC-CON-038).

The original statements are found in the fetched file of the pinned release before the
result is compared; a missing file fails the check, as an unavailable pilot does
(TR-CON-003, TR-CON-011).
"""

import io
import tomllib
from pathlib import Path

import pytest
from tests.helpers.connect_models import translate
from tests.helpers.relation_models import OMG, OMG_LINES, OMG_ORIGINALS

from snakeoil.refcheck.cli import main as refcheck

ROOT = Path(__file__).resolve().parents[3]
ORIGINAL = "sysml/src/training/31. Constraints/Derivation Constraints.sysml"


def original() -> str:
    tag = tomllib.loads((ROOT / "tools" / "pins.toml").read_text())["examples_tag"]
    path = ROOT / "third_party" / "omg-examples" / tag / ORIGINAL
    assert path.is_file(), f"fetch the examples first: {path} is missing"
    return path.read_text("utf-8")


@pytest.mark.large
@pytest.mark.req("REQ-STR-047")
def test_tc_con_038_the_statements_of_derivation_constraints(tmp_path: Path) -> None:
    """TC-CON-038: both statements are written as in the original; the pilot accepts.

    Example: `attribute totalMass : Real = chassisMass + engine.mass + ...`.
    """
    # Given the two statements, found in the fetched original
    lines = [line.strip() for line in original().splitlines()]
    assert [s for s in OMG_ORIGINALS if s not in lines] == []

    # When the same statements in the language are translated
    result = translate(tmp_path, OMG)

    # Then the result holds both, with `Real` for `MassValue`
    assert result.text is not None, result.err
    assert result.code == 0, result.err
    written = [line.strip() for line in result.text.splitlines()]
    assert [s for s in written if s in OMG_LINES] == OMG_LINES

    # And the pilot accepts the text without a warning
    out = io.StringIO()
    code = refcheck(["check", str(tmp_path / "model.sysml")], root=ROOT, stdout=out)
    assert code == 0, out.getvalue()
    assert "WARNING" not in out.getvalue()
