"""N-0 step 5: the real reader joins the chain (TC-INT-006; makes IF-002 real)."""

from pathlib import Path

import pytest
from tests.helpers.mocks.if_002_structure_model import example_model

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_model, read_requirements

ROOT = Path(__file__).resolve().parents[4]
EXAMPLES = ROOT / "examples"


@pytest.mark.req("IF-002")
@pytest.mark.req("REQ-SYN-005")
@pytest.mark.req("REQ-SYN-009")
def test_tc_int_006_the_real_reader_gives_the_stand_in_models() -> None:
    """TC-INT-006: structure as promised; unit type and lambda constraint are read.

    Example: the unit type Celsius and the lambda of REQ-T-002.
    """
    # Given the real reader
    diagnostics = Diagnostics()

    # When both thermostat examples are read
    structure = read_model(EXAMPLES / "thermostat_structure.pyoil", diagnostics)
    path = EXAMPLES / "thermostat.pyoil"
    thermostat = read_model(path, diagnostics)
    requirements = read_requirements(
        path.read_text(), str(path), thermostat, diagnostics
    )

    # Then the structure equals the stand-in
    assert structure == example_model()
    # And unit type and lambda constraint are there without errors
    assert [u.name for u in thermostat.unit_types] == ["Celsius"]
    lambda_requirement = next(
        r for r in requirements.requirements if r.id == "REQ-T-002"
    )
    assert lambda_requirement.constraint is not None
    assert not diagnostics.has_errors
