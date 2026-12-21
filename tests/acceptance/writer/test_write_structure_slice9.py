"""Checks of the structure writer for slice 9 (N-3, N-3.1, stage 1): derivation forms.

The writer is built against hand-made structure models (IF-002 v8), not against the reader.
Expected SysML lines are asserted as exact strings (TR-SL9-003).
"""

from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import (
    ContextRef,
    DerivationDef,
    DerivationEnd,
    DerivationUse,
    PartDef,
    RequirementDecl,
    SatisfyDecl,
    StructureModel,
    UsageContext,
    UsageDecl,
)
from snakeoil.writer import write_structure

GOLDEN = Path(__file__).resolve().parents[2] / "helpers" / "golden"

ENDS = [
    DerivationEnd("stop", "original", "StopInTime", 20),
    DerivationEnd("force", "derived", "BrakeForce", 21),
    DerivationEnd("response", "derived", "BrakeResponse", 22),
]
DECLARATIONS = [
    SatisfyDecl("stop_in_time", "StopInTime", ["vehicle"], 31),
    SatisfyDecl("brake_force", "BrakeForce", ["vehicle", "brakes"], 32),
    SatisfyDecl("brake_response", "BrakeResponse", ["vehicle", "controller"], 33),
]
BINDINGS = [
    ("stop", "stop_in_time"),
    ("force", "brake_force"),
    ("response", "brake_response"),
]


def write(model: StructureModel) -> str:
    diagnostics = Diagnostics()
    text = write_structure(model, diagnostics)
    assert diagnostics.problems == []
    return text


def write_with_errors(model: StructureModel) -> list[Problem]:
    diagnostics = Diagnostics()
    write_structure(model, diagnostics)
    return [p for p in diagnostics.problems if p.kind == "error"]


@pytest.mark.req("REQ-SWR-055")
def test_tc_swr_061_requirement_definitions() -> None:
    """TC-SWR-061: a requirement definition is `requirement def X;`, with documentation a body.

    Example: `requirement def BrakeForce;`.
    """
    # Given a requirement definition with documentation and one without
    model = StructureModel(
        "m",
        requirement_defs=[
            RequirementDecl("StopInTime", 10, ["The vehicle stops."]),
            RequirementDecl("BrakeForce", 12),
        ],
    )

    # When it is written
    text = write(model)

    # Then the first has a body with doc, the second ends with a semicolon, each after a blank line
    assert (
        "\n\n    requirement def StopInTime {\n"
        "        doc /* The vehicle stops. */\n"
        "    }\n"
    ) in text
    assert "\n\n    requirement def BrakeForce;\n" in text


@pytest.mark.req("REQ-SWR-056")
def test_tc_swr_062_a_derivation_definition_has_its_ends() -> None:
    """TC-SWR-062: `#derivation connection def` with one end line per end.

    Example: `end #original stop : StopInTime;`.
    """
    # Given a derivation definition with three ends
    model = StructureModel(
        "m", derivation_defs=[DerivationDef("StopDerivation", ENDS, 19)]
    )

    # When it is written
    text = write(model)

    # Then the head, the three end lines in order and the closing brace
    assert (
        "\n\n    #derivation connection def StopDerivation {\n"
        "        end #original stop : StopInTime;\n"
        "        end #derive force : BrakeForce;\n"
        "        end #derive response : BrakeResponse;\n"
        "    }\n"
    ) in text


@pytest.mark.req("REQ-SWR-057")
def test_tc_swr_063_a_part_usage_has_its_nested_usages() -> None:
    """TC-SWR-063: `part x : T { ... }` with nested usages, `part x : T;` without.

    Example: `part spare : Brakes;`.
    """
    # Given a usage with two nested usages and one without
    model = StructureModel(
        "m",
        usages=[
            UsageDecl(
                "vehicle",
                "Vehicle",
                5,
                [
                    UsageDecl("brakes", "Brakes", 5),
                    UsageDecl("controller", "Controller", 5),
                ],
            ),
            UsageDecl("spare", "Brakes", 6),
        ],
    )

    # When it is written
    text = write(model)

    # Then the body of the first and the single line of the second
    assert (
        "\n\n    part vehicle : Vehicle {\n"
        "        part brakes : Brakes;\n"
        "        part controller : Controller;\n"
        "    }\n"
    ) in text
    assert "\n\n    part spare : Brakes;\n" in text


@pytest.mark.req("REQ-SWR-058")
def test_tc_swr_064_a_context_has_documentation_then_the_reference() -> None:
    """TC-SWR-064: `part <name> {`, the doc block, then `ref :>> <usage>;`.

    Example: `ref :>> vehicle;`.
    """
    # Given a context with documentation and a reference only
    model = StructureModel(
        "m",
        contexts=[
            UsageContext(
                "SafetyCase", 30, [ContextRef("vehicle", 31)], ["The satisfaction."]
            )
        ],
    )

    # When it is written
    text = write(model)

    # Then the lines come in this order
    assert (
        "\n\n    part SafetyCase {\n"
        "        doc /* The satisfaction. */\n"
        "        ref :>> vehicle;\n"
        "    }\n"
    ) in text


@pytest.mark.req("REQ-SWR-059")
def test_tc_swr_065_satisfy_declarations() -> None:
    """TC-SWR-065: `satisfy requirement <name> : <Requirement> by <path>;`.

    Example: `satisfy requirement brakeForce : BrakeForce by vehicle.brakes;`.
    """
    # Given a context with three declarations
    model = StructureModel(
        "m", contexts=[UsageContext("SafetyCase", 30, list(DECLARATIONS))]
    )

    # When it is written
    lines = write(model).splitlines()

    # Then three satisfy lines, names in lower camel case, paths with dots
    assert "        satisfy requirement stop_in_time : StopInTime by vehicle;" in lines
    assert (
        "        satisfy requirement brake_force : BrakeForce by vehicle.brakes;"
        in lines
    )
    assert (
        "        satisfy requirement brake_response : BrakeResponse by vehicle.controller;"
        in lines
    )


@pytest.mark.req("REQ-SWR-060")
def test_tc_swr_066_derivation_usages_keep_the_order_of_their_bindings() -> None:
    """TC-SWR-066: anonymous and named derivation connections with the ends in the order given.

    Example: `#derivation connection link : StopDerivation {`.
    """
    # Given a definition, an anonymous usage with bindings in another order and a named usage
    shuffled = [BINDINGS[2], BINDINGS[0], BINDINGS[1]]
    model = StructureModel(
        "m",
        derivation_defs=[DerivationDef("StopDerivation", ENDS, 19)],
        contexts=[
            UsageContext(
                "SafetyCase",
                30,
                [
                    *DECLARATIONS,
                    DerivationUse("StopDerivation", shuffled, 40),
                    DerivationUse("StopDerivation", list(BINDINGS), 41, "link"),
                ],
            )
        ],
    )

    # When it is written
    text = write(model)

    # Then both heads and, for each, the three end lines in the order of its bindings
    ends = (
        "            end stop ::> stop_in_time;\n"
        "            end force ::> brake_force;\n"
        "            end response ::> brake_response;\n"
        "        }\n"
    )
    first = (
        "            end response ::> brake_response;\n"
        "            end stop ::> stop_in_time;\n"
        "            end force ::> brake_force;\n"
        "        }\n"
    )
    assert "        #derivation connection : StopDerivation {\n" + first in text
    assert "        #derivation connection link : StopDerivation {\n" + ends in text


@pytest.mark.req("REQ-SWR-061")
def test_tc_swr_067_the_derivation_library_is_imported_when_needed() -> None:
    """TC-SWR-067: the import line once after ScalarValues if there is a derivation, else none.

    Example: `private import RequirementDerivation::*;`.
    """
    # Given a model with a definition, one with a usage only and one with neither
    imported = "    private import RequirementDerivation::*;"
    with_definition = StructureModel(
        "m", derivation_defs=[DerivationDef("StopDerivation", ENDS, 19)]
    )
    with_usage = StructureModel(
        "m",
        contexts=[
            UsageContext(
                "SafetyCase", 30, [DerivationUse("StopDerivation", list(BINDINGS), 40)]
            )
        ],
    )
    without = StructureModel("m", requirement_defs=[RequirementDecl("Req", 3)])

    # When they are written
    # Then the first two have the line once, right after the ScalarValues import
    for model in (with_definition, with_usage):
        lines = write(model).splitlines()
        assert lines.count(imported) == 1
        assert lines[lines.index("    private import ScalarValues::*;") + 1] == imported
    assert imported not in write(without).splitlines()


@pytest.mark.req("REQ-SWR-062")
def test_tc_swr_068_blocks_come_in_a_fixed_order_and_names_must_differ() -> None:
    """TC-SWR-068: parts, requirement definitions, derivation definitions, usages, contexts.

    Example: the usage `Sys1` twice collides (A-57: `Sys1` and `sys1` are two names).
    """
    # Given elements of all four kinds and a part definition
    model = StructureModel(
        "m",
        parts=[PartDef("Vehicle", 1)],
        contexts=[UsageContext("SafetyCase", 50, [])],
        usages=[UsageDecl("vehicle", "Vehicle", 40)],
        derivation_defs=[DerivationDef("StopDerivation", ENDS, 30)],
        requirement_defs=[RequirementDecl("StopInTime", 20)],
    )
    clash = StructureModel(
        "m",
        parts=[PartDef("Vehicle", 1)],
        usages=[UsageDecl("Sys1", "Vehicle", 5), UsageDecl("Sys1", "Vehicle", 6)],
    )

    # When they are written
    text = write(model)
    errors = write_with_errors(clash)

    # Then the blocks follow in the fixed order, and the clash is one error naming Sys1
    positions = [
        text.index(marker)
        for marker in (
            "part def Vehicle",
            "requirement def StopInTime",
            "#derivation connection def StopDerivation",
            "part vehicle : Vehicle",
            "part SafetyCase",
        )
    ]
    assert positions == sorted(positions)
    assert len(errors) == 1
    assert "Sys1" in errors[0].message


@pytest.mark.req("REQ-WRT-011")
def test_tc_wrt_011_the_derivation_example_is_written_as_the_golden_text() -> None:
    """TC-WRT-011: the hand-made model of the derivation original gives the golden text.

    Example: `tests/helpers/golden/corpus_derivation.sysml`.
    """
    # Given the structure model of examples/corpus_derivation.pyoil built by hand
    model = StructureModel(
        "corpus_derivation",
        doc=[
            (
                "Requirement derivation: an original example model of SnakeOIL "
                "(the forms of the OMG RequirementDerivationExample)."
            ),
            "",
            (
                "A requirement on a vehicle is derived into two requirements on its parts, "
                "and each is satisfied."
            ),
        ],
        parts=[
            PartDef("Vehicle", 12),
            PartDef("Brakes", 15),
            PartDef("Controller", 18),
        ],
        requirement_defs=[
            RequirementDecl(
                "StopInTime", 21, ["The vehicle stops within the allowed distance."]
            ),
            RequirementDecl("BrakeForce", 25),
            RequirementDecl("BrakeResponse", 28),
        ],
        derivation_defs=[DerivationDef("StopDerivation", ENDS, 31)],
        usages=[
            UsageDecl(
                "vehicle",
                "Vehicle",
                38,
                [
                    UsageDecl("brakes", "Brakes", 38),
                    UsageDecl("controller", "Controller", 38),
                ],
            )
        ],
        contexts=[
            UsageContext(
                "SafetyCase",
                41,
                [
                    ContextRef("vehicle", 45),
                    *DECLARATIONS,
                    DerivationUse("StopDerivation", list(BINDINGS), 49),
                ],
                ["The satisfaction of the requirements."],
            )
        ],
    )

    # When it is written
    text = write(model)

    # Then it equals the golden file byte for byte
    assert text == (GOLDEN / "corpus_derivation.sysml").read_text()
