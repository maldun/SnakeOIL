"""N-2 step 1: the real structure reader (TC-INT-009; makes IF-002 real)."""

from dataclasses import replace
from pathlib import Path

import pytest
from tests.helpers.mocks.if_002_structure_model import example_model
from tests.helpers.mocks.if_007_behavior_model import snake_model

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_model, read_source

ROOT = Path(__file__).resolve().parents[4]


@pytest.mark.req("IF-002")
@pytest.mark.req("REQ-RDR-010")
def test_tc_int_009_the_real_structure_reader() -> None:
    """TC-INT-009: structure as the stand-ins, state machines compared apart.

    Example: a bad member `speed` names the problem.
    """
    # Given the real structure reader
    diagnostics = Diagnostics()

    # When both examples and a bad model are read
    thermostat = read_model(
        ROOT / "examples" / "thermostat_structure.pyoil", diagnostics
    )
    snake = read_model(ROOT / "examples" / "snake.pyoil", diagnostics)
    assert diagnostics.problems == []
    read_source(
        "from snakeoil import Part\n\n\nclass Car(Part):\n    speed = 3\n",
        "m.pyoil",
        diagnostics,
    )

    # Then the structure equals the stand-ins
    assert thermostat == example_model()
    assert replace(snake, state_machines=[]) == replace(
        snake_model(), state_machines=[]
    )
    # And the problem is named after the member
    assert [p.name for p in diagnostics.problems] == ["speed"]
