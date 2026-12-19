# SPDX-License-Identifier: MPL-2.0
"""Findings M-1, M-2 and M-3 of verification-report-a34.md: what the comparison called
`equal` for models that differ, what it called `different` for the same meaning, and the
escape and layout rules no check looked at (REQ-REF-012)."""

import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

from model_compare import compare

pytestmark = [
    pytest.mark.large,
    pytest.mark.skipif(
        shutil.which("podman") is None and shutil.which("docker") is None,
        reason="no container engine",
    ),
]

SUCCESSION = "action def D { action { doc /* %s */ } then action { doc /* %s */ } }"
MULTIPLICITY = "part def X; part y : X [%s];"
STRING = 'part def A { attribute s : String = "%s"; }'
DOC = "part def A { doc /* %s */ }"

DIFFERENT = {
    "targets of an unnamed succession": (
        SUCCESSION % ("1", "2"),
        SUCCESSION % ("2", "1"),
    ),
    "bounds of a multiplicity": (MULTIPLICITY % "1..2", MULTIPLICITY % "2..1"),
    "a bound": (MULTIPLICITY % "1..2", MULTIPLICITY % "1..3"),
    "layout lines of a string": (STRING % "a\n * b", STRING % "a\nb"),
    "indent of a string": (STRING % "a\n  b", STRING % "a\nb"),
}
SAME = {
    "zero to many": (MULTIPLICITY % "0..*", MULTIPLICITY % "*"),
    "exactly one": (MULTIPLICITY % "1", MULTIPLICITY % "1..1"),
    "asterisk of a comment line": (DOC % "one\n * two", DOC % "one\n   two"),
    "indent of a comment line": (DOC % "one\n   two", DOC % "one\ntwo"),
}


def found(tmp_path: Path, cases: dict[str, tuple[str, str]]) -> dict[str, list[str]]:
    """The differences of each pair of bodies, resolved by the pilot."""
    pairs = []
    for bodies in cases.values():
        pair = []
        for body in bodies:
            file = tmp_path / f"{len(pairs)}-{len(pair)}.sysml"
            file.write_text(
                f"package P {{\n private import ScalarValues::*;\n{body}\n}}\n", "utf-8"
            )
            pair.append(file)
        pairs.append((pair[0], pair[1]))
    return dict(zip(cases, compare(pairs), strict=True))


@pytest.mark.req("REQ-REF-012")
def test_models_that_differ_are_reported(tmp_path: Path) -> None:
    """Every pair of files that differ gives a difference.

    Example: two unnamed actions of a succession with their documentation swapped.
    """
    result = found(tmp_path, DIFFERENT)

    missing = [label for label, differences in result.items() if not differences]
    assert ",".join(missing) == ""


@pytest.mark.req("REQ-REF-012")
def test_the_same_meaning_in_another_form_is_no_difference(tmp_path: Path) -> None:
    """Pairs of files with the same meaning give no difference.

    Example: `[0..*]` and `[*]`.
    """
    assert found(tmp_path, SAME) == {label: [] for label in SAME}
