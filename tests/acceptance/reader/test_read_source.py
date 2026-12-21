"""Unit-level checks of the structure reader through read_source (N-2.1, stage 1).

Sources are small complete files; the expected line numbers were counted by hand
and are written next to each source (TR-SL2-002).
"""

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import (
    AttributeDef,
    PartDef,
    PartUsage,
    PortDecl,
    SignaturePort,
    UnitType,
)
from snakeoil.reader import read_source


def read(source: str) -> tuple[object, Diagnostics]:
    diagnostics = Diagnostics()
    return read_source(source, "m.pyoil", diagnostics), diagnostics


@pytest.mark.req("REQ-SRD-001")
def test_tc_srd_001_source_is_not_run() -> None:
    """TC-SRD-001: a top-level statement that would fail when run is not run.

    Example: `raise RuntimeError` at top level does not raise while reading.
    """
    # Given source with a raise statement after a part (never to be executed)
    source = "from snakeoil import Part\n\n\nclass A(Part):\n    pass\n\n\nraise RuntimeError('executed')\n"

    # When read_source is run on it
    model, _ = read(source)

    # Then it returns normally with the part A
    assert [p.name for p in model.parts] == ["A"]  # type: ignore[attr-defined]


@pytest.mark.req("REQ-SRD-002")
def test_tc_srd_002_part_class_becomes_part_with_name_and_line() -> None:
    """TC-SRD-002: a class derived from Part is a part; another class is not.

    Example: Heater at line 6.
    """
    # Given a plain class (line 4) and a part Heater (line 6)
    source = (
        "from snakeoil import Part\n\n\nclass Plain:\n    pass\n"
        "class Heater(Part):\n    pass\n"
    )

    # When read_source is run
    model, _ = read(source)

    # Then only Heater is a part, at line 6
    assert model.parts == [PartDef("Heater", 6, [])]  # type: ignore[attr-defined]


@pytest.mark.req("REQ-SRD-003")
def test_tc_srd_003_attributes_with_types_and_literal_defaults() -> None:
    """TC-SRD-003: attributes keep type and literal default; other defaults are unsupported.

    Example: `gain: attribute[float] = -1.5` has default -1.5.
    """
    # Given a part with five attributes at lines 5 to 9
    source = (
        "from snakeoil import Part, attribute\n\n\nclass A(Part):\n"
        "    width: attribute[int] = 20\n"
        '    name: attribute[str] = "a"\n'
        "    ok: attribute[bool] = True\n"
        "    gain: attribute[float] = -1.5\n"
        "    x: attribute[int]\n"
    )

    # When read_source is run
    model, diagnostics = read(source)

    # Then the five attributes have the expected types and defaults
    assert model.parts[0].members == [  # type: ignore[attr-defined]
        AttributeDef("width", "int", 20, 5),
        AttributeDef("name", "str", "a", 6),
        AttributeDef("ok", "bool", True, 7),
        AttributeDef("gain", "float", -1.5, 8),
        AttributeDef("x", "int", None, 9),
    ]
    assert diagnostics.problems == []

    # And a default that is no plain literal is reported as unsupported
    bad = source + "    y: attribute[int] = 2 * 10\n"
    _, bad_diagnostics = read(bad)
    (problem,) = bad_diagnostics.problems
    assert "unsupported" in problem.message.lower()
    assert problem.line == 10


@pytest.mark.req("REQ-SRD-004")
def test_tc_srd_004_member_typed_by_a_part_is_a_part_usage() -> None:
    """TC-SRD-004: `sensor: Sensor` is a part usage.

    Example: Thermostat has the part usage sensor of type Sensor at line 9.
    """
    # Given the parts Sensor (line 4) and Thermostat (line 8) with a member at line 9
    source = (
        "from snakeoil import Part\n\n\nclass Sensor(Part):\n    pass\n\n\n"
        "class Thermostat(Part):\n    sensor: Sensor\n"
    )

    # When read_source is run
    model, _ = read(source)

    # Then Thermostat has the part usage
    assert model.parts[1].members == [PartUsage("sensor", "Sensor", 9)]  # type: ignore[attr-defined]


@pytest.mark.req("REQ-SRD-005")
def test_tc_srd_005_declarative_ports_have_direction_and_type() -> None:
    """TC-SRD-005: Port[In, bool] and Port[Out, Celsius] are ports.

    Example: directions are the words "in" and "out".
    """
    # Given a part with two ports at lines 9 and 10
    source = (
        "from snakeoil import Part, Port, In, Out\n\n\nclass Celsius(float):\n    pass\n\n\n"
        "class A(Part):\n    a: Port[In, bool]\n    b: Port[Out, Celsius]\n"
    )

    # When read_source is run
    model, _ = read(source)

    # Then both ports are read with direction and type
    assert model.parts[0].members == [  # type: ignore[attr-defined]
        PortDecl("a", "in", "bool", 9),
        PortDecl("b", "out", "Celsius", 10),
    ]


@pytest.mark.req("REQ-SRD-006")
def test_tc_srd_006_signature_port_has_inputs_and_output() -> None:
    """TC-SRD-006: a decorated function is a port; self is no input; the body is ignored.

    Example: `status(self, setpoint: Celsius, limit: float) -> Celsius`.
    """
    # Given a part with a signature port; its def is at line 10 (decorator at line 9)
    source = (
        "from snakeoil import Part, port\n\n\nclass Celsius(float):\n    pass\n\n\n"
        "class A(Part):\n    @port\n"
        "    def status(self, setpoint: Celsius, limit: float) -> Celsius:\n"
        "        raise NotImplementedError\n"
    )

    # When read_source is run
    model, diagnostics = read(source)

    # Then inputs are setpoint and limit, the output is Celsius, at line 10
    assert model.parts[0].members == [  # type: ignore[attr-defined]
        SignaturePort(
            "status", [("setpoint", "Celsius"), ("limit", "float")], "Celsius", 10
        )
    ]
    assert diagnostics.problems == []


@pytest.mark.req("REQ-SRD-007")
def test_tc_srd_007_classes_derived_from_scalars_are_unit_types() -> None:
    """TC-SRD-007: `class Celsius(float)` is a unit type of float.

    Example: Name(str) is a unit type of str.
    """
    # Given two unit types at lines 1 and 5
    source = "class Celsius(float):\n    pass\n\n\nclass Name(str):\n    pass\n"

    # When read_source is run
    model, _ = read(source)

    # Then both are unit types with their base
    assert model.unit_types == [  # type: ignore[attr-defined]
        UnitType("Celsius", "float", 1),
        UnitType("Name", "str", 5),
    ]


@pytest.mark.req("REQ-SRD-008")
def test_tc_srd_008_source_order_is_kept() -> None:
    """TC-SRD-008: parts and members stay in the order of the file.

    Example: Zed before Alpha, member b before a.
    """
    # Given parts Zed (members b, a) and Alpha, in this order
    source = (
        "from snakeoil import Part, attribute\n\n\nclass Zed(Part):\n"
        "    b: attribute[int]\n    a: attribute[int]\n\n\nclass Alpha(Part):\n    pass\n"
    )

    # When read_source is run
    model, _ = read(source)

    # Then the order is Zed, Alpha and b, a
    assert [p.name for p in model.parts] == ["Zed", "Alpha"]  # type: ignore[attr-defined]
    assert [m.name for m in model.parts[0].members] == ["b", "a"]  # type: ignore[attr-defined]


@pytest.mark.req("REQ-SRD-009")
def test_tc_srd_009_syntax_error_has_line_and_column() -> None:
    """TC-SRD-009: the first syntax error is reported with line and column.

    Example: missing colon after `class A(Part)`: line 4, column 14 (13 characters + 1).
    """
    # Given source with the missing colon at line 4
    source = "from snakeoil import Part\n\n\nclass A(Part)\n    pass\n"

    # When read_source is run
    _, diagnostics = read(source)

    # Then one error at line 4 column 14 is reported
    (problem,) = diagnostics.problems
    assert (problem.kind, problem.line, problem.column) == ("error", 4, 14)


@pytest.mark.req("REQ-SRD-010")
def test_tc_srd_010_member_without_annotation_names_member_and_line() -> None:
    """TC-SRD-010: `x = 5` is an error naming x at its line.

    Example: line 5.
    """
    # Given a part with `x = 5` at line 5
    source = "from snakeoil import Part\n\n\nclass A(Part):\n    x = 5\n"

    # When read_source is run
    _, diagnostics = read(source)

    # Then the error names x at line 5
    (problem,) = diagnostics.problems
    assert (problem.kind, problem.name, problem.line) == ("error", "x", 5)


@pytest.mark.req("REQ-SRD-011")
def test_tc_srd_011_unknown_type_is_named_known_types_are_accepted() -> None:
    """TC-SRD-011: an unknown type is an error; types defined later in the file are known.

    Example: `attribute[Foo]` fails; `attribute[Later]` with Later defined below is fine.
    """
    # Given an attribute of the unknown type Foo
    unknown = "from snakeoil import Part, attribute\n\n\nclass A(Part):\n    x: attribute[Foo]\n"
    # And one whose type is defined later in the file
    later = unknown.replace("Foo", "Later") + "\n\nclass Later(float):\n    pass\n"

    # When read_source is run on both
    _, bad = read(unknown)
    _, good = read(later)

    # Then the first reports Foo and the second reports nothing
    assert [(p.kind, p.name) for p in bad.problems] == [("error", "Foo")]
    assert good.problems == []


@pytest.mark.req("REQ-SRD-012")
def test_tc_srd_012_only_unsupported_statements_are_reported() -> None:
    """TC-SRD-012: an if statement is unsupported; pass and a docstring are fine.

    Example: three parts; only the first draws an error, at line 5.
    """
    # Given three parts: one with an if (line 5), one with pass, one with a docstring
    source = (
        "from snakeoil import Part\n\n\nclass A(Part):\n    if True:\n        pass\n\n\n"
        'class B(Part):\n    pass\n\n\nclass C(Part):\n    """Only a docstring."""\n'
    )

    # When read_source is run
    _, diagnostics = read(source)

    # Then exactly one unsupported error at line 5 is reported
    (problem,) = diagnostics.problems
    assert problem.kind == "error"
    assert "unsupported" in problem.message.lower()
    assert problem.line == 5
