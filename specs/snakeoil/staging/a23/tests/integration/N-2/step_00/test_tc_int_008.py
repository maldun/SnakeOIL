"""N-2 step 0: reader skeleton, the three readers as stand-ins (TC-INT-008)."""

import pytest
from tests.helpers.mocks.if_006_requirement_model import example_requirements
from tests.helpers.mocks.if_007_behavior_model import snake_model
from tests.helpers.mocks.thermostat_model import thermostat_structure


@pytest.mark.req("IF-002")
@pytest.mark.req("IF-006")
@pytest.mark.req("IF-007")
def test_tc_int_008_the_stand_in_models_fit_together() -> None:
    """TC-INT-008: every subject is a part of its structure model.

    Example: Thermostat and SnakeGame.
    """
    # Given the structure, requirement and behavior stand-ins
    thermostat, snake = thermostat_structure(), snake_model()

    # When they are put together / Then every subject is a part
    parts = {p.name for p in thermostat.parts}
    assert {r.subject for r in example_requirements().requirements} <= parts
    assert {m.subject for m in snake.state_machines} <= {p.name for p in snake.parts}
