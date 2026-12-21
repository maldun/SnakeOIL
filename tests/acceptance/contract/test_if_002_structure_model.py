"""Contract suite of IF-002: the stand-in and the real reader obey the same rules (stage 1)."""

from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import PortDecl, SignaturePort, StructureModel
from snakeoil.reader import read_model
from tests.helpers.mocks.if_002_structure_model import example_model

EXAMPLE = (
    Path(__file__).resolve().parents[3] / "examples" / "thermostat_structure.pyoil"
)


def provider(name: str) -> StructureModel:
    return example_model() if name == "stand-in" else read_model(EXAMPLE, Diagnostics())


@pytest.mark.req("IF-002")
@pytest.mark.parametrize("name", ["stand-in", "reader"])
def test_tc_ifc_002_both_providers_obey_the_contract(name: str) -> None:
    """TC-IFC-002: same invariants for the stand-in and for the real reader.

    Example: parts in source order, every element has a line, directions are in/out.
    """
    # Given the structure model of the example from one provider
    model = provider(name)

    # When the contract invariants are checked
    # Then parts and unit types are in source order with lines
    assert [p.line for p in model.parts] == sorted(p.line for p in model.parts)
    assert [u.line for u in model.unit_types] == sorted(
        u.line for u in model.unit_types
    )
    for part in model.parts:
        assert part.line > 0
        # And members are in source order with lines
        assert [m.line for m in part.members] == sorted(m.line for m in part.members)
        for member in part.members:
            assert member.line > part.line
            if isinstance(member, PortDecl):
                assert member.direction in ("in", "out")
            if isinstance(member, SignaturePort):
                assert all(isinstance(i, tuple) and len(i) == 2 for i in member.inputs)

    # And the reader gives exactly what the stand-in promises for the example
    if name == "reader":
        assert model == example_model()
