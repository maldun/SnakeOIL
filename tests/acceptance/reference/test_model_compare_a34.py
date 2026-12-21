"""The comparison sees where an element stands and how a value is written (amendment A-34).

Finding H-3 of verification-report-a30-a32.md.
"""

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

ALIASES = "part def A; part def B; alias X for A%s alias Y for B%s"
COMMENTS = (
    "part def A; part def B; comment about %s /* one */ comment about %s /* two */"
)
PARAMETERS = "item def M; action def D { action one { %s } }"
STRING = 'part def A { attribute s : String = "%s"; }'
DOC = "part def A { doc /* %s */ }"
DERIVATION = (
    "requirement def R; "
    "#derivation connection def D { end #original o : R; "
    "end #derive d1 : R; end #derive d2 : R; } "
    "part c { requirement s1 : R; requirement s2 : R; requirement s3 : R; %s }"
)
USE = "#derivation connection : D { end o ::> s1; end d1 ::> %s; end d2 ::> %s; }"

# label -> (body of one file, body of the other)
DIFFERENT = {
    "documentation of an alias": (
        ALIASES % (" { doc /* d */ }", ";"),
        ALIASES % (";", " { doc /* d */ }"),
    ),
    "targets of comments": (COMMENTS % ("A", "B"), COMMENTS % ("B", "A")),
    "ends of unnamed connections": (
        DERIVATION % (USE % ("s2", "s3") + USE % ("s3", "s2")),
        DERIVATION % (USE % ("s2", "s2") + USE % ("s3", "s3")),
    ),
    "order of parameters": (
        PARAMETERS % "out x : M; out y : M;",
        PARAMETERS % "out y : M; out x : M;",
    ),
    "space in a string": (STRING % "a b", STRING % "a  b"),
    "paragraph of a text": (DOC % "one\n\n * two", DOC % "one\n * two"),
    "an element more": ("part def A;", "part def A; part def B;"),
    "one of two equal elements": (
        "part def A; comment /* x */ comment /* x */",
        "part def A; comment /* x */",
    ),
}
SAME = {"wrapping of a text": (DOC % "one two\n * three", DOC % "one\n * two three")}


def found(tmp_path: Path, cases: dict[str, tuple[str, str]]) -> dict[str, list[str]]:
    pairs = []
    for bodies in cases.values():
        pair = []
        for body in bodies:
            file = tmp_path / f"{len(pairs)}-{len(pair)}.sysml"
            file.write_text(
                "package P {\n private import ScalarValues::*;\n"
                f" private import RequirementDerivation::*;\n{body}\n}}\n",
                "utf-8",
            )
            pair.append(file)
        pairs.append((pair[0], pair[1]))
    return dict(zip(cases, compare(pairs), strict=True))


@pytest.mark.req("REQ-REF-012")
def test_tc_ref_017_a_changed_place_or_value_is_reported(tmp_path: Path) -> None:
    """TC-REF-017: a moved or swapped element and a changed value give differences.

    Example: the documentation of one alias moved to another.
    """
    result = found(tmp_path, DIFFERENT)

    assert [label for label, differences in result.items() if not differences] == []


@pytest.mark.req("REQ-REF-012")
def test_tc_ref_018_wrapping_is_no_difference(tmp_path: Path) -> None:
    """TC-REF-018: a paragraph wrapped elsewhere is the same text.

    Example: `one two / three` and `one / two three`.
    """
    assert found(tmp_path, SAME) == {label: [] for label in SAME}
