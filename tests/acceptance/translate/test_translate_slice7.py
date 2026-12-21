"""Checks of the translate command on the corpus structure examples (slice 7) (stage 1)."""

import io
from pathlib import Path

import pytest

from snakeoil.translate import main

ROOT = Path(__file__).resolve().parents[3]
GOLDEN = ROOT / "tests" / "helpers" / "golden"


def translate(path: Path) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    code = main([str(path)], stdout=out, stderr=err)
    return code, out.getvalue(), err.getvalue()


@pytest.mark.req("REQ-STR-021")
@pytest.mark.req("REQ-STR-022")
@pytest.mark.req("REQ-STR-023")
@pytest.mark.req("REQ-STR-024")
@pytest.mark.req("REQ-STR-025")
@pytest.mark.req("REQ-STR-026")
@pytest.mark.req("REQ-STR-027")
@pytest.mark.parametrize(
    "name", ["parts", "generalization", "subsetting", "redefinition"]
)
def test_tc_trn_007_the_corpus_examples_are_translated_to_the_golden_text(
    name: str,
) -> None:
    """TC-TRN-007: `translate` on each corpus example gives exit 0 and the golden text.

    Example: `examples/corpus_redefinition.pyoil`.
    """
    # Given a corpus example
    example = ROOT / "examples" / f"corpus_{name}.pyoil"

    # When translate is run on it
    code, text, err = translate(example)

    # Then the exit code is 0, nothing is reported and the text equals the golden file
    assert code == 0
    assert err == ""
    assert text == (GOLDEN / f"corpus_{name}.sysml").read_text()


@pytest.mark.req("REQ-STR-027")
def test_tc_trn_007_a_member_may_redefine_the_member_of_the_same_name(
    tmp_path: Path,
) -> None:
    """TC-TRN-007: `cyl = redefines(Engine.cyl)` in a subclass keeps the name (PRT-17).

    Example: `part cyl : Cylinder[4] redefines cyl;`.
    """
    # Given a model whose member redefines the member of the same name
    model = tmp_path / "same_name_redefinition.pyoil"
    model.write_text(
        "from typing import Literal\n\n"
        "from snakeoil import Many, Part, redefines\n\n\n"
        "class Cylinder(Part): ...\n\n\n"
        "class Engine(Part):\n"
        "    cyl: Many[Cylinder, Literal[4], Literal[6]]\n\n\n"
        "class SmallEngine(Engine):\n"
        "    cyl: Many[Cylinder, Literal[4]] = redefines(Engine.cyl)\n"
    )

    # When translate is run on it
    code, text, err = translate(model)

    # Then the text equals the golden file
    assert code == 0, err
    assert text == (GOLDEN / "same_name_redefinition.sysml").read_text()
