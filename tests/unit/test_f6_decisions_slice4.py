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


@pytest.mark.req("REQ-SRD-025")
def test_f6_a_port_connected_to_itself_is_accepted_with_a_warning() -> None:
    """F-6 (5): `connect(A.p, A.p)` is written and gives a warning naming the interface.

    Example: the interface `echo` at line 12.
    """
    # Given a part with an interface whose two ends are the same port
    source = HEADER + ROOM + "    echo = connect(A.p, A.p)\n"

    # When it is read and written
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyoil", diagnostics)
    text = write_structure(model, diagnostics)

    # Then one warning is reported at the statement and the interface is written
    (problem,) = diagnostics.problems
    assert (problem.kind, problem.name, problem.line) == ("warning", "echo", 12)
    assert "same port" in problem.message
    assert "interface echo connect A.p to A.p;" in text


@pytest.mark.req("REQ-SRD-026")
def test_f6_a_connect_outside_a_part_class_is_an_error() -> None:
    """F-6 (6): a top-level `x = connect(...)` is an error, not silently dropped.

    Example: the statement at line 12.
    """
    # Given a model with a connect at the top level
    source = HEADER + ROOM + "x = connect(Room.A.p, Room.A.p)\n"

    # When it is read
    diagnostics = Diagnostics()
    read_source(source, "m.pyoil", diagnostics)

    # Then one error names the interface and says where it belongs
    (problem,) = diagnostics.problems
    assert (problem.kind, problem.name, problem.line) == ("error", "x", 12)
    assert "part class" in problem.message


@pytest.mark.req("REQ-SRD-027")
@pytest.mark.req("REQ-SRD-129")
def test_f6_other_top_level_statements_give_a_warning() -> None:
    """F-6 (6): an assignment, a call or an unmarked function is left out with a warning.

    Example: `y = 5` at line 4, `print("hi")` at line 5 and `helper` at line 6.
    """
    # Given a model with statements and a function that are no part of it
    source = (
        '"""Docstring."""\n'  # 1
        "import typing\n"  # 2 (allowed; a foreign import warns, REQ-SRD-093)
        "from snakeoil import Part\n"  # 3
        "y = 5\n"  # 4
        'print("hi")\n'  # 5
        "def helper() -> int:\n    return 1\n"  # 6-7
    )

    # When it is read
    diagnostics = Diagnostics()
    read_source(source, "m.pyoil", diagnostics)

    # Then each gets a warning at its line
    assert [(p.kind, p.line) for p in diagnostics.problems] == [
        ("warning", 4),
        ("warning", 5),
        ("warning", 6),
    ]
    assert all("ignored" in p.message for p in diagnostics.problems[:2])
    assert "left out" in diagnostics.problems[2].message


@pytest.mark.req("REQ-SRD-020")
def test_f6_a_connect_before_its_nested_parts_is_an_error() -> None:
    """F-6 (1): an interface end must name a nested part that comes earlier in the class.

    Example: `early = connect(A.p, A.p)` at line 9, before class A at line 10.
    """
    # Given a part whose connect comes before the nested part
    source = (
        HEADER
        + "class P(PortDef):\n    x: Port[Out, float]\n\n\n"  # 4-7
        + "class Room(Part):\n"  # 8
        + "    early = connect(A.p, A.p)\n"  # 9
        + "    class A(Part):\n        p: P\n"  # 10-11
    )

    # When it is read
    diagnostics = Diagnostics()
    model = read_source(source, "m.pyoil", diagnostics)

    # Then the ends are errors and Room has no interface
    assert [(p.kind, p.name, p.line) for p in diagnostics.problems] == [
        ("error", "A.p", 9),
        ("error", "A.p", 9),
    ]
    assert [type(m).__name__ for m in model.parts[0].members] == ["NestedPart"]


@pytest.mark.req("REQ-SRD-020")
def test_f6_an_end_deeper_than_one_nested_part_is_an_error() -> None:
    """F-6 (2): only a direct nested part and its port can be an end; `Outer.Inner.p` is not.

    Example: `deep = connect(Outer.Inner.p, Outer.Inner.p)` at line 14.
    """
    # Given a part with a part nested two levels deep and a connect over the path
    source = (
        HEADER
        + "class P(PortDef):\n    x: Port[Out, float]\n\n\n"  # 4-7
        + "class Room(Part):\n"  # 8
        + "    class Outer(Part):\n"  # 9
        + "        class Inner(Part):\n            p: P\n\n"  # 10-12
        + "    deep = connect(Outer.Inner.p, Outer.Inner.p)\n"  # 13
    )

    # When it is read
    diagnostics = Diagnostics()
    read_source(source, "m.pyoil", diagnostics)

    # Then each end is an error that asks for Part.port
    assert [(p.kind, p.line) for p in diagnostics.problems] == [
        ("error", 13),
        ("error", 13),
    ]
    assert all("Part.port" in p.message for p in diagnostics.problems)


@pytest.mark.req("REQ-SWR-008")
def test_f6_port_definitions_of_nested_ports_are_named_by_the_owner_path() -> None:
    """F-6 (4): a nested port's definition is named owner path + port + Port; usage names start lower-case.

    Example: `HeaterCoilPowerOnPort` for power_on in Coil of Heater; the nested part Spot is `spot`.
    """
    # Given a part Heater with the nested parts Coil (a declarative port) and Spot
    source = (
        "from snakeoil import In, Part, Port\n\n\n"
        "class Heater(Part):\n"
        "    class Coil(Part):\n        power_on: Port[In, bool]\n\n"
        "    class Spot(Part): ...\n"
    )

    # When it is read and written
    diagnostics = Diagnostics()
    text = write_structure(read_source(source, "m.pyoil", diagnostics), diagnostics)

    # Then the definition, its use and the usage names are as in the scenario
    assert diagnostics.problems == []
    assert (
        "    port def Heater_Coil_power_on_Port {\n        in power_on : Boolean;\n"
        in text
    )
    assert "            port power_on : Heater_Coil_power_on_Port;\n" in text
    assert "        part Coil {\n" in text
    assert "        part Spot {\n" in text
