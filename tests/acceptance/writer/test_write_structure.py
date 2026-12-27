"""Checks of the structure writer through write_structure (N-3, N-3.1, stage 1).

The writer is built against the stand-in of IF-002 (tests/helpers/mocks), not
against the reader. Expected SysML lines are asserted as exact strings (TR-SL2-003).
"""

from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import (
    AttributeDef,
    PartDef,
    PartUsage,
    PortDecl,
    SignaturePort,
    StructureModel,
    UnitType,
)
from snakeoil.writer import write_structure
from tests.helpers.mocks.if_002_structure_model import example_model

GOLDEN = (
    Path(__file__).resolve().parents[2]
    / "helpers"
    / "golden"
    / "thermostat_structure.sysml"
)


def write(model: StructureModel) -> tuple[str, Diagnostics]:
    diagnostics = Diagnostics()
    return write_structure(model, diagnostics), diagnostics


def one_part(*members: object, name: str = "Heater") -> StructureModel:
    return StructureModel("m", [], [PartDef(name, 1, list(members))])  # type: ignore[arg-type]


@pytest.mark.req("REQ-WRT-001")
def test_tc_wrt_001_example_is_written_as_a_package_with_part_definitions() -> None:
    """TC-WRT-001: the example gives a package with one definition per part.

    Example: `package ThermostatStructure {` and `part def Heater {`.
    """
    # Given the structure model of the example
    # When write_structure is run on it
    text, _ = write(example_model())

    # Then the text starts with the package line and defines every part
    assert text.startswith("package thermostat_structure {")
    for part in ("TemperatureSensor", "Heater", "Thermostat"):
        assert f"    part def {part} {{" in text


@pytest.mark.req("REQ-WRT-002")
def test_tc_wrt_002_same_model_gives_the_same_text() -> None:
    """TC-WRT-002: writing twice gives identical text.

    Example: two runs on one model.
    """
    # Given one structure model
    model = example_model()

    # When it is written twice
    first, _ = write(model)
    second, _ = write(model)

    # Then the texts are not empty and identical
    assert first
    assert first == second


@pytest.mark.req("REQ-SWR-001")
def test_tc_swr_001_package_is_named_after_the_module() -> None:
    """TC-SWR-001: module thermostat_structure gives package ThermostatStructure.

    Example: upper camel case.
    """
    # Given a model from the module thermostat_structure
    model = StructureModel("thermostat_structure", [], [PartDef("A", 1, [])])

    # When it is written
    text, _ = write(model)

    # Then the first line is the package line
    assert text.splitlines()[0] == "package thermostat_structure {"


@pytest.mark.req("REQ-SWR-002")
def test_tc_swr_002_scalar_import_is_the_first_line_inside_the_package() -> None:
    """TC-SWR-002: the import comes right after the package line.

    Example: `    private import ScalarValues::*;`.
    """
    # Given a model with one part
    # When it is written
    text, _ = write(one_part())

    # Then line 2 is the import
    assert text.splitlines()[1] == "    private import ScalarValues::*;"


@pytest.mark.req("REQ-SWR-003")
def test_tc_swr_003_scalar_types_are_mapped() -> None:
    """TC-SWR-003: int, float, bool, str become Integer, Real, Boolean, String.

    Example: `attribute b : Real;`.
    """
    # Given a part with one attribute of each scalar type
    part = one_part(
        AttributeDef("a", "int", None, 2),
        AttributeDef("b", "float", None, 3),
        AttributeDef("c", "bool", None, 4),
        AttributeDef("d", "str", None, 5),
    )

    # When it is written
    text, _ = write(part)

    # Then the four types are mapped
    for line in (
        "        attribute a : Integer;",
        "        attribute b : Real;",
        "        attribute c : Boolean;",
        "        attribute d : String;",
    ):
        assert line in text.splitlines()


@pytest.mark.req("REQ-SWR-004")
def test_tc_swr_004_part_becomes_part_definition() -> None:
    """TC-SWR-004: a part is a part definition of the same name.

    Example: `part def Heater {` ... `}`.
    """
    # Given a model with the part Heater
    # When it is written
    text, _ = write(one_part())

    # Then there is a part definition with its closing brace
    lines = text.splitlines()
    assert "    part def Heater {" in lines
    assert lines[lines.index("    part def Heater {") + 1] == "    }"


@pytest.mark.req("REQ-SWR-005")
def test_tc_swr_005_part_typed_member_becomes_part_usage() -> None:
    """TC-SWR-005: `sensor: Sensor` is a part usage.

    Example: `        part sensor : Sensor;`.
    """
    # Given a part Thermostat with the part usage sensor of type Sensor
    model = one_part(PartUsage("sensor", "Sensor", 2), name="Thermostat")

    # When it is written
    text, _ = write(model)

    # Then the usage line is inside the part definition
    assert "        part sensor : Sensor;" in text.splitlines()


@pytest.mark.req("REQ-SWR-006")
def test_tc_swr_006_attribute_defaults_are_written_as_sysml_literals() -> None:
    """TC-SWR-006: int and float as written, bool as true/false, str in quotes.

    Example: `attribute ok : Boolean default = true;`.
    """
    # Given a part with four attributes with defaults
    part = one_part(
        AttributeDef("width", "int", 20, 2),
        AttributeDef("gain", "float", -1.5, 3),
        AttributeDef("ok", "bool", True, 4),
        AttributeDef("name", "str", 'a"b', 5),
    )

    # When it is written
    text, _ = write(part)

    # Then the lines carry the SysML literal forms
    lines = text.splitlines()
    assert "        attribute width : Integer default = 20;" in lines
    assert "        attribute gain : Real default = -1.5;" in lines
    assert "        attribute ok : Boolean default = true;" in lines
    assert '        attribute name : String default = "a\\"b";' in lines


@pytest.mark.req("REQ-SWR-007")
def test_tc_swr_007_member_names_are_lower_camel_case_type_names_unchanged() -> None:
    """TC-SWR-007: max_safe becomes maxSafe; the type Speed stays Speed.

    Example: `part theSpeed : Speed;`.
    """
    # Given members max_safe (int) and the_speed (typed by Speed)
    part = one_part(
        AttributeDef("max_safe", "int", None, 2), PartUsage("the_speed", "Speed", 3)
    )

    # When it is written
    text, _ = write(part)

    # Then the member names are camel case and the type name is unchanged
    lines = text.splitlines()
    assert "        attribute max_safe : Integer;" in lines
    assert "        part the_speed : Speed;" in lines


@pytest.mark.req("REQ-SWR-008")
def test_tc_swr_008_declarative_port_becomes_port_definition_and_usage() -> None:
    """TC-SWR-008: power_on of Heater gives HeaterPowerOnPort before the part.

    Example: `in powerOn : Boolean;` inside the port definition.
    """
    # Given a part Heater with the declarative port power_on, In, bool
    model = one_part(PortDecl("power_on", "in", "bool", 2))

    # When it is written
    text, _ = write(model)

    # Then the port definition, its feature and the usage are written
    lines = text.splitlines()
    assert "    port def Heater_power_on_Port {" in lines
    assert "        in power_on : Boolean;" in lines
    assert "        port power_on : Heater_power_on_Port;" in lines
    # And the port definition comes before the part definition
    assert lines.index("    port def Heater_power_on_Port {") < lines.index(
        "    part def Heater {"
    )


@pytest.mark.req("REQ-SWR-009")
def test_tc_swr_009_signature_port_has_in_features_and_one_out_feature() -> None:
    """TC-SWR-009: inputs become in features, the output becomes `out result`.

    Example: `status(setpoint: Celsius) -> Celsius`.
    """
    # Given a part Heater with the signature port status(setpoint: Celsius) -> Celsius
    model = one_part(SignaturePort("status", [("setpoint", "Celsius")], "Celsius", 2))

    # When it is written
    text, _ = write(model)

    # Then the port definition has the in feature and the out feature
    lines = text.splitlines()
    start = lines.index("    port def Heater_status_Port {")
    assert lines[start + 1 : start + 4] == [
        "        in setpoint : Celsius;",
        "        out result : Celsius;",
        "    }",
    ]
    # And the part has the port usage
    assert "        port status : Heater_status_Port;" in lines


@pytest.mark.req("REQ-SWR-010")
def test_tc_swr_010_unit_type_is_an_attribute_definition_of_its_base() -> None:
    """TC-SWR-010: Celsius(float) becomes `attribute def Celsius :> Real;`.

    Example: written before the first part.
    """
    # Given a unit type Celsius with base float and one part
    model = StructureModel(
        "m", [UnitType("Celsius", "float", 1)], [PartDef("A", 5, [])]
    )

    # When it is written
    text, _ = write(model)

    # Then the definition is there and comes before the first part definition
    lines = text.splitlines()
    assert "    attribute def Celsius :> Real;" in lines
    assert lines.index("    attribute def Celsius :> Real;") < lines.index(
        "    part def A {"
    )


@pytest.mark.req("REQ-SWR-011")
def test_tc_swr_011_layout_equals_the_golden_file() -> None:
    """TC-SWR-011: the example is written byte-identical to the golden file.

    Example: four-space indent, LF line ends, one blank line between definitions.
    """
    # Given the structure model of the example and the golden file
    # When it is written
    text, _ = write(example_model())

    # Then the text equals the golden file byte for byte
    assert text.encode() == GOLDEN.read_bytes()


@pytest.mark.req("REQ-SWR-012")
def test_tc_swr_012_reserved_member_name_is_warned_not_refused() -> None:
    """TC-SWR-012: a member called start gives a warning and is still written.

    Example: `attribute start : Integer;` plus a warning.
    """
    # Given a part with a member called start
    model = one_part(AttributeDef("start", "int", None, 2))

    # When it is written with a Diagnostics
    text, diagnostics = write(model)

    # Then a warning names start
    assert [(p.kind, p.name) for p in diagnostics.problems] == [("warning", "start")]
    # And the text is still written
    assert "        attribute start : Integer;" in text.splitlines()
