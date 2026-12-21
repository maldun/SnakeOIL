"""Regression tests for the findings of the slice 2 verification (F-1, F-2, F-3, F-4).

Written first and seen red; each names the finding it covers.
"""

import io
from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_source
from snakeoil.translate import main

HEADER = "from snakeoil import Part, attribute\n\n\n"


def translate(*argv: str) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    code = main(list(argv), stdout=out, stderr=err)
    return code, out.getvalue(), err.getvalue()


@pytest.mark.req("REQ-TRN-002")
def test_f1_output_never_overwrites_the_model_file(tmp_path: Path) -> None:
    """F-1: `-o` naming the model file is refused, the model stays as it was.

    Example: `translate m.pyoil -o m.pyoil` used to replace the model with SysML.
    """
    # Given a model file
    model = tmp_path / "m.pyoil"
    model.write_text(HEADER + "class A(Part):\n    x: attribute[int]\n")
    before = model.read_text()

    # When translate is told to write its output over the model
    code, _, stderr = translate(str(model), "-o", str(model))

    # Then it fails with exit code 2, names the problem and leaves the model unchanged
    assert code == 2
    assert "same file" in stderr
    assert model.read_text() == before


@pytest.mark.req("REQ-TRN-002")
def test_f2_non_utf8_file_is_a_failure_with_a_message(tmp_path: Path) -> None:
    """F-2: a file that is not UTF-8 ends with a message and exit code 2.

    Example: byte 0xff at the start of a string.
    """
    # Given a model file with an invalid UTF-8 byte
    model = tmp_path / "bad.pyoil"
    model.write_bytes(b'x = "\xff"\n')

    # When translate is run on it
    code, stdout, stderr = translate(str(model))

    # Then it fails with exit code 2 and a message, without a traceback
    assert code == 2
    assert "UTF-8" in stderr
    assert "Traceback" not in stderr
    assert stdout == ""


@pytest.mark.req("REQ-TRN-002")
def test_f2_extremely_deep_input_is_a_failure_with_a_message(tmp_path: Path) -> None:
    """F-2: input too deeply nested for the parser ends with exit code 2.

    Example: a sum of 200000 terms.
    """
    # Given a model with a huge nested expression
    model = tmp_path / "deep.pyoil"
    model.write_text("x = " + " + ".join(["1"] * 200_000) + "\n")

    # When translate is run on it
    code, _, stderr = translate(str(model))

    # Then it fails with exit code 2 and says why, without a traceback
    assert code == 2
    assert "nested" in stderr.lower() or "too large" in stderr.lower()
    assert "Traceback" not in stderr


@pytest.mark.req("REQ-TRN-001")
def test_f3_byte_order_mark_is_accepted(tmp_path: Path) -> None:
    """F-3: a UTF-8 file with a byte order mark is read like any other.

    Example: editors on some systems add the mark.
    """
    # Given a valid model that starts with a byte order mark
    model = tmp_path / "bom.pyoil"
    model.write_bytes(
        b"\xef\xbb\xbf" + (HEADER + "class A(Part):\n    pass\n").encode()
    )

    # When translate is run on it
    code, stdout, _ = translate(str(model))

    # Then it succeeds
    assert code == 0
    assert "part def A {" in stdout


def read(source: str) -> Diagnostics:
    diagnostics = Diagnostics()
    read_source(source, "m.pyoil", diagnostics)
    return diagnostics


def unsupported(diagnostics: Diagnostics) -> list[tuple[int, str]]:
    return [
        (p.line, p.name)
        for p in diagnostics.problems
        if p.kind == "error" and "unsupported" in p.message.lower()
    ]


@pytest.mark.req("REQ-RDR-006")
@pytest.mark.parametrize(
    ("source", "line"),
    [
        (HEADER + "class A(Part):\n    pass\n\n\nclass B(A, int):\n    pass\n", 8),
        (HEADER + "class C(bytes):\n    pass\n", 4),
        ("import snakeoil\n\n\nclass D(snakeoil.Part):\n    pass\n", 4),
        (HEADER + "class E(Part, object):\n    pass\n", 4),
        ("class Celsius(float):\n    x = 1\n", 2),
    ],
    ids=[
        "part base next to an int base",
        "unknown base class",
        "base written as attribute",
        "several bases",
        "statement in a unit type",
    ],
)
def test_f4_classes_the_reader_cannot_use_are_reported(source: str, line: int) -> None:
    """F-4: a class that is not read must not vanish silently.

    Example: `class B(A, int)` with A a part is reported (a plain `class B(A)` is a specialization since slice 7, REQ-SRD-063).
    """
    # Given source with a class the reader does not support
    # When read_source is run
    diagnostics = read(source)

    # Then it is reported as unsupported at its line
    assert [item[0] for item in unsupported(diagnostics)] == [line]


@pytest.mark.req("REQ-RDR-006")
@pytest.mark.parametrize(
    "signature",
    [
        "self, *args: int",
        "self, *, limit: float",
        "setpoint: float",
        "self, **rest: int",
    ],
    ids=["varargs", "keyword-only", "first parameter is not self", "keyword arguments"],
)
def test_f4_odd_port_signatures_are_reported(signature: str) -> None:
    """F-4: parameters that cannot be inputs are reported, not skipped.

    Example: `def status(self, *args: int)`.
    """
    # Given a part with a signature port with a parameter form the model cannot express
    source = (
        "from snakeoil import Part, port\n\n\nclass A(Part):\n    @port\n"
        f"    def status({signature}) -> float:\n        raise NotImplementedError\n"
    )

    # When read_source is run
    diagnostics = read(source)

    # Then an unsupported error is reported at the def line
    assert [item[0] for item in unsupported(diagnostics)] == [6]
