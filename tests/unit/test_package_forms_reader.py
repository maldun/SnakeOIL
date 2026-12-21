"""Unit checks of the package form reader beyond the acceptance scenarios (slice 8, T-40)."""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import AttributeDef
from snakeoil.reader import read_source


def read(source: str) -> tuple[object, Diagnostics]:
    diagnostics = Diagnostics()
    return read_source(source, "m.pyoil", diagnostics), diagnostics


@pytest.mark.req("REQ-SRD-073")
def test_the_from_form_of_a_module_gives_the_qualified_name() -> None:
    """REQ-SRD-073: `from snakeoil.lib import isq` works like `import ... as isq`.

    Example: `isq.TorqueValue` is `ISQ::TorqueValue`.
    """
    # Given the from form of the module import and a member typed by it
    model, diagnostics = read(
        "from snakeoil import Part, attribute\n"
        "from snakeoil.lib import isq\n\n\n"
        "class Axle(Part):\n    torque: attribute[isq.TorqueValue]\n"
    )

    # When it is read
    # Then the member has the qualified type and nothing is reported
    assert diagnostics.problems == []
    member = model.parts[0].members[0]  # type: ignore[attr-defined]
    assert isinstance(member, AttributeDef)
    assert member.type == "ISQ::TorqueValue"


@pytest.mark.req("REQ-SRD-072")
def test_an_unknown_module_in_the_from_form_is_reported() -> None:
    """REQ-SRD-072: `from snakeoil.lib import mass` names the module in the error.

    Example: `from snakeoil.lib import mass` gives one error, and its message contains `mass`.
    """
    # Given a from import of a module that has no table entry
    _, diagnostics = read("from snakeoil.lib import mass\n")

    # When it is read
    # Then one error names it
    assert [p.kind for p in diagnostics.problems] == ["error"]
    assert "mass" in diagnostics.problems[0].message


@pytest.mark.req("REQ-SRD-078")
def test_an_alias_of_an_imported_name_is_qualified() -> None:
    """REQ-SRD-078: `Torque = TorqueValue` after a from import targets `ISQ::TorqueValue`.

    Example: after `from snakeoil.lib.isq import TorqueValue`, the alias `Torque = TorqueValue`
    has the target `ISQ::TorqueValue`.
    """
    # Given an alias of an imported library name
    model, diagnostics = read(
        "from snakeoil.lib.isq import TorqueValue\n\nTorque = TorqueValue\n"
    )

    # When it is read
    # Then the alias has the qualified target
    assert diagnostics.problems == []
    assert model.aliases[0].target == "ISQ::TorqueValue"  # type: ignore[attr-defined]
