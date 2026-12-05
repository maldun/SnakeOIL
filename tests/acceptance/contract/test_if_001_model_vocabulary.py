"""Contract suite of IF-001: the mock vocabulary and the real package obey the same rules."""

from types import ModuleType

import pytest

import snakeoil
from tests.helpers.mocks import if_001_model_vocabulary as stand_in

NAMES = ("Part", "Port", "Requirement", "StateMachine", "implies", "always")


@pytest.mark.req("IF-001")
@pytest.mark.parametrize("provider", [stand_in, snakeoil], ids=["mock", "real"])
def test_tc_ifc_001_both_vocabularies_obey_the_contract(provider: ModuleType) -> None:
    """TC-IFC-001: the names are there and usable.

    Example: `class Lamp(Part)`.
    """
    # Given a provider of the vocabulary / When its names are used
    # Then all of them exist
    assert [n for n in NAMES if not hasattr(provider, n)] == []
    # And a class can derive from the base classes
    for name in ("Part", "Requirement", "StateMachine"):
        base = getattr(provider, name)
        assert issubclass(type("Model", (base,), {}), base)
    # And the two functions can be called
    assert provider.implies(True, True) is True
    assert provider.always(True) is True
