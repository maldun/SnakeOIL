"""Contract suite of IF-007: the mock state machines and those of the real reader agree."""

from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import StructureModel
from snakeoil.reader import read_model
from tests.helpers.mocks.if_007_behavior_model import snake_model

EXAMPLE = Path(__file__).resolve().parents[3] / "examples" / "snake.pyoil"


def provide(provider: str) -> StructureModel:
    if provider == "mock":
        return snake_model()
    diagnostics = Diagnostics()
    model = read_model(EXAMPLE, diagnostics)
    assert diagnostics.problems == []
    return model


@pytest.mark.req("IF-007")
@pytest.mark.parametrize("provider", ["mock", "real"])
def test_tc_ifc_007_both_behavior_models_obey_the_contract(provider: str) -> None:
    """TC-IFC-007: machines with subject, states and transitions in source order.

    Example: GameFlow with Idle, Running, Over.
    """
    # Given the model of a provider
    model = provide(provider)
    parts = {p.name for p in model.parts}

    # Then each machine is complete
    assert model.state_machines
    for machine in model.state_machines:
        assert machine.name and machine.line > 0
        assert machine.subject in parts
        names = [s.name for s in machine.states]
        assert sum(s.initial for s in machine.states) == 1
        assert all(t.source in names and t.target in names for t in machine.transitions)
        for items in (machine.states, machine.transitions):
            assert [i.line for i in items] == sorted(i.line for i in items)
    # And the real list equals the stand-in's
    assert model.state_machines == snake_model().state_machines
