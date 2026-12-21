"""Check of the translate command for amendment A-22: a class without a base (stage 1)."""

import io
from pathlib import Path

import pytest

from snakeoil.translate import main


@pytest.mark.req("REQ-SRD-108")
def test_tc_trn_010_a_model_with_a_class_without_a_base_is_not_translated(
    tmp_path: Path,
) -> None:
    """TC-TRN-010: the command reports the class and writes nothing.

    Example: `class Wheel:` on line 4 gives exit code 1 and no output file.
    """
    # Given a model whose only class has no base
    model = tmp_path / "wheel.pyoil"
    model.write_text(
        "from snakeoil import attribute\n\n\nclass Wheel:\n    radius: attribute[float]\n"
    )
    target = tmp_path / "wheel.sysml"

    # When it is translated
    out, err = io.StringIO(), io.StringIO()
    code = main([str(model), "-o", str(target)], stdout=out, stderr=err)

    # Then the exit code is 1, nothing is written and the message names file, line and class
    assert code == 1
    assert out.getvalue() == ""
    assert not target.exists()
    assert f"{model}:4:" in err.getvalue()
    assert "Wheel" in err.getvalue()
