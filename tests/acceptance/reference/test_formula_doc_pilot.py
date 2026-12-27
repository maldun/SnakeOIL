"""The pinned pilot accepts the documentation of a relation (TC-CON-040, stage 4).

An unavailable pilot fails the check, it is not skipped (TR-CON-003).
"""

import io
from pathlib import Path

import pytest
from tests.helpers.connect_models import translate

from snakeoil.refcheck.cli import main as refcheck

ROOT = Path(__file__).resolve().parents[3]

DOCUMENTED = '''from snakeoil import Part, assert_constraint, attribute


class Box(Part):
    speed: attribute[float]

    @assert_constraint
    def r(self) -> bool:
        """It moves."""
        return self.speed > 0.0
'''


@pytest.mark.large
@pytest.mark.req("REQ-SWR-049")
def test_tc_con_040_the_pilot_accepts_the_documented_relation(tmp_path: Path) -> None:
    """TC-CON-040: the text with the doc has 0 errors and 0 warnings.

    Example: `assert constraint r { doc /* It moves. */ speed > 0.0 }`.
    """
    # Given the freshly translated model, with the doc
    result = translate(tmp_path, DOCUMENTED)
    assert result.code == 0, result.err
    assert result.text is not None
    assert "doc /* It moves. */" in result.text

    # When the pilot checks it
    out = io.StringIO()
    code = refcheck(["check", str(tmp_path / "model.sysml")], root=ROOT, stdout=out)

    # Then it is accepted without a warning
    assert code == 0, out.getvalue()
    assert "WARNING" not in out.getvalue()
