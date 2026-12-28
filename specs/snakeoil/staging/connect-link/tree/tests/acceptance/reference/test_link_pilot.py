"""Stage 4 check: the pinned pilot accepts flows and links (TC-CON-053).

An unavailable pilot fails the check, it is not skipped (TR-CON-019).
"""

import io
from pathlib import Path

import pytest
from tests.helpers.connect_models import translate
from tests.helpers.link_models import (
    DIRECTED,
    DIRECTED_ONLY,
    LINKED,
    LINKED_BY_TYPE,
    WITH_DEFINITION,
    WITH_PORTS,
)

from snakeoil.refcheck.cli import main as refcheck

ROOT = Path(__file__).resolve().parents[3]

# The planted fault of TC-CON-011: the pilot warns about a bind of a text with a number.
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


def pilot(path: Path) -> tuple[int, str]:
    out = io.StringIO()
    code = refcheck(["check", str(path)], root=ROOT, stdout=out)
    return code, out.getvalue()


MODELS = {
    "directed attribute": DIRECTED_ONLY,
    "flow": DIRECTED,
    "connection": LINKED,
    "connection of a kind": LINKED_BY_TYPE,
    "arrow": WITH_PORTS,
    "interface of a kind": WITH_DEFINITION,
}


@pytest.mark.large
@pytest.mark.req("REQ-STR-051")
@pytest.mark.req("REQ-STR-052")
@pytest.mark.req("REQ-STR-053")
@pytest.mark.req("REQ-STR-055")
@pytest.mark.req("REQ-STR-056")
@pytest.mark.req("REQ-STR-058")
@pytest.mark.parametrize("name", sorted(MODELS))
def test_tc_con_053_the_pilot_accepts_flows_and_links(
    tmp_path: Path, name: str
) -> None:
    """TC-CON-053: the fresh text has 0 errors and 0 warnings.

    Example: `flow torque_flow from motor.torque to gearbox.input_torque;`.
    """
    # Given a planted fault that the pilot reports
    planted = tmp_path / "planted.sysml"
    planted.write_text(PLANTED)
    assert "WARNING" in pilot(planted)[1]

    # And the freshly translated model
    result = translate(tmp_path, MODELS[name])
    assert (result.code, result.err) == (0, ""), result.err

    # When the pilot checks it
    code, report = pilot(tmp_path / "model.sysml")

    # Then it is accepted without a warning
    assert code == 0, report
    assert "WARNING" not in report
