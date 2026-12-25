# SPDX-License-Identifier: MPL-2.0
"""What A-81 changes: only a top-level call sets limits, and one warning less.

Problems are asserted by kind, line and effect, each with a counter-case
(TR-DEM-002). The default recursion limit of Python is 1000.
"""

from pathlib import Path

import pytest

from .test_translate_demand import function, line_of, translate
from .test_translate_demand_problems import valued, version
from .test_translate_limits_a78 import call, checked, with_limits

_FINE = function("fine", "return c.limit > 0.0")
# as a setting, a limit of 1 part would refuse `c.limit > 0.0`
_CALL = "so.limits(max_parts=1)"


@pytest.mark.req("REQ-DGN-030")
@pytest.mark.parametrize(
    ("lines", "body", "place", "kind"),
    [
        (["if True:", f"    {_CALL}"], _FINE, "if True:", "warning"),
        ([f"x = {_CALL}"], _FINE, "x = so.limits", "warning"),
        ([], _FINE + f"\n\ndef helper():\n    {_CALL}\n", "def helper", "warning"),
        ([], f"class Bell(Part):\n    {_CALL}\n", "so.limits(", "error"),
        (
            [],
            function("bad", f"return c.limit > 0.0 and {_CALL} is None"),
            "so.limits(",
            "error",
        ),
    ],
    ids=["in an if", "in an assignment", "in a function", "in a part", "in a rule"],
)
def test_tc_dgn_030_a_call_elsewhere_is_no_setting(
    tmp_path: Path, lines: list[str], body: str, place: str, kind: str
) -> None:
    """TC-DGN-030: counter case, the message is that of the place.

    Example: `if True: so.limits(max_parts=1)` is ignored with a warning.
    """
    # Given a call of `limits` that is no top-level statement
    header = with_limits(*lines)

    # When the model is translated
    code, messages, written = call(tmp_path, body, header=header)

    # Then one message at the place, none of `limits`, and no limit of 1 part
    (message,) = messages.splitlines()
    assert f"m.pyoil:{line_of(header + body, place)}:" in message
    assert f": {kind}: " in message
    assert "[limits]" not in message
    assert "more than" not in message
    assert (code, written is None) == ((0, False) if kind == "warning" else (1, True))


@pytest.mark.req("REQ-TRN-010")
@pytest.mark.req("REQ-SYN-064")
def test_tc_trn_020_a_long_sum_under_the_limit_in_the_file(tmp_path: Path) -> None:
    """TC-TRN-020: the limit of the file counts however long an expression is.

    Example: a sum of 1000 terms below `so.limits(recursion=20000)`.
    """
    # Given a deep expression and the limit in the same file
    body = checked("return c.limit > " + " + ".join(["1.0"] * 1000))
    header = with_limits("so.limits(recursion=20000)")

    # When it is translated
    code, messages, written = call(tmp_path, body, header=header)

    # Then it is written without a message
    assert (code, messages) == (0, "")
    assert written is not None


@pytest.mark.req("REQ-DGN-026")
@pytest.mark.req("REQ-RQR-061")
def test_tc_dgn_026_no_warning_beside_an_error(tmp_path: Path) -> None:
    """TC-DGN-026: the warning waits until its version is read without an error.

    Example: `longets = 5.0` beside `longest = c.limit`, which is no constant.
    """
    # Given a version with a new value and a wrong one
    body = valued("longest = 60.0") + version("longest = c.limit", "longets = 5.0")

    # When it is translated
    result = translate(tmp_path, body)

    # Then there is the error alone, and nothing is written
    (error,) = result.problems
    assert error.kind == "error"
    assert error.line == line_of(result.source, "longest = c.limit")
    assert (result.code, result.written) == (1, None)


@pytest.mark.req("REQ-DGN-026")
@pytest.mark.req("REQ-RQR-061")
def test_tc_dgn_026_the_error_of_another_requirement(tmp_path: Path) -> None:
    """TC-DGN-026: counter case.

    Example: `longets = 5.0` in the version, the unknown `c.nothing` in `bad`.
    """
    # Given an error in another requirement than the version with the new value
    body = valued("longest = 60.0") + version("longets = 5.0")
    body += "\n\n" + function("bad", "return c.nothing > 0.0")

    # When it is translated
    result = translate(tmp_path, body)

    # Then the warning stays beside the error
    warning, error = sorted(result.problems, key=lambda p: p.line)
    assert (warning.kind, warning.name) == ("warning", "longets")
    assert error.kind == "error"
    assert (result.code, result.written) == (1, None)
