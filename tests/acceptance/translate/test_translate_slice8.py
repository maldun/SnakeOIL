"""Checks of the translate command on the corpus package examples (slice 8) (stage 1)."""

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


@pytest.mark.req("REQ-STR-028")
@pytest.mark.req("REQ-STR-029")
@pytest.mark.req("REQ-STR-030")
@pytest.mark.req("REQ-STR-031")
@pytest.mark.req("REQ-STR-032")
@pytest.mark.req("REQ-STR-033")
@pytest.mark.req("REQ-STR-034")
@pytest.mark.parametrize("name", ["packages", "comments", "documentation"])
def test_tc_trn_008_the_package_examples_are_translated_to_the_golden_text(
    name: str,
) -> None:
    """TC-TRN-008: `translate` on each package example gives exit 0 and the golden text.

    Example: `examples/corpus_comments.pyoil`.
    """
    # Given a package example
    example = ROOT / "examples" / f"corpus_{name}.pyoil"

    # When translate is run on it
    code, text, err = translate(example)

    # Then the exit code is 0, nothing is reported and the text equals the golden file
    assert code == 0
    assert err == ""
    assert text == (GOLDEN / f"corpus_{name}.sysml").read_text()


@pytest.mark.req("REQ-STR-034")
def test_tc_trn_008_a_library_type_is_written_qualified(tmp_path: Path) -> None:
    """TC-TRN-008: `isq.TorqueValue` as the type of an attribute is `ISQ::TorqueValue`.

    Example: `attribute torque : ISQ::TorqueValue;`.
    """
    # Given a part with a member typed by the qualified library name
    model = tmp_path / "axle.pyoil"
    model.write_text(
        "import snakeoil.lib.isq as isq\n"
        "from snakeoil import Part, attribute\n\n\n"
        "class Axle(Part):\n"
        "    torque: attribute[isq.TorqueValue]\n"
    )

    # When translate is run on it
    code, text, err = translate(model)

    # Then the line has the qualified type
    assert code == 0, err
    assert "        attribute torque : ISQ::TorqueValue;" in text.splitlines()
