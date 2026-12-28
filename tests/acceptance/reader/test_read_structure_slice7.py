"""Checks of the structure reader for slice 7 (N-2, N-2.1, stage 1): structure forms.

Sources are small complete files; expected line numbers are found with `line_of`, the line
of a unique snippet, so the scenarios do not depend on counting (TR-SL7-002).
"""

from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import PartDef, PartUsage, StructureModel
from snakeoil.reader import read_model, read_source

ROOT = Path(__file__).resolve().parents[3]
HEADER = (
    "from typing import Literal\n\n"
    "from snakeoil import (\n"
    "    Attribute, Many, Part, Ref, abstract, attribute, redefines, subsets\n"
    ")\n\n\n"
)


def read(body: str) -> tuple[StructureModel, Diagnostics, str]:
    source = HEADER + body
    diagnostics = Diagnostics()
    return read_source(source, "m.pyoil", diagnostics), diagnostics, source


def line_of(source: str, snippet: str) -> int:
    assert source.count(snippet) == 1, snippet
    return source[: source.index(snippet)].count("\n") + 1


def errors(diagnostics: Diagnostics) -> list[Problem]:
    return [p for p in diagnostics.problems if p.kind == "error"]


def part(model: StructureModel, name: str) -> PartDef:
    found = [p for p in model.parts if p.name == name]
    assert len(found) == 1, name
    return found[0]


def usage(model: StructureModel, owner: str, name: str) -> PartUsage:
    found = [
        m
        for m in part(model, owner).members
        if isinstance(m, PartUsage) and m.name == name
    ]
    assert len(found) == 1, name
    return found[0]


def example(name: str) -> StructureModel:
    diagnostics = Diagnostics()
    model = read_model(ROOT / "examples" / f"corpus_{name}.pyoil", diagnostics)
    assert diagnostics.problems == []
    return model


@pytest.mark.req("REQ-SRD-059")
def test_tc_srd_059_attribute_definition_members_are_read() -> None:
    """TC-SRD-059: members attribute[T] of an attribute class are members of the definition.

    Example: gear_setting (int) and accelerator_position (float) of VehicleStatus.
    """
    # Given an attribute class with two members
    # When it is read
    model, diagnostics, source = read(
        "class VehicleStatus(Attribute):\n"
        "    gear_setting: attribute[int]\n"
        "    accelerator_position: attribute[float]\n"
    )

    # Then the definition has both members with type and line, in source order
    assert diagnostics.problems == []
    (definition,) = model.attribute_types
    assert definition.name == "VehicleStatus"
    assert [(m.name, m.type, m.line) for m in definition.members] == [
        ("gear_setting", "int", line_of(source, "gear_setting")),
        ("accelerator_position", "float", line_of(source, "accelerator_position")),
    ]


@pytest.mark.req("REQ-SRD-060")
def test_tc_srd_060_an_attribute_class_can_type_an_attribute() -> None:
    """TC-SRD-060: attribute[VehicleStatus] types a member; an unknown class is an error.

    Example: `status: attribute[VehicleStatus]`, and `x: attribute[Missing]`.
    """
    # Given a part with an attribute typed by an attribute class, and another with an unknown one
    # When it is read
    model, diagnostics, source = read(
        "class VehicleStatus(Attribute):\n"
        "    gear_setting: attribute[int]\n\n\n"
        "class Vehicle(Part):\n"
        "    status: attribute[VehicleStatus]\n\n\n"
        "class Other(Part):\n"
        "    x: attribute[Missing]\n"
    )

    # Then Vehicle has the attribute typed by the class, and one error names Missing
    members = part(model, "Vehicle").members
    assert [(m.name, m.type) for m in members] == [("status", "VehicleStatus")]
    (problem,) = errors(diagnostics)
    assert "Missing" in problem.message
    assert problem.line == line_of(source, "x: attribute[Missing]")


@pytest.mark.req("REQ-SRD-061")
def test_tc_srd_061_a_ref_member_is_a_reference_part() -> None:
    """TC-SRD-061: Ref[P] gives a part usage marked as reference.

    Example: `driver: Ref[Person]` next to `eng: Engine`.
    """
    # Given a part with a reference part and an ordinary part member
    # When it is read
    model, diagnostics, source = read(
        "class Person(Part): ...\n\n\n"
        "class Engine(Part): ...\n\n\n"
        "class Vehicle(Part):\n"
        "    driver: Ref[Person]\n"
        "    eng: Engine\n"
    )

    # Then the first is marked as reference with name, type and line, the second is not
    assert diagnostics.problems == []
    driver = usage(model, "Vehicle", "driver")
    assert (driver.type, driver.reference) == ("Person", True)
    assert driver.line == line_of(source, "driver: Ref")
    assert usage(model, "Vehicle", "eng").reference is False


@pytest.mark.req("REQ-SRD-062")
def test_tc_srd_062_the_abstract_decorator_marks_a_part() -> None:
    """TC-SRD-062: @abstract gives an abstract part definition.

    Example: `@abstract class Vehicle(Part)` and `class Engine(Part)`.
    """
    # Given an abstract and an ordinary part class
    # When it is read
    model, diagnostics, _ = read(
        "@abstract\nclass Vehicle(Part): ...\n\n\nclass Engine(Part): ...\n"
    )

    # Then only the first is abstract
    assert diagnostics.problems == []
    assert part(model, "Vehicle").abstract is True
    assert part(model, "Engine").abstract is False


@pytest.mark.req("REQ-SRD-063")
def test_tc_srd_063_the_part_bases_are_the_general_types() -> None:
    """TC-SRD-063: bases that are part classes become the general types, in source order.

    Example: `class HumanDrivenPoweredVehicle(HumanDrivenVehicle, PoweredVehicle)`.
    """
    # Given a hierarchy with one part with two bases
    # When it is read
    model, diagnostics, _ = read(
        "class Vehicle(Part): ...\n\n\n"
        "class HumanDrivenVehicle(Vehicle): ...\n\n\n"
        "class PoweredVehicle(Vehicle): ...\n\n\n"
        "class HumanDrivenPoweredVehicle(HumanDrivenVehicle, PoweredVehicle): ...\n\n\n"
        "class Engine(Part): ...\n"
    )

    # Then the general types are as written, and a class with the base Part has none
    assert diagnostics.problems == []
    assert part(model, "Vehicle").general_types == []
    assert part(model, "Engine").general_types == []
    assert part(model, "HumanDrivenVehicle").general_types == ["Vehicle"]
    assert part(model, "HumanDrivenPoweredVehicle").general_types == [
        "HumanDrivenVehicle",
        "PoweredVehicle",
    ]


@pytest.mark.req("REQ-SRD-064")
def test_tc_srd_064_a_base_that_is_no_part_is_an_error() -> None:
    """TC-SRD-064: a part base next to a base that is no part class is an error.

    Example: `class X(Vehicle, int)`.
    """
    # Given a class with a part base and an int base
    # When it is read
    _, diagnostics, source = read(
        "class Vehicle(Part): ...\n\n\nclass X(Vehicle, int): ...\n"
    )

    # Then one error names the class at its line
    (problem,) = errors(diagnostics)
    assert "X" in problem.message
    assert problem.line == line_of(source, "class X(")


@pytest.mark.req("REQ-SRD-065")
def test_tc_srd_065_many_gives_the_bounds() -> None:
    """TC-SRD-065: Many[P], Many[P, Literal[n]] and Many[P, Literal[lo], Literal[hi]].

    Example: [*], [4] and [4..6]; a member without Many keeps 1 to 1.
    """
    # Given members with the three forms and a plain member
    # When it is read
    model, diagnostics, _ = read(
        "class Part1(Part): ...\n\n\n"
        "class Vehicle(Part):\n"
        "    parts: Many[Part1]\n"
        "    wheels: Many[Part1, Literal[4]]\n"
        "    cyl: Many[Part1, Literal[4], Literal[6]]\n"
        "    one: Part1\n"
    )

    # Then the bounds are 0 and unbounded (None), 4 and 4, 4 and 6, and 1 and 1
    assert diagnostics.problems == []
    got = {
        name: (u.lower, u.upper)
        for name in ("parts", "wheels", "cyl", "one")
        for u in [usage(model, "Vehicle", name)]
    }
    assert got == {
        "parts": (0, None),
        "wheels": (4, 4),
        "cyl": (4, 6),
        "one": (1, 1),
    }


@pytest.mark.req("REQ-SRD-066")
def test_tc_srd_066_wrong_multiplicities_are_errors() -> None:
    """TC-SRD-066: a lower bound above the upper one, or a bound that is no Literal, is an error.

    Example: `Many[Wheel, Literal[6], Literal[4]]` and `Many[Wheel, 4]`.
    """
    # Given two members with a wrong multiplicity and a third with a right one
    # When it is read
    model, diagnostics, source = read(
        "class Wheel(Part): ...\n\n\n"
        "class Vehicle(Part):\n"
        "    a: Many[Wheel, Literal[6], Literal[4]]\n"
        "    b: Many[Wheel, 4]\n"
        "    c: Many[Wheel, Literal[2]]\n"
    )

    # Then one error each names the member at its line
    found = {(p.line, p.message) for p in errors(diagnostics)}
    assert len(found) == 2
    lines = sorted(line for line, _ in found)
    assert lines == [line_of(source, "    a: Many"), line_of(source, "    b: Many")]
    assert any("a" in m for line, m in found if line == lines[0])
    assert any("b" in m for line, m in found if line == lines[1])
    # And the right one is read as it is
    assert (usage(model, "Vehicle", "c").lower, usage(model, "Vehicle", "c").upper) == (
        2,
        2,
    )


@pytest.mark.req("REQ-SRD-067")
def test_tc_srd_067_subsets_names_a_member_and_is_not_evaluated() -> None:
    """TC-SRD-067: `= subsets("parts")` gives the subsetted member name.

    Example: eng subsets parts; the call is only read, never run (REQ-SRD-001).
    """
    # Given a part whose member subsets another
    # When it is read
    model, diagnostics, _ = read(
        "class Engine(Part): ...\n\n\n"
        "class Vehicle(Part):\n"
        "    parts: Many[Engine]\n"
        '    eng: Engine = subsets("parts")\n'
    )

    # Then eng subsets parts
    assert diagnostics.problems == []
    assert usage(model, "Vehicle", "eng").subsets == "parts"
    assert usage(model, "Vehicle", "parts").subsets is None


@pytest.mark.req("REQ-SRD-068")
def test_tc_srd_068_subsets_of_an_unknown_member_is_an_error() -> None:
    """TC-SRD-068: subsets("parts") in a class without that member is an error.

    Example: the member eng names parts, which the class does not have.
    """
    # Given a part whose member subsets a member that does not exist
    # When it is read
    _, diagnostics, source = read(
        "class Engine(Part): ...\n\n\n"
        "class Vehicle(Part):\n"
        '    eng: Engine = subsets("parts")\n'
    )

    # Then one error names the member and the missing name at the line
    (problem,) = errors(diagnostics)
    assert "eng" in problem.message and "parts" in problem.message
    assert problem.line == line_of(source, "    eng: Engine")


@pytest.mark.req("REQ-SRD-069")
def test_tc_srd_069_redefines_names_a_member_of_a_general_type() -> None:
    """TC-SRD-069: `= redefines(Vehicle.eng)` redefines the member eng of Vehicle.

    Example: small_eng of SmallVehicle redefines eng.
    """
    # Given a part and a special part that redefines a member of it
    # When it is read
    model, diagnostics, _ = read(
        "class Engine(Part): ...\n\n\n"
        "class SmallEngine(Engine): ...\n\n\n"
        "class Vehicle(Part):\n"
        "    eng: Engine\n\n\n"
        "class SmallVehicle(Vehicle):\n"
        "    small_eng: SmallEngine = redefines(Vehicle.eng)\n"
    )

    # Then the usage redefines eng
    assert diagnostics.problems == []
    assert usage(model, "SmallVehicle", "small_eng").redefines == "eng"


@pytest.mark.req("REQ-SRD-070")
def test_tc_srd_070_redefines_of_an_unknown_member_is_an_error() -> None:
    """TC-SRD-070: the class must be a general type and have the member.

    Example: `redefines(Engine.cyl)` outside a subclass of Engine; `redefines(Vehicle.nothing)`.
    """
    # Given two redefinitions that do not fit
    # When it is read
    _, diagnostics, source = read(
        "class Cylinder(Part): ...\n\n\n"
        "class Engine(Part):\n"
        "    cyl: Cylinder\n\n\n"
        "class Vehicle(Part):\n"
        "    eng: Engine\n\n\n"
        "class Other(Part):\n"
        "    x: Cylinder = redefines(Engine.cyl)\n\n\n"
        "class Truck(Vehicle):\n"
        "    y: Engine = redefines(Vehicle.nothing)\n"
    )

    # Then one error each names the member at its line
    found = sorted(errors(diagnostics), key=lambda p: p.line)
    assert [p.line for p in found] == [
        line_of(source, "    x: Cylinder"),
        line_of(source, "    y: Engine"),
    ]
    assert "x" in found[0].message
    assert "y" in found[1].message


@pytest.mark.req("REQ-RDR-014")
def test_tc_rdr_014_the_corpus_examples_are_read_as_a_whole() -> None:
    """TC-RDR-014: the four examples are read completely, with no problem.

    Example: training 02 to 05 as in the scenario.
    """
    # Given the four examples
    # When read_model is run on each (the helper checks that there is no problem)
    parts = example("parts")
    general = example("generalization")
    subsetting = example("subsetting")
    redefinition = example("redefinition")

    # Then training 02: the attribute definition, the typed attribute, the reference part
    (status,) = parts.attribute_types
    assert [(m.name, m.type) for m in status.members] == [
        ("gear_setting", "int"),
        ("accelerator_position", "float"),
    ]
    assert usage(parts, "Vehicle", "driver").reference is True
    # And training 03: the abstract part and the general types
    assert part(general, "Vehicle").abstract is True
    assert part(general, "HumanDrivenPoweredVehicle").general_types == [
        "HumanDrivenVehicle",
        "PoweredVehicle",
    ]
    # And training 04: the collection, the subsets and the multiplicity [4]
    assert (usage(subsetting, "Vehicle", "parts").lower, None) == (0, None)
    assert usage(subsetting, "Vehicle", "parts").upper is None
    assert usage(subsetting, "Vehicle", "eng").subsets == "parts"
    assert usage(subsetting, "Vehicle", "wheels").subsets == "parts"
    wheels = usage(subsetting, "Vehicle", "wheels")
    assert (wheels.lower, wheels.upper) == (4, 4)
    # And training 05: the range and the two redefinitions
    cyl = usage(redefinition, "Engine", "cyl")
    assert (cyl.lower, cyl.upper) == (4, 6)
    assert usage(redefinition, "SmallEngine", "small_cyl").redefines == "cyl"
    assert usage(redefinition, "BigVehicle", "big_eng").redefines == "eng"


@pytest.mark.req("REQ-SRD-070")
@pytest.mark.parametrize("general", ["Car", "Sport"])
def test_tc_srd_070_an_inherited_member_may_be_named(general: str) -> None:
    """TC-SRD-070: the class may declare the member or inherit it (A-94).

    Example: `redefines(Sport.engine)`, where Sport derives from Car, which has `engine`.
    """
    # Given a class derived from Sport, which inherits engine from Car
    # When it is read, with the member named through Car or through Sport
    model, diagnostics, _ = read(
        "class Engine(Part): ...\n\n\n"
        "class V8(Engine): ...\n\n\n"
        "class Car(Part):\n"
        "    engine: Engine\n\n\n"
        "class Sport(Car): ...\n\n\n"
        "class Racer(Sport):\n"
        f"    engine: V8 = redefines({general}.engine)\n"
    )

    # Then there is no problem, and the usage redefines engine
    assert diagnostics.problems == []
    assert usage(model, "Racer", "engine").redefines == "engine"
