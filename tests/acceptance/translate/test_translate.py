"""Checks of the translate command (system level, stage 1)."""

import io
from pathlib import Path

import pytest

from snakeoil.translate import main

ROOT = Path(__file__).resolve().parents[3]
EXAMPLE = ROOT / "examples" / "thermostat_structure.pyoil"
GOLDEN = ROOT / "tests" / "helpers" / "golden" / "thermostat_structure.sysml"


def translate(*argv: str) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    code = main(list(argv), stdout=out, stderr=err)
    return code, out.getvalue(), err.getvalue()


@pytest.mark.req("REQ-TRN-001")
def test_tc_trn_001_output_goes_to_stdout_or_to_the_given_file(tmp_path: Path) -> None:
    """TC-TRN-001: without -o the text is on stdout; with -o it is in the file.

    Example: both equal the golden file.
    """
    # Given the example model and an output path
    target = tmp_path / "out.sysml"

    # When translate is run without and with -o
    code1, stdout1, _ = translate(str(EXAMPLE))
    code2, stdout2, _ = translate(str(EXAMPLE), "-o", str(target))

    # Then stdout equals the golden file without -o
    assert (code1, stdout1) == (0, GOLDEN.read_text())
    # And with -o the file equals the golden file and stdout is empty
    assert code2 == 0
    assert target.read_text() == GOLDEN.read_text()
    assert stdout2 == ""


@pytest.mark.req("REQ-TRN-002")
def test_tc_trn_002_exit_codes_0_1_2(tmp_path: Path) -> None:
    """TC-TRN-002: 0 for a clean model, 1 for a model with an error, 2 for a failure.

    Example: an undefined type gives 1 and writes nothing to stdout.
    """
    # Given a clean model, a model with an undefined type and a path that cannot be read
    bad = tmp_path / "bad.pyoil"
    bad.write_text(
        "from snakeoil import Part, attribute\n\n\nclass A(Part):\n    x: attribute[Foo]\n"
    )
    unreadable = tmp_path / "folder"
    unreadable.mkdir()

    # When translate is run on each
    clean = translate(str(EXAMPLE))
    broken = translate(str(bad))
    failing = translate(str(unreadable))

    # Then the exit codes are 0, 1 and 2 (exact numbers)
    assert (clean[0], broken[0], failing[0]) == (0, 1, 2)
    # And the model with the error wrote nothing to stdout and its problem to stderr
    assert broken[1] == ""
    assert "Foo" in broken[2]


@pytest.mark.req("REQ-TRN-003")
def test_tc_trn_003_missing_model_file_is_named(tmp_path: Path) -> None:
    """TC-TRN-003: a missing model file is named and ends with exit code 2.

    Example: `translate nope.pyoil`.
    """
    # Given no file nope.pyoil
    # When translate is run on it
    code, stdout, stderr = translate(str(tmp_path / "nope.pyoil"))

    # Then the path is named on stderr and the exit code is 2
    assert "nope.pyoil" in stderr
    assert code == 2
    assert stdout == ""
