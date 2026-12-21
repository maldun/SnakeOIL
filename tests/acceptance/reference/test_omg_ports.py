"""Stage 4 check of the OMG training examples and the derivation example (TC-REF-010).

The ports of the OMG examples stay in `third_party/omg-ports/` (EPL-2.0, never committed,
owner decision 2026-11-16). Without a port its check is skipped, not passed (TR-A22-001).
"""

import io
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from snakeoil.refcheck.cli import main as refcheck
from snakeoil.translate import main as translate

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools"))
from model_names import to_original_style

PORTS = ROOT / "third_party" / "omg-ports"
pytestmark = [
    pytest.mark.large,
    pytest.mark.skipif(
        shutil.which("podman") is None and shutil.which("docker") is None,
        reason="no container engine",
    ),
]

# Port name -> declarations of the example that the translation must hold, under their names.
EXAMPLES = {
    "package_example": [
        "package PackageExample {",
        "public import ISQ::TorqueValue;",
        "private part def Automobile",
        "alias Car for Automobile;",
        "alias Torque for ISQ::TorqueValue;",
    ],
    "comment_example": [
        "package CommentExample {",
        "annotating (by default) it's owning namespace.",
        "comment Comment1 /* This is a named comment. */",
        "comment about Automobile",
        "alias Car for Automobile {",
        "alias Torque for ISQ::TorqueValue;",
    ],
    "documentation_example": [
        "package DocumentationExample {",
        "doc /* This is documentation of the owning package. */",
        "doc /* This documentation of Automobile. */",
        "alias Car for Automobile {",
        "doc /* This is documentation of the alias. */",
        "alias Torque for ISQ::TorqueValue;",
    ],
    "part_definition_example": [
        "attribute mass : Real;",
        "attribute status : VehicleStatus;",
        "part eng : Engine;",
        "ref part driver : Person;",
        "attribute gearSetting : Integer;",
        "attribute acceleratorPosition : Real;",
    ],
    "generalization_example": [
        "abstract part def Vehicle",
        "part def HumanDrivenVehicle :> Vehicle",
        "part def PoweredVehicle :> Vehicle",
        "part def HumanDrivenPoweredVehicle :> HumanDrivenVehicle, PoweredVehicle",
        "ref part driver : Person;",
    ],
    "subsetting_example": [
        "part parts : VehiclePart[*];",
        "part eng : Engine subsets parts;",
        "part trans : Transmission subsets parts;",
        "part wheels : Wheel[4] subsets parts;",
        "abstract part def VehiclePart",
        "part def Wheel :> VehiclePart",
    ],
    "redefinition_example": [
        "part cyl : Cylinder[4..6];",
        "part smallEng : SmallEngine redefines eng;",
        "part bigEng : BigEngine redefines eng;",
        "part cyl : Cylinder[4] redefines cyl;",
        "part cyl : Cylinder[6] redefines cyl;",
    ],
    "requirement_derivation_example": [
        "requirement def Req1_1;",
        "#derivation connection def Req1_Derivation {",
        "end #original r1 : Req1;",
        "end #derive r1_1 : Req1_1;",
        "end #derive r1_2 : Req1_2;",
        "satisfy requirement req1_1 : Req1_1 by system.sub1;",
        "satisfy requirement req1_2 : Req1_2 by system.sub2;",
        "end r1_1 ::> req1_1;",
        "end r1_2 ::> req1_1;",
    ],
}


def port(name: str) -> Path:
    path = PORTS / f"{name}.pyoil"
    if not path.exists():
        pytest.skip(f"the port {path.name} is not fetched")
    return path


@pytest.mark.req("REQ-REF-010")
@pytest.mark.parametrize("name", EXAMPLES)
def test_tc_ref_010_the_omg_example_is_translated_and_accepted(
    name: str, tmp_path: Path
) -> None:
    """TC-REF-010: each port is translated, holds the example's names and is accepted.

    Example: the derivation example keeps `r1_1`; verdict ACCEPTED, exit code 0.
    """
    # Given the port of the example translated into a file
    target = tmp_path / f"{name}.sysml"
    err = io.StringIO()
    code = translate(
        [str(port(name)), "-o", str(target)], stdout=io.StringIO(), stderr=err
    )
    assert code == 0, err.getvalue()
    text = to_original_style(target.read_text())

    # When the file is checked with the reference check
    out = io.StringIO()
    verdict = refcheck(["check", str(target)], root=ROOT, stdout=out)

    # Then the declarations of the example are there and the verdict is ACCEPTED
    assert [line for line in EXAMPLES[name] if line not in text] == []
    assert "ACCEPTED" in out.getvalue()
    assert verdict == 0


@pytest.mark.req("REQ-REF-010")
@pytest.mark.parametrize("name", EXAMPLES)
def test_tc_ref_010_the_port_passes_the_type_and_style_check(
    name: str, tmp_path: Path
) -> None:
    """TC-REF-010: each port, copied to a .py file, passes strict mypy and ruff.

    Example: no finding for `requirement_derivation_example`.
    """
    # Given a copy of the port as a Python file
    copy = tmp_path / f"{name}.py"
    copy.write_text(port(name).read_text())

    # When strict mypy and ruff of the locked versions are run on it
    results = [
        subprocess.run(
            [sys.executable, "-m", *argv, str(copy)],
            cwd=ROOT,
            env={**os.environ},
            check=False,
            capture_output=True,
            text=True,
        )
        for argv in (
            ["mypy", "--strict"],
            ["ruff", "check", "--config", str(ROOT / "pyproject.toml")],
        )
    ]

    # Then neither reports a finding
    assert [r.stdout for r in results if r.returncode != 0] == []
