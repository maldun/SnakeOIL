"""Tests for the owner's decisions on the slice 4 unspecified behavior (F-6).

Written first and seen red.
"""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_source
from snakeoil.writer import write_structure

HEADER = "from snakeoil import Conjugate, Out, Part, Port, PortDef, connect\n\n\n"
ROOM = (
    "class P(PortDef):\n    x: Port[Out, float]\n\n\n"  # 4-7
    "class Room(Part):\n"  # 8
    "    class A(Part):\n        p: P\n\n"  # 9-11
)


@pytest.mark.req("REQ-SRD-019")
def test_f6_a_port_connected_to_itself_is_accepted_with_a_warning() -> None:
    """F-6 (5): `connect(A.p, A.p)` is written and gives a warning naming the interface.

    Example: the interface `echo` at line 12.
    """
    # Given a part with an interface whose two ends are the same port
    source = HEADER + ROOM + "    echo = connect(A.p, A.p)\n"

    # When it is read and written
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyio", diagnostics)
    text = write_structure(model, diagnostics)

    # Then one warning is reported at the statement and the interface is written
    (problem,) = diagnostics.problems
    assert (problem.kind, problem.name, problem.line) == ("warning", "echo", 12)
    assert "same port" in problem.message
    assert "interface echo connect a.p to a.p;" in text
