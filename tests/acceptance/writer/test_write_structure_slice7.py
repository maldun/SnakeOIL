"""Checks of the structure writer for slice 7 (N-3, N-3.1, stage 1): structure forms.

The writer is built against hand-made structure models (IF-002 v5), not against the reader.
Expected SysML lines are asserted as exact strings (TR-SL7-003).
"""

from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.model import (
    AttributeDef,
    AttributeType,
    PartDef,
    PartUsage,
    StructureModel,
)
from snakeoil.writer import write_structure

GOLDEN = Path(__file__).resolve().parents[2] / "helpers" / "golden"


def write(model: StructureModel) -> str:
    diagnostics = Diagnostics()
    text = write_structure(model, diagnostics)
    assert diagnostics.problems == []
    return text


def empty(*names: str) -> list[PartDef]:
    return [PartDef(name, i + 1) for i, name in enumerate(names)]


@pytest.mark.req("REQ-SWR-037")
def test_tc_swr_041_attribute_definition_members() -> None:
    """TC-SWR-041: the members of an attribute definition are attribute usages inside it.

    Example: `attribute def VehicleStatus` with gearSetting and acceleratorPosition.
    """
    # Given an attribute definition with two members
    model = StructureModel(
        "m",
        attribute_types=[
            AttributeType(
                "VehicleStatus",
                1,
                [
                    AttributeDef("gear_setting", "int", None, 2),
                    AttributeDef("accelerator_position", "float", None, 3),
                ],
            )
        ],
    )

    # When it is written
    text = write(model)

    # Then the members stand one step deeper, in order
    assert (
        "    attribute def VehicleStatus {\n"
        "        attribute gear_setting : Integer;\n"
        "        attribute accelerator_position : Real;\n"
        "    }\n"
    ) in text


@pytest.mark.req("REQ-SWR-038")
def test_tc_swr_042_reference_part_usages() -> None:
    """TC-SWR-042: a reference part usage is written `ref part`.

    Example: `ref part driver : Person;` next to `part eng : Engine;`.
    """
    # Given a part with an ordinary and a reference part usage
    vehicle = PartDef(
        "Vehicle",
        3,
        [
            PartUsage("eng", "Engine", 4),
            PartUsage("driver", "Person", 5, reference=True),
        ],
    )
    model = StructureModel("m", parts=[*empty("Engine", "Person"), vehicle])

    # When it is written
    text = write(model)

    # Then both lines are inside the part definition
    assert (
        "    part def Vehicle {\n"
        "        part eng : Engine;\n"
        "        ref part driver : Person;\n"
        "    }\n"
    ) in text


@pytest.mark.req("REQ-SWR-039")
def test_tc_swr_043_abstract_part_definitions() -> None:
    """TC-SWR-043: an abstract part definition has the keyword abstract before `part def`.

    Example: `abstract part def Vehicle {` with its closing brace.
    """
    # Given an abstract part and an ordinary part, both without members
    model = StructureModel(
        "m", parts=[PartDef("Vehicle", 1, abstract=True), PartDef("Engine", 3)]
    )

    # When it is written
    text = write(model)

    # Then the lines are as in the example
    assert "    abstract part def Vehicle {\n    }\n" in text
    assert "    part def Engine {\n    }\n" in text


@pytest.mark.req("REQ-SWR-040")
def test_tc_swr_044_general_types() -> None:
    """TC-SWR-044: the general types follow the name as `:>` and a comma separated list.

    Example: `part def HumanDrivenPoweredVehicle :> HumanDrivenVehicle, PoweredVehicle {`.
    """
    # Given a part with one general type and a member, and a part with two and no member
    model = StructureModel(
        "m",
        parts=[
            PartDef("Vehicle", 1),
            PartDef("HumanDrivenVehicle", 2, general_types=["Vehicle"]),
            PartDef(
                "PoweredVehicle",
                3,
                [PartUsage("eng", "Vehicle", 4)],
                general_types=["Vehicle"],
            ),
            PartDef(
                "HumanDrivenPoweredVehicle",
                6,
                general_types=["HumanDrivenVehicle", "PoweredVehicle"],
            ),
        ],
    )

    # When it is written
    text = write(model)

    # Then both lines are as in the example
    assert "    part def PoweredVehicle :> Vehicle {\n" in text
    assert (
        "    part def HumanDrivenPoweredVehicle :> HumanDrivenVehicle, PoweredVehicle {\n"
        "    }\n"
    ) in text


@pytest.mark.req("REQ-SWR-041")
def test_tc_swr_045_multiplicity() -> None:
    """TC-SWR-045: the multiplicity follows the type directly.

    Example: `[*]`, `[4]` and `[4..6]`; a usage with 1 to 1 has none.
    """
    # Given usages with the three multiplicities and a plain one
    vehicle = PartDef(
        "Vehicle",
        2,
        [
            PartUsage("parts", "Wheel", 3, lower=0, upper=None),
            PartUsage("wheels", "Wheel", 4, lower=4, upper=4),
            PartUsage("cyl", "Wheel", 5, lower=4, upper=6),
            PartUsage("one", "Wheel", 6),
        ],
    )
    model = StructureModel("m", parts=[PartDef("Wheel", 1), vehicle])

    # When it is written
    text = write(model)

    # Then the lines are as in the example
    assert "        part parts : Wheel[*];\n" in text
    assert "        part wheels : Wheel[4];\n" in text
    assert "        part cyl : Wheel[4..6];\n" in text
    assert "        part one : Wheel;\n" in text


@pytest.mark.req("REQ-SWR-042")
def test_tc_swr_046_subsets() -> None:
    """TC-SWR-046: `subsets` and the camel case member name follow the type and multiplicity.

    Example: `part eng : Engine subsets parts;` and `part wheels : Wheel[4] subsets parts;`.
    """
    # Given usages that subset a member
    vehicle = PartDef(
        "Vehicle",
        3,
        [
            PartUsage("parts", "Wheel", 4, lower=0, upper=None),
            PartUsage("eng", "Engine", 5, subsets="parts"),
            PartUsage("wheels", "Wheel", 6, lower=4, upper=4, subsets="parts"),
        ],
    )
    model = StructureModel("m", parts=[*empty("Wheel", "Engine"), vehicle])

    # When it is written
    text = write(model)

    # Then the lines are as in the example
    assert "        part eng : Engine subsets parts;\n" in text
    assert "        part wheels : Wheel[4] subsets parts;\n" in text


@pytest.mark.req("REQ-SWR-043")
def test_tc_swr_047_redefines() -> None:
    """TC-SWR-047: `redefines` and the camel case name of the redefined member close the usage.

    Example: `part smallEng : SmallEngine redefines eng;`, and the same-name form.
    """
    # Given usages that redefine members, one with the name of the redefined member
    model = StructureModel(
        "m",
        parts=[
            *empty("Engine", "SmallEngine", "Cylinder"),
            PartDef(
                "SmallVehicle",
                4,
                [PartUsage("small_eng", "SmallEngine", 5, redefines="eng")],
                general_types=["Vehicle"],
            ),
            PartDef(
                "Slim",
                7,
                [PartUsage("cyl", "Cylinder", 8, lower=4, upper=4, redefines="cyl")],
                general_types=["Engine"],
            ),
        ],
    )

    # When it is written
    text = write(model)

    # Then the lines are as in the example
    assert "        part small_eng : SmallEngine redefines eng;\n" in text
    assert "        part cyl : Cylinder[4] redefines cyl;\n" in text


def corpus_parts() -> StructureModel:
    status = AttributeType(
        "VehicleStatus",
        10,
        [
            AttributeDef("gear_setting", "int", None, 12),
            AttributeDef("accelerator_position", "float", None, 13),
        ],
        doc=["The state of the drive."],
    )
    vehicle = PartDef(
        "Vehicle",
        24,
        [
            AttributeDef("mass", "float", None, 26),
            AttributeDef("status", "VehicleStatus", None, 27),
            PartUsage("eng", "Engine", 28),
            PartUsage("driver", "Person", 29, reference=True),
        ],
        doc=["A vehicle with a status, an engine and a driver who is not part of it."],
    )
    return StructureModel(
        "corpus_parts",
        parts=[
            PartDef("Engine", 16, doc=["Drives the vehicle."]),
            PartDef("Person", 20, doc=["Sits in the vehicle."]),
            vehicle,
        ],
        attribute_types=[status],
        doc=[
            "Part definitions: an original example model of SnakeOIL (the forms of OMG training lesson 02).",
            "",
            "An attribute definition with members, a part typed by it, a part usage and a reference part.",
        ],
    )


def corpus_generalization() -> StructureModel:
    return StructureModel(
        "corpus_generalization",
        parts=[
            PartDef("Vehicle", 10, abstract=True, doc=["Any vehicle."]),
            PartDef("Engine", 15, doc=["Drives a vehicle."]),
            PartDef("Person", 19, doc=["Sits in a vehicle."]),
            PartDef(
                "HumanDrivenVehicle",
                23,
                [PartUsage("driver", "Person", 26, reference=True)],
                general_types=["Vehicle"],
                doc=["A vehicle with a driver."],
            ),
            PartDef(
                "PoweredVehicle",
                29,
                [PartUsage("eng", "Engine", 32)],
                general_types=["Vehicle"],
                doc=["A vehicle with an engine."],
            ),
            PartDef(
                "HumanDrivenPoweredVehicle",
                35,
                general_types=["HumanDrivenVehicle", "PoweredVehicle"],
                doc=["Both."],
            ),
        ],
        doc=[
            "Generalization: an original example model of SnakeOIL (the forms of OMG training lesson 03).",
            "",
            "An abstract part, parts that specialize it, and a part with two general types.",
        ],
    )


def corpus_subsetting() -> StructureModel:
    return StructureModel(
        "corpus_subsetting",
        parts=[
            PartDef("VehiclePart", 12, abstract=True, doc=["Any part of a vehicle."]),
            PartDef(
                "Engine", 17, general_types=["VehiclePart"], doc=["Drives the vehicle."]
            ),
            PartDef(
                "Transmission",
                21,
                general_types=["VehiclePart"],
                doc=["Moves the power to the wheels."],
            ),
            PartDef(
                "Wheel", 25, general_types=["VehiclePart"], doc=["Touches the road."]
            ),
            PartDef(
                "Vehicle",
                29,
                [
                    PartUsage("parts", "VehiclePart", 32, lower=0, upper=None),
                    PartUsage("eng", "Engine", 33, subsets="parts"),
                    PartUsage("trans", "Transmission", 34, subsets="parts"),
                    PartUsage("wheels", "Wheel", 35, lower=4, upper=4, subsets="parts"),
                ],
                doc=["A vehicle with its parts."],
            ),
        ],
        doc=[
            "Subsetting: an original example model of SnakeOIL (the forms of OMG training lesson 04).",
            "",
            "A collection of parts and members that subset it, one of them with a multiplicity.",
        ],
    )


def corpus_redefinition() -> StructureModel:
    return StructureModel(
        "corpus_redefinition",
        parts=[
            PartDef("Cylinder", 12, doc=["One cylinder of an engine."]),
            PartDef(
                "Engine",
                16,
                [PartUsage("cyl", "Cylinder", 19, lower=4, upper=6)],
                doc=["An engine with four to six cylinders."],
            ),
            PartDef(
                "SmallEngine",
                22,
                [
                    PartUsage(
                        "small_cyl", "Cylinder", 25, lower=4, upper=4, redefines="cyl"
                    )
                ],
                general_types=["Engine"],
                doc=["An engine with four cylinders."],
            ),
            PartDef(
                "BigEngine",
                28,
                [
                    PartUsage(
                        "big_cyl", "Cylinder", 31, lower=6, upper=6, redefines="cyl"
                    )
                ],
                general_types=["Engine"],
                doc=["An engine with six cylinders."],
            ),
            PartDef(
                "Vehicle",
                34,
                [PartUsage("eng", "Engine", 37)],
                doc=["A vehicle with an engine."],
            ),
            PartDef(
                "SmallVehicle",
                40,
                [PartUsage("small_eng", "SmallEngine", 43, redefines="eng")],
                general_types=["Vehicle"],
                doc=["A vehicle with a small engine."],
            ),
            PartDef(
                "BigVehicle",
                46,
                [PartUsage("big_eng", "BigEngine", 49, redefines="eng")],
                general_types=["Vehicle"],
                doc=["A vehicle with a big engine."],
            ),
        ],
        doc=[
            "Redefinition: an original example model of SnakeOIL (the forms of OMG training lesson 05).",
            "",
            "Members that redefine a member of a general type, with a narrower multiplicity. The OMG",
            "text writes the cylinders anonymously; here they have names (deviation D-11).",
        ],
    )


@pytest.mark.req("REQ-WRT-009")
@pytest.mark.parametrize(
    ("build", "golden"),
    [
        (corpus_parts, "corpus_parts.sysml"),
        (corpus_generalization, "corpus_generalization.sysml"),
        (corpus_subsetting, "corpus_subsetting.sysml"),
        (corpus_redefinition, "corpus_redefinition.sysml"),
    ],
)
def test_tc_wrt_009_the_corpus_models_are_written_as_the_golden_text(
    build: object, golden: str
) -> None:
    """TC-WRT-009: the hand-made models of training 02 to 05 give the golden texts.

    Example: `corpus_subsetting.sysml`.
    """
    # Given the hand-made structure model of an example
    assert callable(build)
    model = build()

    # When write_structure is run
    text = write(model)

    # Then the text equals the golden file byte for byte
    assert text == (GOLDEN / golden).read_text()
