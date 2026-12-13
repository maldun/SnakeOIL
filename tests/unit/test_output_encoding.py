# SPDX-License-Identifier: LGPL-3.0-or-later
"""Finding H-1 of verification-report-g-mvp-3.md: the output was written in the encoding
of the locale. It is UTF-8 everywhere, and a failed write leaves the output file alone."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

SRC = Path(__file__).resolve().parents[2] / "src"
MODEL = 'from snakeoil import Part\n\n\nclass Box(Part):\n    """Gr\u00fc\u00dfe"""\n'
# a locale that cannot write the text, with Python's own UTF-8 fallbacks off
ASCII = {"LC_ALL": "C", "PYTHONUTF8": "0", "PYTHONCOERCECLOCALE": "0"}
LATIN = {"PYTHONUTF8": "0", "PYTHONIOENCODING": "latin-1"}


def _translate(
    tmp_path: Path, environment: dict[str, str], *options: str, model: str = MODEL
) -> subprocess.CompletedProcess[bytes]:
    path = tmp_path / "m.pyio"
    path.write_text(model, encoding="utf-8")
    return subprocess.run(
        [sys.executable, "-m", "snakeoil", "translate", str(path), *options],
        capture_output=True,
        check=False,
        env={**os.environ, **environment, "PYTHONPATH": str(SRC)},
    )


@pytest.mark.req("REQ-TRN-001")
def test_the_output_file_is_utf8_in_an_ascii_locale(tmp_path: Path) -> None:
    """Example: a docstring with umlauts, `-o out.sysml` under LC_ALL=C."""
    # Given an ASCII locale and an existing output file
    output = tmp_path / "out.sysml"
    output.write_text("old")
    # When the model is translated into it
    done = _translate(tmp_path, ASCII, "-o", str(output))
    # Then it holds the UTF-8 text
    assert done.returncode == 0, done.stderr
    assert "Gr\u00fc\u00dfe" in output.read_bytes().decode("utf-8")


@pytest.mark.req("REQ-TRN-001")
@pytest.mark.parametrize("environment", [ASCII, LATIN], ids=["ascii", "latin-1"])
def test_standard_output_is_utf8(tmp_path: Path, environment: dict[str, str]) -> None:
    """Example: the same model without `-o`."""
    # Given a locale that is not UTF-8, when the model is translated to stdout
    done = _translate(tmp_path, environment)
    # Then the bytes are UTF-8
    assert done.returncode == 0, done.stderr
    assert "Gr\u00fc\u00dfe" in done.stdout.decode("utf-8")


@pytest.mark.req("REQ-TRN-002")
def test_text_that_cannot_be_encoded_leaves_the_output_file(tmp_path: Path) -> None:
    """Example: a lone surrogate written as `\\ud800` in a docstring."""
    # Given a docstring that no encoding can write, and an existing output file
    model = 'from snakeoil import Part\n\n\nclass Box(Part):\n    """\\ud800"""\n'
    output = tmp_path / "out.sysml"
    output.write_text("old")
    # When the model is translated into it
    done = _translate(tmp_path, {}, "-o", str(output), model=model)
    # Then the translator fails with a message and the file is as before
    assert done.returncode == 2, done.stderr
    assert b"cannot write the output" in done.stderr
    assert b"Traceback" not in done.stderr
    assert output.read_text() == "old"
