"""N-2 step 2: the real requirement reader (TC-INT-010; makes IF-006 real)."""

from pathlib import Path

import pytest
from tests.helpers.mocks.if_006_requirement_model import example_requirements

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_model, read_requirements

ROOT = Path(__file__).resolve().parents[4]


@pytest.mark.req("IF-006")
def test_tc_int_010_the_real_requirement_reader() -> None:
    """TC-INT-010: requirements as the stand-in, subjects found by the structure reader.

    Example: subject Thermostat.
    """
    # Given the real structure and requirement readers
    path = ROOT / "examples" / "thermostat.pyoil"
    diagnostics = Diagnostics()
    structure = read_model(path, diagnostics)

    # When the requirements are read
    requirements = read_requirements(
        path.read_text(), str(path), structure, diagnostics
    )

    # Then they equal the stand-in and their subjects are parts
    assert requirements == example_requirements()
    assert {r.subject for r in requirements.requirements} <= {
        p.name for p in structure.parts
    }
