"""Checks of the structure reader for slice 9 (N-2, N-2.1, stage 1): derivation forms.

Sources are small complete files; expected line numbers are found with `line_of`, the line
of a unique snippet, so the scenarios do not depend on counting (TR-SL9-002).
"""

from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import (
    ContextRef,
    DerivationUse,
    SatisfyDecl,
    StructureModel,
    UsageContext,
)
from snakeoil.reader import read_model, read_source

ROOT = Path(__file__).resolve().parents[3]
HEADER = (
    "from snakeoil import (\n"
    "    Derivation, Derived, Original, Part, Requirement, ref, satisfy, usage,\n"
    ")\n"
    "from snakeoil.lib.isq import TorqueValue\n\n\n"
)
PARTS = (
    "class Vehicle(Part): ...\n\n\n"
    "class Brakes(Part): ...\n\n\n"
    "class Controller(Part): ...\n\n\n"
)
REQS = (
    "class StopInTime(Requirement): ...\n\n\n"
    "class BrakeForce(Requirement): ...\n\n\n"
    "class BrakeResponse(Requirement): ...\n\n\n"
)
DERIVATION = (
    "class StopDerivation(Derivation):\n"
    "    stop: Original[StopInTime]\n"
    "    force: Derived[BrakeForce]\n"
    "    response: Derived[BrakeResponse]\n\n\n"
)
USAGE = "vehicle = Vehicle(brakes=Brakes(), controller=Controller())\n\n\n"
CONTEXT_HEAD = "@usage\nclass SafetyCase(Part):\n"
DECLARATIONS = (
    '    stop_in_time = satisfy(StopInTime, by="vehicle")\n'
    '    brake_force = satisfy(BrakeForce, by="vehicle.brakes")\n'
    '    brake_response = satisfy(BrakeResponse, by="vehicle.controller")\n'
)
ALL = HEADER + PARTS + REQS + DERIVATION + USAGE


def read(body: str, base: str = ALL) -> tuple[StructureModel, Diagnostics, str]:
    source = base + body
    diagnostics = Diagnostics()
    return read_source(source, "m.pyoil", diagnostics), diagnostics, source


def line_of(source: str, snippet: str) -> int:
    assert source.count(snippet) == 1, snippet
    return source[: source.index(snippet)].count("\n") + 1


def errors(diagnostics: Diagnostics) -> list[Problem]:
    return [p for p in diagnostics.problems if p.kind == "error"]


def context(model: StructureModel, name: str = "SafetyCase") -> UsageContext:
    found = [c for c in model.contexts if c.name == name]
    assert len(found) == 1, name
    return found[0]


@pytest.mark.req("REQ-SRD-095")
def test_tc_srd_100_a_requirement_class_without_members_is_a_definition() -> None:
    """TC-SRD-100: a class derived from Requirement is a requirement definition with its doc.

    Example: `class StopInTime(Requirement)` with a docstring.
    """
    # Given two requirement classes, the first with a docstring
    # When it is read
    model, diagnostics, source = read(
        'class First(Requirement):\n    """The vehicle stops."""\n\n\n'
        "class Second(Requirement): ...\n",
        HEADER,
    )

    # Then two definitions with their lines and the documentation of the first
    assert diagnostics.problems == []
    assert [(r.name, r.line, r.doc) for r in model.requirement_defs] == [
        ("First", line_of(source, "class First"), ["The vehicle stops."]),
        ("Second", line_of(source, "class Second"), []),
    ]


@pytest.mark.req("REQ-SRD-096")
def test_tc_srd_101_a_requirement_class_with_a_member_is_an_error() -> None:
    """TC-SRD-101: a member besides the docstring is reported, constraints need the mark.

    Example: `subject = Vehicle` in a class derived from Requirement.
    """
    # Given a requirement class with a subject
    # When it is read
    model, diagnostics, source = read(
        "class Bad(Requirement):\n    subject = Vehicle\n", HEADER + PARTS
    )

    # Then one error at the class naming it and the requirement mark; no definition
    (error,) = errors(diagnostics)
    assert error.line == line_of(source, "class Bad(Requirement)")
    assert "Bad" in error.message
    assert "requirement" in error.message.lower()
    assert [r.name for r in model.requirement_defs] == []


@pytest.mark.req("REQ-SRD-097")
def test_tc_srd_102_a_derivation_class_has_ends_in_source_order() -> None:
    """TC-SRD-102: the members of a Derivation class are ends with kind and requirement type.

    Example: `stop: Original[StopInTime]`.
    """
    # Given the derivation of the header sources
    # When it is read
    model, diagnostics, source = read("")

    # Then one definition with the three ends in source order
    assert diagnostics.problems == []
    (definition,) = model.derivation_defs
    assert (definition.name, definition.line) == (
        "StopDerivation",
        line_of(source, "class StopDerivation"),
    )
    assert [(e.name, e.kind, e.type) for e in definition.ends] == [
        ("stop", "original", "StopInTime"),
        ("force", "derived", "BrakeForce"),
        ("response", "derived", "BrakeResponse"),
    ]
    assert [e.line for e in definition.ends] == [
        line_of(source, "    stop: Original"),
        line_of(source, "    force: Derived"),
        line_of(source, "    response: Derived"),
    ]


@pytest.mark.req("REQ-SRD-098")
def test_tc_srd_103_bad_derivation_definitions_are_errors() -> None:
    """TC-SRD-103: not one original, no derived, an end of another type or another member.

    Example: a class with two Derived and no Original.
    """
    # Given five bad derivation classes
    body = (
        "class D1(Derivation):\n    a: Derived[BrakeForce]\n    b: Derived[BrakeResponse]\n\n\n"
        "class D2(Derivation):\n    a: Original[StopInTime]\n    b: Original[BrakeForce]\n"
        "    c: Derived[BrakeResponse]\n\n\n"
        "class D3(Derivation):\n    a: Original[StopInTime]\n\n\n"
        "class D4(Derivation):\n    a: Original[Vehicle]\n    b: Derived[BrakeForce]\n\n\n"
        "class D5(Derivation):\n    a: Original[StopInTime]\n    b: Derived[BrakeForce]\n"
        "    x: int\n"
    )

    # When it is read
    model, diagnostics, source = read(body)

    # Then one error names each class at its line, and none is in the model
    found = errors(diagnostics)
    assert len(found) == 5
    for name in ("D1", "D2", "D3", "D4", "D5"):
        (match,) = [e for e in found if name in e.message]
        assert match.line == line_of(source, f"class {name}(Derivation)")
    assert [d.name for d in model.derivation_defs] == ["StopDerivation"]


@pytest.mark.req("REQ-SRD-099")
def test_tc_srd_104_a_part_call_is_a_usage_with_nested_usages() -> None:
    """TC-SRD-104: keyword arguments of a part call are nested usages, recursively.

    Example: `vehicle = Vehicle(brakes=Brakes(), controller=Controller())`.
    """
    # Given the usage of the header sources and a deeper one
    # When it is read
    model, diagnostics, source = read(
        "deep = Vehicle(brakes=Brakes(inner=Controller()))\n"
    )

    # Then both usages with their nested usages and lines
    assert diagnostics.problems == []
    vehicle, deep = model.usages
    assert (vehicle.name, vehicle.type, vehicle.line) == (
        "vehicle",
        "Vehicle",
        line_of(source, "vehicle = Vehicle"),
    )
    assert [(u.name, u.type) for u in vehicle.usages] == [
        ("brakes", "Brakes"),
        ("controller", "Controller"),
    ]
    assert (deep.name, deep.type, deep.line) == (
        "deep",
        "Vehicle",
        line_of(source, "deep = Vehicle"),
    )
    (brakes,) = deep.usages
    assert [(u.name, u.type) for u in brakes.usages] == [("inner", "Controller")]


@pytest.mark.req("REQ-SRD-100")
def test_tc_srd_105_bad_part_usages_are_errors() -> None:
    """TC-SRD-105: an unknown class, a positional argument and a non-part argument.

    Example: `z = Vehicle(brakes=3)`.
    """
    # Given three bad usages
    # When it is read
    model, diagnostics, source = read(
        "x = Nope()\ny = Vehicle(Brakes())\nz = Vehicle(brakes=3)\n"
    )

    # Then one error at each line naming x, y and z; only the good usage is in the model
    found = errors(diagnostics)
    assert [
        (e.line, name in e.message) for e, name in zip(found, "xyz", strict=True)
    ] == [
        (line_of(source, "x = Nope()"), True),
        (line_of(source, "y = Vehicle(Brakes())"), True),
        (line_of(source, "z = Vehicle(brakes=3)"), True),
    ]
    assert [u.name for u in model.usages] == ["vehicle"]


@pytest.mark.req("REQ-SRD-101")
def test_tc_srd_106_a_usage_class_is_a_context() -> None:
    """TC-SRD-106: a class marked usage is a part usage without a type, members in order.

    Example: `@usage class SafetyCase(Part)`.
    """
    # Given a context with a docstring, a reference, a declaration and a derivation usage
    body = (
        CONTEXT_HEAD
        + '    """The satisfaction."""\n\n'
        + "    vehicle = ref(vehicle)\n"
        + '    stop_in_time = satisfy(StopInTime, by="vehicle")\n'
        + "    StopDerivation(stop=stop_in_time, force=stop_in_time, response=stop_in_time)\n"
    )

    # When it is read
    model, diagnostics, source = read(body)

    # Then the context with its documentation, its line and three members in source order
    assert diagnostics.problems == []
    found = context(model)
    assert (found.line, found.doc) == (
        line_of(source, "class SafetyCase"),
        ["The satisfaction."],
    )
    assert [type(m) for m in found.members] == [ContextRef, SatisfyDecl, DerivationUse]


@pytest.mark.req("REQ-SRD-102")
def test_tc_srd_107_reference_and_satisfy_are_read() -> None:
    """TC-SRD-107: `ref(<usage>)` and `satisfy(<Requirement>, by="<path>")`.

    Example: `brake_force = satisfy(BrakeForce, by="vehicle.brakes")`.
    """
    # Given a context with a reference and a declaration
    body = (
        CONTEXT_HEAD
        + "    vehicle = ref(vehicle)\n"
        + '    brake_force = satisfy(BrakeForce, by="vehicle.brakes")\n'
    )

    # When it is read
    model, diagnostics, source = read(body)

    # Then the reference and the declaration with type, path and lines
    assert diagnostics.problems == []
    reference, declaration = context(model).members
    assert reference == ContextRef("vehicle", line_of(source, "vehicle = ref(vehicle)"))
    assert declaration == SatisfyDecl(
        "brake_force",
        "BrakeForce",
        ["vehicle", "brakes"],
        line_of(source, "brake_force = satisfy"),
    )


@pytest.mark.req("REQ-SRD-103")
def test_tc_srd_108_bad_references_and_declarations_are_errors() -> None:
    """TC-SRD-108: unknown usage, bad path, unknown usage in a path, a part type, a taken name.

    Example: `by="vehicle.nothing"`.
    """
    # Given a context with five bad members and a counter case in a second context
    body = (
        CONTEXT_HEAD
        + "    x = ref(nothing)\n"
        + '    a = satisfy(BrakeForce, by="vehicle.nothing")\n'
        + '    b = satisfy(BrakeForce, by="other")\n'
        + '    c = satisfy(Vehicle, by="vehicle")\n'
        + '    d = satisfy(BrakeForce, by="vehicle")\n'
        + '    d = satisfy(BrakeResponse, by="vehicle")\n\n\n'
        + "@usage\nclass Counter(Part):\n"
        + '    e = satisfy(BrakeForce, by="vehicle")\n'
    )

    # When it is read
    model, diagnostics, source = read(body)

    # Then one error at each of the five lines naming the member; the counter case is fine
    found = errors(diagnostics)
    assert [e.line for e in found] == [
        line_of(source, "x = ref(nothing)"),
        line_of(source, 'a = satisfy(BrakeForce, by="vehicle.nothing")'),
        line_of(source, 'b = satisfy(BrakeForce, by="other")'),
        line_of(source, 'c = satisfy(Vehicle, by="vehicle")'),
        line_of(source, "d = satisfy(BrakeResponse"),
    ]
    assert [name in e.message for e, name in zip(found, "xabcd", strict=True)] == [
        True
    ] * 5
    assert [m.name for m in context(model, "Counter").members] == ["e"]


@pytest.mark.req("REQ-SRD-104")
def test_tc_srd_109_a_derivation_call_is_a_connection() -> None:
    """TC-SRD-109: a bare call is anonymous, an assigned call is named; ends in the order of the definition.

    Example: `link = StopDerivation(stop=a, force=b, response=b)`.
    """
    # Given a bare call with keywords in another order and a named call
    body = (
        CONTEXT_HEAD
        + DECLARATIONS
        + "    StopDerivation(response=brake_response, stop=stop_in_time, force=brake_force)\n"
        + "    link = StopDerivation(stop=stop_in_time, force=brake_force, response=brake_force)\n"
    )

    # When it is read
    model, diagnostics, source = read(body)

    # Then two derivation usages with the bindings in the order of the definition
    assert diagnostics.problems == []
    uses = [m for m in context(model).members if isinstance(m, DerivationUse)]
    assert uses == [
        DerivationUse(
            "StopDerivation",
            [
                ("stop", "stop_in_time"),
                ("force", "brake_force"),
                ("response", "brake_response"),
            ],
            line_of(source, "    StopDerivation(response=brake_response"),
            None,
        ),
        DerivationUse(
            "StopDerivation",
            [
                ("stop", "stop_in_time"),
                ("force", "brake_force"),
                ("response", "brake_force"),
            ],
            line_of(source, "    link = StopDerivation"),
            "link",
        ),
    ]


@pytest.mark.req("REQ-SRD-105")
def test_tc_srd_110_bad_derivation_usages_are_errors() -> None:
    """TC-SRD-110: unknown class, unbound end, unknown end, unknown declaration, a non-name.

    Example: `StopDerivation(stop=stop_in_time, force=brake_force)` leaves `response`.
    """
    # Given five bad calls in a context with the declarations
    body = (
        CONTEXT_HEAD
        + DECLARATIONS
        + "    Nope(a=brake_force)\n"
        + "    StopDerivation(stop=stop_in_time, force=brake_force)\n"
        + "    StopDerivation(stop=stop_in_time, force=brake_force, response=brake_response, extra=brake_force)\n"
        + "    StopDerivation(stop=stop_in_time, force=brake_force, response=missing)\n"
        + "    StopDerivation(stop=stop_in_time, force=brake_force, response=3)\n"
    )

    # When it is read
    model, diagnostics, source = read(body)

    # Then one error at the line of each call; none is in the model
    assert [e.line for e in errors(diagnostics)] == [
        line_of(source, "    Nope(a=brake_force)"),
        line_of(source, "    StopDerivation(stop=stop_in_time, force=brake_force)\n"),
        line_of(source, "response=brake_response, extra=brake_force)"),
        line_of(source, "response=missing)"),
        line_of(source, "response=3)"),
    ]
    assert not [m for m in context(model).members if isinstance(m, DerivationUse)]


@pytest.mark.req("REQ-SRD-106")
def test_tc_srd_111_unreadable_context_content_is_a_warning() -> None:
    """TC-SRD-111: a statement the reader cannot read is a warning, the rest stays.

    Example: `x = 3` between two declarations.
    """
    # Given a context with a statement in the middle
    body = (
        CONTEXT_HEAD
        + '    brake_force = satisfy(BrakeForce, by="vehicle.brakes")\n'
        + "    x = 3\n"
        + '    brake_response = satisfy(BrakeResponse, by="vehicle.controller")\n'
    )

    # When it is read
    model, diagnostics, source = read(body)

    # Then one warning at that line, no error, and both declarations
    assert errors(diagnostics) == []
    (warning,) = [p for p in diagnostics.problems if p.kind == "warning"]
    assert warning.line == line_of(source, "    x = 3")
    assert [m.name for m in context(model).members if isinstance(m, SatisfyDecl)] == [
        "brake_force",
        "brake_response",
    ]


@pytest.mark.req("REQ-SRD-107")
def test_tc_srd_112_taken_names_are_errors() -> None:
    """TC-SRD-112: a derivation form element cannot take the name of an import or definition.

    Example: `class TorqueValue(Requirement)` after the import of TorqueValue.
    """
    # Given three clashes and a counter case
    body = (
        "class TorqueValue(Requirement): ...\n"
        "Vehicle = Brakes()\n"
        "@usage\nclass Brakes(Part): ...\n"
        "vehicle2 = Vehicle()\n"
    )

    # When it is read
    model, diagnostics, source = read(body, HEADER + PARTS)

    # Then one error at each of the three statements, naming the name and the first line
    found = errors(diagnostics)
    assert [e.line for e in found] == [
        line_of(source, "class TorqueValue(Requirement)"),
        line_of(source, "Vehicle = Brakes()"),
        line_of(source, "class Brakes(Part): ...\nvehicle2"),
    ]
    first = {
        "TorqueValue": line_of(source, "from snakeoil.lib.isq import TorqueValue"),
        "Vehicle": line_of(source, "class Vehicle(Part)"),
        "Brakes": line_of(source, "class Brakes(Part): ...\n\n\nclass Controller"),
    }
    for error, name in zip(found, ("TorqueValue", "Vehicle", "Brakes"), strict=True):
        assert name in error.message
        assert str(first[name]) in error.message
    assert "vehicle2" in [u.name for u in model.usages]


@pytest.mark.req("REQ-RDR-016")
def test_tc_rdr_016_the_derivation_example_is_read_as_a_whole() -> None:
    """TC-RDR-016: `examples/corpus_derivation.pyoil` gives all derivation elements.

    Example: the context SafetyCase with three declarations and one derivation usage.
    """
    # Given the shipped original
    # When it is read
    diagnostics = Diagnostics()
    model = read_model(ROOT / "examples" / "corpus_derivation.pyoil", diagnostics)

    # Then the elements of the scenario are in the model and there is no problem
    assert diagnostics.problems == []
    assert [p.name for p in model.parts] == ["Vehicle", "Brakes", "Controller"]
    assert [(r.name, r.doc) for r in model.requirement_defs] == [
        ("StopInTime", ["The vehicle stops within the allowed distance."]),
        ("BrakeForce", []),
        ("BrakeResponse", []),
    ]
    (derivation,) = model.derivation_defs
    assert [(e.name, e.kind) for e in derivation.ends] == [
        ("stop", "original"),
        ("force", "derived"),
        ("response", "derived"),
    ]
    (vehicle,) = model.usages
    assert [u.name for u in vehicle.usages] == ["brakes", "controller"]
    found = context(model)
    assert found.doc == ["The satisfaction of the requirements."]
    assert [
        m.name for m in found.members if isinstance(m, ContextRef | SatisfyDecl)
    ] == [
        "vehicle",
        "stop_in_time",
        "brake_force",
        "brake_response",
    ]
    (use,) = [m for m in found.members if isinstance(m, DerivationUse)]
    assert (use.name, use.definition, use.bindings) == (
        None,
        "StopDerivation",
        [
            ("stop", "stop_in_time"),
            ("force", "brake_force"),
            ("response", "brake_response"),
        ],
    )
