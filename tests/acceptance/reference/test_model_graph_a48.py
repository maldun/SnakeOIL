# SPDX-License-Identifier: MPL-2.0
"""The graph comparison of translations and OMG originals (TC-REF-023 to 025, amendment A-48).

The pilot resolves the files (`tools/model_compare.py`); `tools/model_graph.py` compares the
graphs of the dumps. The expected differences are those of `tests/helpers/omg_patterns.toml`,
written from `docs/deviations.md`, not taken from a run of the tool.
"""

import io
import re
import shutil
import sys
import tomllib
from pathlib import Path

import pytest

from snakeoil.refcheck.pins import read_pins
from snakeoil.translate import main as translate

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools"))
import model_graph
from model_compare import ModelRunner
from model_names import to_original_style

pytestmark = [
    pytest.mark.large,
    pytest.mark.skipif(
        shutil.which("podman") is None and shutil.which("docker") is None,
        reason="no container engine",
    ),
]

RULES = tomllib.loads((ROOT / "tests/helpers/omg_rewrites.toml").read_text("utf-8"))
PATTERNS = tomllib.loads((ROOT / "tests/helpers/omg_patterns.toml").read_text("utf-8"))

BASE = """package P {
    private import ScalarValues::*;
    attribute def Temp :> Real;
    attribute def Mass :> Real;
    port def DataPort { attribute level : Temp; }
    part def Sensor { port outp : DataPort; attribute weight : Mass; }
    part def Hub { port inp : ~DataPort; }
    part def Rig {
        part s : Sensor;
        part h : Hub;
        connect s.outp to h.inp;
    }
}
"""

# one change each: a kind, an attribute, an owner, a typing target, the order of the ends of
# a connection, a removed member, an added member, a conjugated port against a plain one
CHANGES = {
    "kind": [("part def Hub", "item def Hub")],
    "attribute": [("part s : Sensor;", "part s : Sensor[2];")],
    "owner": [
        ("    attribute def Mass :> Real;\n", ""),
        ("part def Sensor {", "part def Sensor { attribute def Mass :> Real;"),
    ],
    "typing": [("attribute weight : Mass;", "attribute weight : Temp;")],
    "end": [("connect s.outp to h.inp;", "connect h.inp to s.outp;")],
    "removed": [("        part h : Hub;\n        connect s.outp to h.inp;\n", "")],
    "added": [("part def Hub {", "part def Spare; part def Hub {")],
    "conjugate": [("port inp : ~DataPort;", "port inp : DataPort;")],
}


def dumps(files: list[Path]) -> list[str]:
    """The dumped models of the files, resolved by the pilot."""
    return ModelRunner(ROOT).models(files, read_pins(ROOT).pilot_tag)


def port_and_original(name: str, folder: Path) -> tuple[Path, Path]:
    """The fetched original and the translation of the port, as they are."""
    port = ROOT / "third_party/omg-ports" / f"{name}.pyoil"
    tag = read_pins(ROOT).examples_tag
    original = (
        ROOT / "third_party/omg-examples" / tag / "sysml/src" / RULES[name]["original"]
    )
    if not port.is_file() or not original.is_file():
        pytest.skip(f"not compared: the port or the original of {name} is not fetched")
    translated = folder / "port.sysml"
    status = translate(
        [str(port), "-o", str(translated)], stdout=io.StringIO(), stderr=io.StringIO()
    )
    assert status == 0
    translated.write_text(to_original_style(translated.read_text("utf-8")), "utf-8")
    return original, translated


def is_package_name_of_d4(rename: str) -> bool:
    """`Part Definition Example -> PartDefinitionExample`, or the Flashlight (D-4)."""
    old, new = rename.split(" -> ")
    return old.replace(" ", "") == new or (old, new) == (
        "Flashlight Example",
        "Flashlight",
    )


@pytest.mark.req("REQ-REF-015")
@pytest.mark.parametrize("name", list(RULES))
def test_tc_ref_023_the_graphs_differ_only_where_a_deviation_says(
    name: str, tmp_path: Path
) -> None:
    """TC-REF-023: the graph of a port equals the graph of its original, apart from the listed edits.

    Example: `package_example` needs no edit.
    """
    # Given the translation of the port and the fetched original, as they are
    original, translated = port_and_original(name, tmp_path)

    # When the pilot resolves both and the graphs are compared with the edits of the deviations
    expected, actual = dumps([original, translated])
    result = model_graph.compare(expected, actual, PATTERNS[name]["edits"])

    # Then there is no difference, and every edit matched its number of places
    assert result.differences == []
    assert result.unmatched_edits == []
    assert result.equal
    # And the only names that differ between matching elements are package names (D-4)
    assert [r for r in result.renames if not is_package_name_of_d4(r)] == []


@pytest.mark.req("REQ-REF-015")
@pytest.mark.parametrize("name", [n for n in PATTERNS if PATTERNS[n]["edits"]])
def test_tc_ref_023_without_a_listed_edit_the_check_fails(
    name: str, tmp_path: Path
) -> None:
    """TC-REF-023: the check needs each edit.

    Example: without the edit for the import of `ScalarValues`, a port is not equal.
    """
    # Given a port and its original
    original, translated = port_and_original(name, tmp_path)
    expected, actual = dumps([original, translated])
    edits = PATTERNS[name]["edits"]

    # When they are compared with one edit left out, each in turn
    # Then the result is not equal
    for left_out in range(len(edits)):
        rest = edits[:left_out] + edits[left_out + 1 :]
        result = model_graph.compare(expected, actual, rest)
        assert not result.equal, (
            f"{name}: still equal without {edits[left_out]['deviation']}"
        )


@pytest.mark.req("REQ-REF-016")
def test_tc_ref_024_a_planted_change_is_reported(tmp_path: Path) -> None:
    """TC-REF-024: eight copies, each with one change of structure, each differ from the model.

    Example: the ends of the connection in the other order.
    """
    # Given a model and eight copies with one change each
    files = [tmp_path / "base.sysml"]
    files[0].write_text(BASE, "utf-8")
    for key, replacements in CHANGES.items():
        text = BASE
        for old, new in replacements:
            assert text.count(old) == 1, key
            text = text.replace(old, new)
        copy = tmp_path / f"{key}.sysml"
        copy.write_text(text, "utf-8")
        files.append(copy)

    # When the pilot resolves them and the graphs are compared with the model
    models = dumps(files)
    results = {
        key: model_graph.compare(models[0], text)
        for key, text in zip(CHANGES, models[1:], strict=True)
    }

    # Then every copy differs
    assert [key for key, result in results.items() if result.equal] == []
    assert all(result.differences for result in results.values())


@pytest.mark.req("REQ-REF-016")
def test_tc_ref_025_names_and_order_are_no_difference(tmp_path: Path) -> None:
    """TC-REF-025: every name changed, or two definitions in another order, is the same graph.

    Example: `Sensor` becomes `Probe`, `Hub` becomes `Base`.
    """
    # Given a model, a copy with every name changed and a copy with two definitions swapped
    names = {
        "P": "Q", "Temp": "T1", "Mass": "M1", "DataPort": "Link", "Sensor": "Probe",
        "Hub": "Base", "Rig": "Frame", "level": "lv", "outp": "o", "inp": "i",
        "weight": "w", "s": "a", "h": "b",
    }  # fmt: skip
    renamed = "".join(names.get(part, part) for part in re.split(r"(\b\w+\b)", BASE))
    swapped = BASE.replace(
        "    attribute def Temp :> Real;\n    attribute def Mass :> Real;\n",
        "    attribute def Mass :> Real;\n    attribute def Temp :> Real;\n",
    )
    assert renamed != BASE and swapped != BASE
    files = [
        tmp_path / "base.sysml",
        tmp_path / "renamed.sysml",
        tmp_path / "swapped.sysml",
    ]
    for file, text in zip(files, (BASE, renamed, swapped), strict=True):
        file.write_text(text, "utf-8")

    # When the pilot resolves them and the graphs are compared with the model
    models = dumps(files)
    renamed_result = model_graph.compare(models[0], models[1])
    swapped_result = model_graph.compare(models[0], models[2])

    # Then neither differs, and the changed names are listed
    assert renamed_result.equal, renamed_result.differences
    assert "Sensor -> Probe" in renamed_result.renames
    assert swapped_result.equal, swapped_result.differences
