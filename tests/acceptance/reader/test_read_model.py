"""Node-level checks of the reader through read_model (N-2, stage 1)."""

from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_model

ROOT = Path(__file__).resolve().parents[3]
EXAMPLE = ROOT / "examples" / "thermostat_structure.pyoil"


def read_text(tmp_path: Path, text: str) -> tuple[object, Diagnostics]:
    """Write a model file into tmp_path and read it."""
    path = tmp_path / "m.pyoil"
    path.write_text(text)
    diagnostics = Diagnostics()
    return read_model(path, diagnostics), diagnostics


@pytest.mark.req("REQ-RDR-001")
def test_tc_rdr_001_model_is_not_executed(tmp_path: Path) -> None:
    """TC-RDR-001: a model that writes a file when run is read, not run.

    Example: the marker file next to the model must not appear (TR-SL2-008).
    """
    # Given a model whose top level would write a marker file
    marker = tmp_path / "marker.txt"
    text = (
        "from pathlib import Path\n"
        f"Path({str(marker)!r}).write_text('executed')\n"
        "from snakeoil import Part\n"
        "\n\n"
        "class A(Part):\n"
        "    pass\n"
    )

    # When read_model is run on it
    model, _ = read_text(tmp_path, text)

    # Then the marker does not exist and the part A was read
    assert not marker.exists()
    assert [p.name for p in model.parts] == ["A"]  # type: ignore[attr-defined]


@pytest.mark.req("REQ-RDR-002")
def test_tc_rdr_002_example_is_read_into_parts_and_unit_type() -> None:
    """TC-RDR-002: the example gives three parts and one unit type.

    Example: TemperatureSensor, Heater, Thermostat and Celsius.
    """
    # Given the example model
    diagnostics = Diagnostics()

    # When read_model is run on it
    model = read_model(EXAMPLE, diagnostics)

    # Then the parts, the unit type and no problem are as expected
    assert [p.name for p in model.parts] == [
        "TemperatureSensor",
        "Heater",
        "Thermostat",
    ]
    assert [u.name for u in model.unit_types] == ["Celsius"]
    assert diagnostics.problems == []


@pytest.mark.req("REQ-RDR-003")
def test_tc_rdr_003_syntax_error_is_reported_at_its_place(tmp_path: Path) -> None:
    """TC-RDR-003: a missing colon is reported at its line; no part is returned.

    Example: `class A(Part)` without colon at line 4.
    """
    # Given a file with a missing colon at line 4 (lines counted by hand)
    text = "from snakeoil import Part\n\n\nclass A(Part)\n    pass\n"

    # When read_model is run on it
    model, diagnostics = read_text(tmp_path, text)

    # Then an error is reported at line 4 and no part is returned
    assert [(p.kind, p.line) for p in diagnostics.problems] == [("error", 4)]
    assert model.parts == []  # type: ignore[attr-defined]


@pytest.mark.req("REQ-RDR-004")
def test_tc_rdr_004_member_without_annotation_is_named(tmp_path: Path) -> None:
    """TC-RDR-004: a member without annotation is an error naming it.

    Example: `x = 5` in a Part class at line 5.
    """
    # Given a part with the member x = 5 at line 5
    text = "from snakeoil import Part\n\n\nclass A(Part):\n    x = 5\n"

    # When read_model is run on it
    _, diagnostics = read_text(tmp_path, text)

    # Then an error names x
    assert [(p.kind, p.name, p.line) for p in diagnostics.problems] == [
        ("error", "x", 5)
    ]


@pytest.mark.req("REQ-RDR-005")
def test_tc_rdr_005_unknown_type_is_named(tmp_path: Path) -> None:
    """TC-RDR-005: an unknown type is an error naming it.

    Example: `x: attribute[Foo]` with no Foo.
    """
    # Given a part with an attribute of the unknown type Foo
    text = "from snakeoil import Part, attribute\n\n\nclass A(Part):\n    x: attribute[Foo]\n"

    # When read_model is run on it
    _, diagnostics = read_text(tmp_path, text)

    # Then an error names Foo
    assert [(p.kind, p.name) for p in diagnostics.problems] == [("error", "Foo")]


@pytest.mark.req("REQ-RDR-006")
def test_tc_rdr_006_unsupported_construct_is_reported(tmp_path: Path) -> None:
    """TC-RDR-006: an if statement in a part body is unsupported.

    Example: `if True:` at line 5.
    """
    # Given a part with an if statement at line 5
    text = "from snakeoil import Part\n\n\nclass A(Part):\n    if True:\n        pass\n"

    # When read_model is run on it
    _, diagnostics = read_text(tmp_path, text)

    # Then an unsupported error with its line is reported
    (problem,) = diagnostics.problems
    assert problem.kind == "error"
    assert "unsupported" in problem.message.lower()
    assert problem.line == 5
