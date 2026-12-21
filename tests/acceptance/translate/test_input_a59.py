# SPDX-License-Identifier: MPL-2.0
"""A-59: what the translate command does with the model file and with an output that is the model
(REQ-TRN-007, REQ-TRN-008). The expectations come from the documents (UTF-8 and its byte order
mark, exit code 2 of REQ-TRN-002), not from a run."""

import io
from pathlib import Path

import pytest

from snakeoil.translate import main

MODEL = "from snakeoil import Part\n\n\nclass Box(Part):\n    pass\n"
BOM = b"\xef\xbb\xbf"


def _run(*arguments: str) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    code = main(list(arguments), stdout=out, stderr=err)
    return code, out.getvalue(), err.getvalue()


@pytest.mark.req("REQ-TRN-008")
def test_tc_trn_018_a_model_with_and_without_a_byte_order_mark_gives_the_same_text(
    tmp_path: Path,
) -> None:
    """TC-TRN-018: `EF BB BF` at the start of the file is not part of the model."""
    # Given the same model, once with a byte order mark
    plain, marked = tmp_path / "plain.pyoil", tmp_path / "plain_b.pyoil"
    plain.write_bytes(MODEL.encode("utf-8"))
    marked.write_bytes(BOM + MODEL.encode("utf-8"))
    # When both are translated
    code_a, text_a, _ = _run(str(plain))
    code_b, text_b, _ = _run(str(marked))
    # Then both succeed, and the text is the same but for the package name
    assert (code_a, code_b) == (0, 0)
    assert text_a.replace("plain", "X") == text_b.replace("plain_b", "X")


@pytest.mark.req("REQ-TRN-008")
def test_tc_trn_018_a_model_that_is_not_utf_8_is_said_and_exits_with_2(
    tmp_path: Path,
) -> None:
    """TC-TRN-018: the byte 0xff is no UTF-8; exit code 2, a message, no output."""
    # Given a model with a byte that is no UTF-8
    path, output = tmp_path / "bad.pyoil", tmp_path / "out.sysml"
    path.write_bytes(MODEL.encode("utf-8") + b"# \xff\n")
    # When it is translated into a file
    code, text, error = _run(str(path), "-o", str(output))
    # Then the translator failed, says why, and wrote nothing
    assert code == 2
    assert "the file is not valid UTF-8" in error
    assert text == "" and not output.exists()
    assert "Traceback" not in error


@pytest.mark.req("REQ-TRN-007")
def test_tc_trn_017_an_output_that_is_the_model_is_refused(tmp_path: Path) -> None:
    """TC-TRN-017: `translate m.pyoil -o m.pyoil` leaves the model as it is."""
    # Given a model
    path = tmp_path / "m.pyoil"
    path.write_text(MODEL, encoding="utf-8")
    # When the output is the model itself
    code, _, error = _run(str(path), "-o", str(path))
    # Then the translator refuses, names the file, and the model is unchanged
    assert code == 2
    assert f"the output is the same file as the model: {path}" in error
    assert path.read_text(encoding="utf-8") == MODEL


@pytest.mark.req("REQ-TRN-007")
def test_tc_trn_017_an_output_that_is_a_link_to_the_model_is_refused(
    tmp_path: Path,
) -> None:
    """TC-TRN-017: a link to the model is the model."""
    # Given a model and a link to it
    path, link = tmp_path / "m.pyoil", tmp_path / "link.sysml"
    path.write_text(MODEL, encoding="utf-8")
    link.symlink_to(path)
    # When the link is the output
    code, _, error = _run(str(path), "-o", str(link))
    # Then the translator refuses and the model is unchanged
    assert code == 2 and "same file as the model" in error
    assert path.read_text(encoding="utf-8") == MODEL
