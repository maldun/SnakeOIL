"""Stage 4 checks: the pinned pilot accepts the connecting forms (TC-CON-011, 012).

An unavailable pilot fails the check, it is not skipped (TR-CON-003).
"""

import io
from pathlib import Path

import pytest
from tests.helpers.connect_models import (
    DRIVE_PARTS,
    HEADER,
    MEMBERS,
    PORT_P,
    SHOWN,
    translate,
)

from snakeoil.refcheck.cli import main as refcheck

ROOT = Path(__file__).resolve().parents[3]

PLANTED = """\
package planted {
    private import ScalarValues::*;

    part def A {
        attribute text : String;
        attribute number : Real;
        bind text = number;
    }
}
"""

TWO_BINDS = (
    HEADER
    + PORT_P
    + DRIVE_PARTS
    + "class Inner(Part):\n    pipe: P\n\n\n"
    + "class Bound(Part):\n"
    + MEMBERS
    + "    reader: P = P()\n    inner: Inner = Inner()\n"
    + "    bind(motor.speed, gearbox.input_speed)\n"
    + "    bind(reader, inner.pipe)\n"
)


def pilot(path: Path) -> tuple[int, str]:
    out = io.StringIO()
    code = refcheck(["check", str(path)], root=ROOT, stdout=out)
    return code, out.getvalue()


@pytest.mark.large
@pytest.mark.req("REQ-STR-044")
@pytest.mark.parametrize("source", [TWO_BINDS], ids=["two binds"])
def test_tc_con_011_the_pilot_accepts_the_bindings(tmp_path: Path, source: str) -> None:
    """TC-CON-011: the fresh text has 0 errors and 0 warnings.

    Example: a planted `bind` of a text with a number gives a warning.
    """
    # Given a planted fault that the pilot reports
    planted = tmp_path / "planted.sysml"
    planted.write_text(PLANTED)
    assert "WARNING" in pilot(planted)[1]

    # And the freshly translated model
    assert translate(tmp_path, source).code == 0

    # When the pilot checks it
    code, report = pilot(tmp_path / "model.sysml")

    # Then it is accepted without a warning
    assert code == 0, report
    assert "WARNING" not in report


@pytest.mark.large
@pytest.mark.req("REQ-STR-045")
def test_tc_con_012_the_pilot_accepts_a_bound_attribute(tmp_path: Path) -> None:
    """TC-CON-012: the fresh text has 0 errors and 0 warnings.

    Example: `attribute shown_speed : Real = motor.speed;`.
    """
    # Given the freshly translated model
    assert translate(tmp_path, SHOWN).code == 0

    # When the pilot checks it
    code, report = pilot(tmp_path / "model.sysml")

    # Then it is accepted without a warning
    assert code == 0, report
    assert "WARNING" not in report
