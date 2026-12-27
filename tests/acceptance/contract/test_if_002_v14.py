"""IF-002 v14: what a member replaces (A-92)."""

import pytest

from snakeoil import model
from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_source
from snakeoil.writer import write_structure

SOURCE = (
    "from snakeoil import Part, attribute\n\n\n"
    "class G(Part):\n    x: attribute[float]\n\n\n"
    "class L(G):\n    x: attribute[float]\n"
)


@pytest.mark.req("REQ-SRD-138")
def test_tc_srd_138_the_reader_records_what_is_replaced() -> None:
    """TC-SRD-138: the member of `L` replaces the one of `G`.

    Example: `replaces == ["G"]`, and empty for the member of `G`.
    """
    # Given a general class and a derived one with the same member
    diagnostics = Diagnostics()

    # When it is read
    read = read_source(SOURCE, "m.pyoil", diagnostics)

    # Then only the derived member records the general type
    assert not diagnostics.problems
    general, derived = read.parts
    assert general.members[0].replaces == []  # type: ignore[union-attr]
    assert derived.members[0].replaces == ["G"]  # type: ignore[union-attr]


@pytest.mark.req("REQ-SWR-072")
def test_tc_swr_091_the_writer_writes_one_and_two_replaced_types() -> None:
    """TC-SWR-091: `:>> x` for one type, `:>> A::x, B::x` for two.

    Example: `attribute :>> A::x, B::x : Real;`.
    """
    # Given a part with one member that replaces one type, one that replaces two
    one = model.AttributeDef("x", "float", None, 3, replaces=["A"])
    two = model.AttributeDef("y", "float", None, 4, replaces=["A", "B"])
    part = model.PartDef("L", 2, [one, two], general_types=["A", "B"])

    # When it is written
    text = write_structure(model.StructureModel("m", [], [part]), Diagnostics())

    # Then both forms are written
    lines = text.splitlines()
    assert "        attribute :>> x : Real;" in lines
    assert "        attribute :>> A::y, B::y : Real;" in lines
