"""Check of the translate command for amendment A-30 (stage 1): order of the file."""

import io
from pathlib import Path

import pytest

from snakeoil.translate import main

MODEL = """from snakeoil import Part, comment

comment("first")


class Engine(Part): ...


comment("second", about=Engine)


class Wheel(Part): ...
"""


@pytest.mark.req("REQ-STR-042")
def test_tc_trn_013_translate_keeps_the_order_of_the_model_file(tmp_path: Path) -> None:
    """TC-TRN-013: comments and parts come out in the order they were written.

    Example: the first comment of the file stays before the first part.
    """
    # Given a model file with comments between its parts
    source = tmp_path / "order.pyoil"
    source.write_text(MODEL)
    out, err = io.StringIO(), io.StringIO()

    # When translate is run on it
    code = main([str(source)], stdout=out, stderr=err)

    # Then exit code 0 and the elements in file order
    assert (code, err.getvalue()) == (0, "")
    marks = ["first", "part def Engine", "second", "part def Wheel"]
    found = [out.getvalue().index(mark) for mark in marks]
    assert found == sorted(found)
