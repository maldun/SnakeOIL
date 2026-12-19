# SPDX-License-Identifier: MPL-2.0
"""Findings M-1 and M-2 of verification-report-a35.md: unnamed elements that differ
only in their type, the order of their parameters, a colliding hash or a repeated place
were `equal`; the same meaning inside an unnamed target was `different` (REQ-REF-012)."""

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

TYPES = "action def A; action def B; action def D { action : %s; then action : %s; }"
PARAMETERS = (
    "action def D { action { in a : Integer; in b : Integer; } "
    "then action { in c : Integer; in d : Integer; } }"
)
CHAIN = (
    "action def D { action { doc /* %s */ } then action { doc /* %s */ } "
    "then action { doc /* %s */ } then action { doc /* %s */ } "
    "then action { doc /* %s */ } }"
)
TARGET = "action def D { action { doc /* %s */ } then action { doc /* two */ } }"
INNER = (
    "part def X; action def D { action { part y : X [%s]; } "
    "then action { doc /* two */ } }"
)

DIFFERENT = {
    "type of unnamed actions": (TYPES % ("A", "B"), TYPES % ("B", "A")),
    "order of parameters": (
        PARAMETERS,
        PARAMETERS.replace(
            "in a : Integer; in b : Integer;", "in b : Integer; in a : Integer;"
        ),
    ),
    "colliding hash of two texts": (
        "action def D { action { doc /* Aa */ } then action { doc /* BB */ } }",
        "action def D { action { doc /* BB */ } then action { doc /* Aa */ } }",
    ),
    "repeated actions in a chain": (
        CHAIN % ("1", "2", "1", "3", "1"),
        CHAIN % ("1", "3", "1", "2", "1"),
    ),
}
SAME = {
    "wrapped text in an unnamed target": (
        TARGET % "one two three",
        TARGET % "one\n   two\n   three",
    ),
    "asterisk layout in an unnamed target": (
        TARGET % "one\n * two",
        TARGET % "one two",
    ),
    "trailing blanks in an unnamed target": (TARGET % "one  ", TARGET % "one"),
    "exactly one in an unnamed target": (INNER % "1", INNER % "1..1"),
    "zero to many in an unnamed target": (INNER % "*", INNER % "0..*"),
    "the order of unlike unnamed members": (
        "action def A; action def B; part def P { part : A; part : B; }",
        "action def A; action def B; part def P { part : B; part : A; }",
    ),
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
def test_unnamed_elements_that_differ_are_told_apart(tmp_path: Path) -> None:
    """Pairs that differ in the type, the parameters, a hash or the place of unnamed elements.

    Example: `action : A; then action : B;` against `action : B; then action : A;`.
    """
    result = found(tmp_path, DIFFERENT)

    missing = [label for label, differences in result.items() if not differences]
    assert ",".join(missing) == ""


@pytest.mark.req("REQ-REF-012")
def test_the_same_meaning_inside_an_unnamed_element_is_no_difference(
    tmp_path: Path,
) -> None:
    """The layout of a text and the forms of a multiplicity count the same inside a target.

    Example: `[1]` and `[1..1]` in a part of an unnamed action.
    """
    assert found(tmp_path, SAME) == {label: [] for label in SAME}
