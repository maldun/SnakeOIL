"""A-23: the A-11 reading behaviour as protected checks (TC-SRD-023 to 029, finding F-13)."""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import StructureModel
from snakeoil.reader import read_source
from snakeoil.writer import write_structure

HEADER = "from snakeoil import Conjugate, Out, Part, Port, PortDef, connect\n\n\n"
PORT = "class P(PortDef):\n    x: Port[Out, float]\n\n\n"  # lines 4-7
ROOM = PORT + "class Room(Part):\n    class A(Part):\n        p: P\n\n"  # 8-11


def read(source: str) -> tuple[StructureModel, Diagnostics]:
    diagnostics = Diagnostics()
    return read_source(source, "m.pyoil", diagnostics), diagnostics


def found(diagnostics: Diagnostics) -> list[tuple[str, str, int]]:
    return [(p.kind, p.name, p.line) for p in diagnostics.problems]


@pytest.mark.req("REQ-SRD-020")
@pytest.mark.parametrize(
    ("body", "name", "line"),
    [
        ("    early = connect(A.p, A.p)\n    class A(Part):\n        p: P\n", "A.p", 9),
        (
            (
                "    class Outer(Part):\n        class Inner(Part):\n            p: P\n\n"
                "    deep = connect(Outer.Inner.p, Outer.Inner.p)\n"
            ),
            "Outer.Inner.p",
            13,
        ),
    ],
    ids=["before its part", "too deep"],
)
def test_tc_srd_023_interface_ends_are_direct_nested_parts_that_come_first(
    body: str, name: str, line: int
) -> None:
    """TC-SRD-023: one error per end, no interface.

    Example: the connect at line 9 before class A.
    """
    # Given a part with a bad connect / When it is read
    model, diagnostics = read(HEADER + PORT + "class Room(Part):\n" + body)

    # Then one error per end at the statement and no interface
    assert found(diagnostics) == [("error", name, line)] * 2
    assert not any(type(m).__name__ == "Interface" for m in model.parts[0].members)


@pytest.mark.req("REQ-SRD-023")
def test_tc_srd_024_a_nested_class_with_keywords_is_no_part_usage() -> None:
    """TC-SRD-024: `class E(Part, metaclass=type)` is an error.

    Example: E at line 5.
    """
    # Given such a nested class / When it is read
    _, diagnostics = read(
        HEADER + "class Con(Part):\n    class E(Part, metaclass=type): ...\n"
    )

    # Then one error names E
    assert found(diagnostics) == [("error", "E", 5)]


@pytest.mark.req("REQ-SRD-024")
@pytest.mark.parametrize(
    "statement", ["a, b = connect(A.p, A.p)", "c = snakeoil.connect(A.p, A.p)"]
)
def test_tc_srd_025_a_malformed_interface_statement(statement: str) -> None:
    """TC-SRD-025: one error at the statement; the dotted form is told to use connect.

    Example: the statement at line 12.
    """
    # Given a part with a malformed statement / When it is read
    _, diagnostics = read(HEADER + ROOM + f"    {statement}\n")

    # Then one error at its line
    (problem,) = diagnostics.problems
    assert (problem.kind, problem.line) == ("error", 12)
    if "snakeoil." in statement:
        assert "connect" in problem.message


@pytest.mark.req("REQ-SRD-025")
def test_tc_srd_026_a_port_connected_to_itself() -> None:
    """TC-SRD-026: a warning, and the interface is written.

    Example: `echo` at line 12.
    """
    # Given the interface echo / When it is read and written
    model, diagnostics = read(HEADER + ROOM + "    echo = connect(A.p, A.p)\n")
    text = write_structure(model, diagnostics)

    # Then one warning and the interface in the text
    assert found(diagnostics) == [("warning", "echo", 12)]
    assert "interface echo connect A.p to A.p;" in text


@pytest.mark.req("REQ-SRD-026")
def test_tc_srd_027_a_connect_outside_a_part_class() -> None:
    """TC-SRD-027: an error naming the statement.

    Example: `x` at line 12.
    """
    # Given a connect at the top level / When it is read
    _, diagnostics = read(HEADER + ROOM + "x = connect(Room.A.p, Room.A.p)\n")

    # Then one error names x
    assert found(diagnostics) == [("error", "x", 12)]


@pytest.mark.req("REQ-SRD-027")
@pytest.mark.req("REQ-SRD-129")
def test_tc_srd_028_ignored_top_level_statements() -> None:
    """TC-SRD-028: warnings for an assignment, a call and an unmarked function.

    Example: lines 4, 5 and 6.
    """
    # Given a file with ignored and allowed statements
    source = (
        '"""Docstring."""\nimport typing\nfrom snakeoil import Part\ny = 5\n'
        'print("hi")\ndef helper() -> int:\n    return 1\n'
    )

    # When it is read
    _, diagnostics = read(source)

    # Then exactly the three warnings; the last is that of the function (REQ-SRD-129)
    assert [(p.kind, p.line) for p in diagnostics.problems] == [
        ("warning", 4),
        ("warning", 5),
        ("warning", 6),
    ]
    assert diagnostics.problems[-1].name == "helper"


@pytest.mark.req("REQ-SRD-028")
def test_tc_srd_029_a_default_on_a_port_definition_feature() -> None:
    """TC-SRD-029: an error naming the feature.

    Example: `a` at line 5.
    """
    # Given a feature with a default / When it is read
    _, diagnostics = read(
        HEADER + "class Pp(PortDef):\n    a: Port[Out, float] = 1.0\n"
    )

    # Then one error names a
    assert found(diagnostics) == [("error", "a", 5)]
