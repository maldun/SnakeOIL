"""Contract suite of IF-006: the stand-in and the real reader obey the same rules (stage 1)."""

from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import RequirementModel
from snakeoil.reader import read_model, read_requirements
from tests.helpers.mocks.if_006_requirement_model import example_requirements

EXAMPLE = Path(__file__).resolve().parents[3] / "examples" / "thermostat.pyoil"


def provider(name: str) -> RequirementModel:
    if name == "stand-in":
        return example_requirements()
    diagnostics = Diagnostics()
    structure = read_model(EXAMPLE, diagnostics)
    return read_requirements(EXAMPLE.read_text(), str(EXAMPLE), structure, diagnostics)


@pytest.mark.req("IF-006")
@pytest.mark.parametrize("name", ["stand-in", "reader"])
def test_tc_ifc_006_both_providers_obey_the_contract(name: str) -> None:
    """TC-IFC-006: same invariants for the stand-in and for the real reader.

    Example: requirements in source order with line, id, name and a parameter name.
    """
    # Given the requirement model of the example from one provider
    model = provider(name)

    # When the contract invariants are checked
    # Then the requirements are in source order with lines
    assert [r.line for r in model.requirements] == sorted(
        r.line for r in model.requirements
    )
    for requirement in model.requirements:
        # And each has id, name, subject and parameter
        assert (
            requirement.id
            and requirement.name
            and requirement.subject
            and requirement.parameter
        )
        assert requirement.line > 0

    # And the reader gives exactly what the stand-in promises for the example
    if name == "reader":
        assert model == example_requirements()
