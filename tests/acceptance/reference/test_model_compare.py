"""The comparison of models notices planted changes (TC-REF-012, TC-REF-013, amendment A-31)."""

import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools"))

from model_compare import compare

pytestmark = [
    pytest.mark.large,
    pytest.mark.skipif(
        shutil.which("podman") is None and shutil.which("docker") is None,
        reason="no container engine",
    ),
]

BASE = """package P {
    private import ScalarValues::*;
    part def Base;
    part def Other;
    part def Engine :> Base {
        doc /* Drives it. */
    }
    port def Out1 {
        out a : Integer;
    }
    part def Car {
        part eng : Engine[2];
        part left {
            port p : Out1;
        }
        part right {
            port p : ~Out1;
        }
        interface link connect left.p to right.p;
    }
}
"""

# kind of change -> (text of the base, its replacement)
CHANGES = {
    "name": ("part eng : Engine[2];", "part motor : Engine[2];"),
    "type": ("part eng : Engine[2];", "part eng : Other[2];"),
    "multiplicity": ("Engine[2]", "Engine[3]"),
    "specialization": ("Engine :> Base", "Engine :> Other"),
    "direction": ("out a : Integer;", "in a : Integer;"),
    "connection end": ("connect left.p to right.p", "connect right.p to left.p"),
    "documentation": ("Drives it.", "Drives it not."),
    "missing element": ("    part def Other;\n", ""),
}

# the same model written differently
SAME = {
    "order": (
        "    part def Base;\n    part def Other;\n",
        "    part def Other;\n    part def Base;\n",
    ),
    "layout": (
        "doc /* Drives it. */",
        "doc /*\n         * Drives it.\n         */",
    ),
}


def found(
    tmp_path: Path, replacements: dict[str, tuple[str, str]]
) -> dict[str, list[str]]:
    base = tmp_path / "base.sysml"
    base.write_text(BASE, "utf-8")
    pairs = []
    for label, (old, new) in replacements.items():
        assert BASE.count(old) == 1, label
        variant = tmp_path / f"{len(pairs)}.sysml"
        variant.write_text(BASE.replace(old, new), "utf-8")
        pairs.append((base, variant))
    return dict(zip(replacements, compare(pairs), strict=True))


@pytest.mark.req("REQ-REF-012")
def test_tc_ref_012_every_planted_change_is_reported(tmp_path: Path) -> None:
    """TC-REF-012: one planted change of each kind gives differences.

    Example: `Engine[2]` changed to `Engine[3]`.
    """
    # Given a model and copies with one change each
    # When they are compared with the model
    result = found(tmp_path, CHANGES)

    # Then each comparison reports something
    assert [label for label, differences in result.items() if not differences] == []


@pytest.mark.req("REQ-REF-012")
def test_tc_ref_013_order_and_layout_are_no_difference(tmp_path: Path) -> None:
    """TC-REF-013: a reordered and a relaid copy are equal to the model.

    Example: two definitions swapped.
    """
    assert found(tmp_path, SAME) == {label: [] for label in SAME}
