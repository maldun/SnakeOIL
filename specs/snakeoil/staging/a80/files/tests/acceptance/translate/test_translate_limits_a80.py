# SPDX-License-Identifier: MPL-2.0
"""The texts that A-80 changes: the limits of the translator and one warning.

Problems are asserted by kind, line, name and effect, each with a counter-case
(TR-DEM-002). The default recursion limit of Python is 1000.
"""

import sys
from pathlib import Path

import pytest

from .test_translate_demand import HEADER, function, line_of, translate
from .test_translate_limits_a78 import call, checked, deep, with_limits

_HIGHEST = 2**31 - 1  # Python takes no larger recursion limit
_FINE = function("fine", "return c.limit > 0.0")


def importing(header: str) -> str:
    """The header of a file that imports `Clock` from `parts.pyoil`."""
    first = "from snakeoil import"
    assert first in header
    header = header.replace("class Clock", "class Watch")
    return header.replace(first, f"from parts import Clock\n{first}", 1)


@pytest.mark.req("REQ-TRN-011")
@pytest.mark.parametrize(
    "body",
    [deep(400), checked("return c.limit > " + " + ".join(["1.0"] * 1000))],
    ids=["400 local names", "a sum of 1000 terms"],
)
def test_tc_trn_020_the_imported_file_is_named(tmp_path: Path, body: str) -> None:
    """TC-TRN-020: the message names the file that is too deep.

    Example: `m.pyoil` imports `parts.pyoil`, which has 400 names that each add 1.
    """
    # Given a deep constraint in an imported file
    parts, model = tmp_path / "parts.pyoil", tmp_path / "m.pyoil"
    parts.write_text(HEADER + body)

    # When the importing file is translated
    alarm = "class Alarm(Clock):\n    pass\n"
    code, messages, written = call(tmp_path, alarm, header=importing(HEADER))

    # Then the message names that file
    assert (code, written) == (2, None)
    assert messages.startswith(f"cannot read {parts}: ")
    # And says where a limit in the file counts
    assert f"recursion limit of Python ({sys.getrecursionlimit()})" in messages
    assert "--recursion-limit N" in messages
    assert f"limits(recursion=N) in {model}" in messages


@pytest.mark.req("REQ-TRN-011")
def test_tc_trn_020_the_named_file_is_named(tmp_path: Path) -> None:
    """TC-TRN-020: counter case.

    Example: the 400 names in `m.pyoil`, which imports a small `parts.pyoil`.
    """
    # Given a deep constraint in the translated file, which imports another
    (tmp_path / "parts.pyoil").write_text(HEADER)

    # When it is translated
    code, messages, written = call(tmp_path, deep(400), header=importing(HEADER))

    # Then the message names the translated file, and no other
    assert (code, written) == (2, None)
    assert messages.startswith(f"cannot read {tmp_path / 'm.pyoil'}: ")
    assert "parts.pyoil" not in messages
    assert "limits(recursion=N) in " not in messages


@pytest.mark.req("REQ-TRN-012")
@pytest.mark.parametrize(
    ("statements", "reason"),
    [
        (
            [f"return c.limit > {'(' * 201}1.0{')' * 201}"],
            "too many nested parentheses",
        ),
        (
            # the method body is two levels deep already
            [
                *["    " * i + "if c.limit > 0.0:" for i in range(98)],
                "    " * 98 + "assert c.limit > 0.0",
                "return True",
            ],
            "too many levels of indentation",
        ),
    ],
    ids=["parentheses", "indentation"],
)
def test_tc_trn_021_a_limit_with_a_line(
    tmp_path: Path, statements: list[str], reason: str
) -> None:
    """TC-TRN-021: counter case, a limit that the parser reports as a syntax error.

    Example: 201 nested parentheses.
    """
    # Given a model that the parser of Python refuses with a line
    # When it is translated
    result = translate(tmp_path, checked(*statements))

    # Then it is a syntax error of the model, at that line
    (error,) = result.problems
    assert (error.kind, result.code, result.written) == ("error", 1, None)
    assert error.line > 0
    assert reason in error.text
    assert "[syntax]" in error.text


@pytest.mark.req("REQ-TRN-009")
@pytest.mark.req("REQ-TRN-010")
def test_tc_trn_022_the_highest_values(tmp_path: Path) -> None:
    """TC-TRN-022: the highest value of both limits is allowed.

    Example: `--max-parts 2147483647 --recursion-limit 2147483647`.
    """
    # Given the recursion limit before the call
    before = sys.getrecursionlimit()

    # When both options have the highest value
    options = ("--max-parts", str(_HIGHEST), "--recursion-limit", str(_HIGHEST))
    code, messages, written = call(tmp_path, _FINE, *options)

    # Then the model is written, and the limit is the old one again
    assert (code, messages) == (0, "")
    assert written is not None
    assert sys.getrecursionlimit() == before


@pytest.mark.req("REQ-TRN-013")
@pytest.mark.parametrize("option", ["--max-parts", "--recursion-limit"])
def test_tc_trn_022_above_the_highest_value(tmp_path: Path, option: str) -> None:
    """TC-TRN-022: one more than the highest value is a bad call.

    Example: `--max-parts 2147483648`.
    """
    # Given / When
    code, messages, written = call(tmp_path, _FINE, option, str(_HIGHEST + 1))

    # Then the usage is printed, and nothing is written
    assert (code, written) == (2, None)
    assert messages.startswith("usage: ")


@pytest.mark.req("REQ-DGN-030")
@pytest.mark.parametrize(
    ("arguments", "reason"),
    [
        ("max_parts=5, max_parts=20000", "once"),
        ("recursion=5000, recursion=5000", "once"),
        (f"max_parts={_HIGHEST + 1}", str(_HIGHEST)),
        (f"recursion={_HIGHEST + 1}", str(_HIGHEST)),
    ],
    ids=["parts twice", "recursion twice", "parts too high", "recursion too high"],
)
def test_tc_dgn_030_a_setting_twice_or_too_high(
    tmp_path: Path, arguments: str, reason: str
) -> None:
    """TC-DGN-030: a setting is given once, with a value up to 2147483647.

    Example: `so.limits(max_parts=5, max_parts=20000)`.
    """
    # Given a model with such a call
    header = with_limits(f"so.limits({arguments})")

    # When it is translated
    code, messages, written = call(tmp_path, _FINE, header=header)

    # Then one error at the line of the call says what is wrong, and nothing is written
    line = line_of(header + _FINE, "so.limits(")
    assert (code, written) == (1, None)
    errors = [m for m in messages.splitlines() if ": error: " in m]
    assert len(errors) == 1, messages
    assert f"m.pyoil:{line}:" in errors[0]
    assert "limits" in errors[0]
    assert reason in errors[0]


def _false_in(name: str, value: str = "c.limit") -> str:
    """A requirement function with the written False as one result."""
    return function(name, f"return {value} > 0.0 if c.limit > 1.0 else False")


@pytest.mark.req("REQ-DGN-017")
@pytest.mark.req("REQ-RQR-050")
def test_tc_dgn_017_no_warning_beside_an_error(tmp_path: Path) -> None:
    """TC-DGN-017: the warning waits until its requirement is read without an error.

    Example: the unknown value `c.nothing` beside the written `False`.
    """
    # Given a requirement with a written False and an error
    # When it is translated
    result = translate(tmp_path, _false_in("bad", "c.nothing"))

    # Then there is the error alone, and nothing is written
    (error,) = result.problems
    assert (error.kind, error.line) == ("error", line_of(result.source, "c.nothing"))
    assert (result.code, result.written) == (1, None)


@pytest.mark.req("REQ-DGN-017")
@pytest.mark.req("REQ-RQR-050")
def test_tc_dgn_017_the_error_of_another_requirement(tmp_path: Path) -> None:
    """TC-DGN-017: counter case.

    Example: the written `False` in `good`, the unknown value in `bad`.
    """
    # Given an error in another requirement than the one with the written False
    body = _false_in("good") + "\n\n" + function("bad", "return c.nothing > 0.0")

    # When it is translated
    result = translate(tmp_path, body)

    # Then the warning stays beside the error
    warning, error = sorted(result.problems, key=lambda p: p.line)
    assert (warning.kind, error.kind) == ("warning", "error")
    assert "'good'" in warning.text
    assert (result.code, result.written) == (1, None)
