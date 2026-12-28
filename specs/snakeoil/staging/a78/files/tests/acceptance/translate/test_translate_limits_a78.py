# SPDX-License-Identifier: MPL-2.0
"""The limits of the translator, and the options and the call that change them (A-78).

Problems are asserted by kind, line, name and effect, each with a counter-case
(TR-DEM-002). The default recursion limit of Python is 1000.
"""

import io
import os
import subprocess
import sys
from pathlib import Path

import pytest

from snakeoil.translate import main

from .test_translate_demand import HEADER, function, line_of, translate

ROOT = Path(__file__).resolve().parents[3]


def checked(*statements: str) -> str:
    """A requirement class whose constraint method has the given lines."""
    lines = "".join(f"        {s}\n" for s in statements)
    return (
        '@requirement(id="R1")\nclass Checked:\n'
        f"    def constraint(self, c: Clock) -> bool:\n{lines}"
    )


def doubled(names: int) -> list[str]:
    """Local names that each use the one before twice, and a return of the last.

    The last name is 2 ** names - 1 parts, `>` and `1.0` make it 2 ** names + 1.
    """
    lines = [f"a{i} = a{i - 1} + a{i - 1}" for i in range(1, names)]
    return ["a0 = c.limit", *lines, f"return a{names - 1} > 1.0"]


def deep(names: int) -> str:
    """Local names that each add 1 to the one before: small, but nested deeply."""
    lines = [f"a{i} = a{i - 1} + 1.0" for i in range(1, names)]
    return checked("a0 = c.limit", *lines, f"return a{names - 1} > 1.0")


def asserts(plain: int, negated: int) -> list[str]:
    """Conditions of 3 parts (path, `>`, number) and of 4 (with a `not`)."""
    return [
        *["assert c.limit > 0.0"] * plain,
        *["assert not c.limit > 9.0"] * negated,
        "return True",
    ]


def nested(levels: int) -> str:
    """A chained comparison as the middle of the next one; it is written out twice."""
    text = "c.limit"
    for _ in range(levels):
        text = f"(0.0 < {text} < 1.0)"
    return text


def with_limits(*lines: str) -> str:
    """The header with these lines between its import and the part class."""
    old = "\n\n\nclass Clock"
    assert HEADER.count(old) == 1
    above = "\nimport snakeoil as so\n\n" + "\n".join(lines)
    return HEADER.replace(old, above + old)


def call(
    tmp_path: Path, body: str, *options: str, header: str = HEADER
) -> tuple[int, str, str | None]:
    """Exit code, messages and written result of a translation with options."""
    model, output = tmp_path / "m.pyoil", tmp_path / "out.sysml"
    model.write_text(header + body)
    out, err = io.StringIO(), io.StringIO()
    code = main([str(model), "-o", str(output), *options], stdout=out, stderr=err)
    assert out.getvalue() == ""
    return code, err.getvalue(), output.read_text() if output.exists() else None


@pytest.mark.req("REQ-DGN-029")
@pytest.mark.req("REQ-RQR-064")
@pytest.mark.parametrize(
    ("body", "line", "name"),
    [
        (checked(*doubled(14)), "def constraint", "Checked"),
        (function("checked", *doubled(14)), "def checked", "checked"),
        # 3331 * 3 + 2 * 4 = 10001
        (checked(*asserts(3331, 2)), "def constraint", "Checked"),
        (
            (
                '@requirement(id="R1")\nclass Checked:\n    subject = Clock\n'
                f"    constraint = lambda c: {nested(12)}\n"
            ),
            "constraint = lambda",
            "Checked",
        ),
    ],
    ids=["method", "function", "one above the limit", "lambda without local names"],
)
def test_tc_dgn_029_a_constraint_above_the_limit(
    tmp_path: Path, body: str, line: str, name: str
) -> None:
    """TC-DGN-029: a constraint of more parts than the limit is an error.

    Example: 14 names, each the one before added to itself: 16385 parts.
    """
    # Given a constraint that is larger than the limit when it is written out
    # When it is translated
    result = translate(tmp_path, body)

    # Then one error at the constraint names the requirement, the limit and both ways out
    (error,) = result.problems
    assert (error.kind, error.line) == ("error", line_of(result.source, line))
    words = (f"'{name}'", "10000", "--max-parts", "limits(max_parts=")
    assert all(word in error.text for word in words)
    # And nothing is written
    assert (result.code, result.written) == (1, None)


@pytest.mark.req("REQ-DGN-029")
@pytest.mark.req("REQ-RQR-064")
def test_tc_dgn_029_the_translator_ends(tmp_path: Path) -> None:
    """TC-DGN-029: the size is found without writing the constraint out.

    Example: 60 names, each the one before added to itself: about 10 ** 18 parts.
    """
    # Given a constraint that no computer can write out
    model = tmp_path / "m.pyoil"
    model.write_text(HEADER + checked(*doubled(60)))

    # When it is translated, with a time limit of 20 s (it takes well below 1 s)
    done = subprocess.run(
        [sys.executable, "-m", "snakeoil", "translate", str(model)],
        env={**os.environ, "PYTHONPATH": str(ROOT / "src")},
        check=False,
        capture_output=True,
        text=True,
        timeout=20,
    )

    # Then it ends with one error and writes nothing
    assert (done.returncode, done.stdout) == (1, "")
    assert done.stderr.count("error: ") == 1
    assert "10000" in done.stderr


@pytest.mark.req("REQ-DGN-029")
@pytest.mark.parametrize(
    "statements",
    # 2 ** 13 + 1 = 8193, and 3332 * 3 + 4 = 10000
    [doubled(13), asserts(3332, 1)],
    ids=["local names", "exactly the limit"],
)
def test_tc_dgn_029_a_constraint_up_to_the_limit(
    tmp_path: Path, statements: list[str]
) -> None:
    """TC-DGN-029: counter case.

    Example: 13 names, each the one before added to itself: 8193 parts.
    """
    # Given / When / Then
    result = translate(tmp_path, checked(*statements))
    assert (result.code, result.problems) == (0, [])
    assert result.written is not None


@pytest.mark.req("REQ-TRN-009")
@pytest.mark.parametrize(
    ("limit", "code"),
    [("16385", 0), ("16384", 1)],
    ids=["exactly the size", "one below"],
)
def test_tc_trn_019_the_part_limit_is_an_option(
    tmp_path: Path, limit: str, code: int
) -> None:
    """TC-TRN-019: `--max-parts N` replaces the limit of 10000.

    Example: 14 names, each the one before added to itself: 2 ** 14 + 1 = 16385 parts.
    """
    # Given a constraint of 16385 parts
    body = checked(*doubled(14))

    # When it is translated with a limit of its own
    found, messages, written = call(tmp_path, body, "--max-parts", limit)

    # Then the limit decides, and an error names the limit that was given
    assert (found, written is None) == (code, code == 1)
    assert (f"{limit} parts" in messages) == (code == 1)


@pytest.mark.req("REQ-TRN-009")
@pytest.mark.parametrize(
    ("in_file", "options", "refused_at"),
    [
        ("16385", (), None),
        ("16384", (), "16384"),
        ("5", ("--max-parts", "16385"), None),
        ("16385", ("--max-parts", "16384"), "16384"),
    ],
    ids=["file, the size", "file, one below", "option raises", "option lowers"],
)
def test_tc_trn_019_the_part_limit_in_the_file(
    tmp_path: Path, in_file: str, options: tuple[str, ...], refused_at: str | None
) -> None:
    """TC-TRN-019: `limits(max_parts=N)` counts, unless the option is given.

    Example: 16385 parts, the file says 16385 and the call `--max-parts 16384`: refused.
    """
    # Given a constraint of 16385 parts in a file with a limit of its own
    header = with_limits(f"so.limits(max_parts={in_file})")

    # When it is translated
    body = checked(*doubled(14))
    code, messages, written = call(tmp_path, body, *options, header=header)

    # Then the option decides, else the file
    assert (code, written is None) == ((0, False) if refused_at is None else (1, True))
    assert (messages == "") == (refused_at is None)
    assert f"{refused_at} parts" in messages or refused_at is None


@pytest.mark.req("REQ-TRN-009")
@pytest.mark.parametrize("raised", ["parts.pyoil", "m.pyoil"])
def test_tc_trn_019_each_file_has_its_own_part_limit(
    tmp_path: Path, raised: str
) -> None:
    """TC-TRN-019: the limit of a file says nothing about an imported one.

    Example: `parts.pyoil` has 16385 parts, and only `m.pyoil` raises its limit.
    """
    # Given a large constraint in an imported file, and the limit raised in one file
    raising = with_limits("so.limits(max_parts=16385)")
    headers = {name: HEADER for name in ("parts.pyoil", "m.pyoil")} | {raised: raising}
    (tmp_path / "parts.pyoil").write_text(
        headers["parts.pyoil"] + checked(*doubled(14))
    )
    main_header = headers["m.pyoil"].replace("class Clock", "class Watch")
    first = "from snakeoil import"
    main_header = main_header.replace(first, f"from parts import Clock\n{first}", 1)

    # When the importing file is translated
    code, messages, _ = call(
        tmp_path, "class Alarm(Clock):\n    pass\n", header=main_header
    )

    # Then only a limit in the large file itself helps
    assert code == (0 if raised == "parts.pyoil" else 1)
    assert ("parts.pyoil" in messages and "10000 parts" in messages) == (code == 1)


@pytest.mark.req("REQ-TRN-010")
@pytest.mark.req("REQ-TRN-011")
def test_tc_trn_020_the_recursion_limit_is_named(tmp_path: Path) -> None:
    """TC-TRN-020: the message says which limit was reached and how to raise it.

    Example: 400 names, each the one before plus 1.
    """
    # Given a small constraint that is nested more deeply than Python allows
    # When it is translated
    code, messages, written = call(tmp_path, deep(400))

    # Then the message names the file, the limit of Python and both ways out
    assert (code, written) == (2, None)
    assert "m.pyoil" in messages
    assert f"recursion limit of Python ({sys.getrecursionlimit()})" in messages
    assert "--recursion-limit" in messages
    assert "limits(recursion=" in messages


@pytest.mark.req("REQ-TRN-010")
def test_tc_trn_020_the_recursion_limit_is_an_option(tmp_path: Path) -> None:
    """TC-TRN-020: `--recursion-limit N` lets a deeper model through.

    Example: the same 400 names with the limit 20000.
    """
    # Given the recursion limit before the call
    before = sys.getrecursionlimit()

    # When the deep model is translated with a higher limit
    code, messages, written = call(tmp_path, deep(400), "--recursion-limit", "20000")

    # Then it is written: 399 additions
    assert (code, messages) == (0, "")
    assert written is not None
    assert written.count(" + 1.0") == 399
    # And the limit is the one from before again
    assert sys.getrecursionlimit() == before


@pytest.mark.req("REQ-TRN-010")
@pytest.mark.parametrize(
    ("in_file", "options", "code"),
    [
        ("20000", (), 0),
        ("1000", ("--recursion-limit", "20000"), 0),
        ("20000", ("--recursion-limit", "1000"), 2),
    ],
    ids=["file", "option raises", "option lowers"],
)
def test_tc_trn_020_the_recursion_limit_in_the_file(
    tmp_path: Path, in_file: str, options: tuple[str, ...], code: int
) -> None:
    """TC-TRN-020: `limits(recursion=N)` counts, unless the option is given.

    Example: the 400 names in a file that says `so.limits(recursion=20000)`.
    """
    # Given the recursion limit before the call, and a file with one of its own
    before = sys.getrecursionlimit()
    header = with_limits(f"so.limits(recursion={in_file})")

    # When the deep model is translated
    found, messages, written = call(tmp_path, deep(400), *options, header=header)

    # Then the option decides, else the file, and the limit is the old one again
    assert (found, written is None) == (code, code != 0)
    assert ("(1000)" in messages) == (code != 0)
    assert sys.getrecursionlimit() == before


@pytest.mark.req("REQ-TRN-012")
@pytest.mark.parametrize(
    "deep_text",
    [" + ".join(["1.0"] * 200_000), "- " * 200_000 + "1.0"],
    ids=["sum", "signs"],
)
def test_tc_trn_021_the_limit_of_the_parser(tmp_path: Path, deep_text: str) -> None:
    """TC-TRN-021: the parser of Python has a limit that no option raises.

    Example: a sum of 200000 terms.
    """
    # Given an expression that the parser of Python refuses
    body = checked(f"return c.limit > {deep_text}")

    # When it is translated with a high recursion limit
    code, messages, written = call(tmp_path, body, "--recursion-limit", "20000")

    # Then the message names the parser, and not an option that would not help
    assert (code, written) == (2, None)
    assert "m.pyoil" in messages
    assert "parser of Python" in messages
    assert "--recursion-limit" not in messages


@pytest.mark.req("REQ-TRN-013")
@pytest.mark.parametrize(
    "options",
    [
        ["--max-parts"],
        ["--max-parts", "many"],
        ["--max-parts", "0"],
        ["--max-parts", "5", "--max-parts", "6"],
        ["--recursion-limit"],
        ["--recursion-limit", "1e5"],
        ["--recursion-limit", "999"],
    ],
    ids=" ".join,
)
def test_tc_trn_022_a_bad_option(tmp_path: Path, options: list[str]) -> None:
    """TC-TRN-022: a bad value ends the call with the usage.

    Example: `--max-parts many`.
    """
    # Given a valid model
    body = function("fine", "return c.limit > 0.0")

    # When the call has an option without a usable value
    code, messages, written = call(tmp_path, body, *options)

    # Then the usage with both options is printed, and nothing is written
    assert (code, written) == (2, None)
    assert messages.startswith("usage: ")
    assert "[--max-parts N]" in messages
    assert "[--recursion-limit N]" in messages


@pytest.mark.req("REQ-TRN-013")
def test_tc_trn_022_the_lowest_values(tmp_path: Path) -> None:
    """TC-TRN-022: counter case.

    Example: `--max-parts 3 --recursion-limit 1000` and a constraint of 3 parts.
    """
    # Given / When / Then
    body = function("fine", "return c.limit > 0.0")
    options = ("--max-parts", "3", "--recursion-limit", "1000")
    code, messages, written = call(tmp_path, body, *options)
    assert (code, messages) == (0, "")
    assert written is not None


@pytest.mark.req("REQ-SYN-064")
@pytest.mark.parametrize(
    "lines",
    [
        ["so.limits(max_parts=20000)"],
        ["so.limits(recursion=5000)"],
        ["so.limits(max_parts=20000, recursion=5000)"],
        ["from snakeoil import limits", "", "limits(max_parts=20_000)"],
    ],
    ids=["parts", "recursion", "both", "imported name"],
)
def test_tc_syn_064_limits_in_the_file(tmp_path: Path, lines: list[str]) -> None:
    """TC-SYN-064: the call is accepted and nothing is written for it.

    Example: `so.limits(max_parts=20000)` below the imports.
    """
    # Given the same model without the call
    body = function("fine", "return c.limit > 0.0")
    _, _, plain = call(tmp_path, body)
    assert plain is not None

    # When the model with the call is translated
    code, messages, written = call(tmp_path, body, header=with_limits(*lines))

    # Then there is no message, and the result is the same
    assert (code, messages) == (0, "")
    assert written == plain


_FINE = function("fine", "return c.limit > 0.0")
_PLACE = "above the first definition"


@pytest.mark.req("REQ-DGN-030")
@pytest.mark.parametrize(
    ("header", "body", "wrong", "reason"),
    [
        (
            with_limits("so.limits(max_parts=5)", "so.limits(recursion=5000)"),
            _FINE,
            "so.limits(recursion=5000)",
            "second",
        ),
        (with_limits(), _FINE + "so.limits(max_parts=5)\n", "so.limits(", _PLACE),
        (
            with_limits("if True:", "    so.limits(max_parts=5)"),
            _FINE,
            "so.limits(",
            _PLACE,
        ),
        (
            with_limits(),
            "class Bell(Part):\n    so.limits(max_parts=5)\n",
            "so.limits(",
            _PLACE,
        ),
        *(
            (
                with_limits(f"so.limits({arguments})"),
                _FINE,
                "so.limits(",
                "whole number",
            )
            for arguments in (
                "",
                "20000",
                "parts=20000",
                "max_parts=0",
                "recursion=999",
                "max_parts=True",
                "max_parts=2e4",
                "max_parts=10 * 2000",
            )
        ),
    ],
    ids=[
        "twice",
        "below a definition",
        "inside an if",
        "inside a class",
        "no argument",
        "no keyword",
        "unknown keyword",
        "parts too low",
        "recursion too low",
        "a bool",
        "a float",
        "an expression",
    ],
)
def test_tc_dgn_030_a_wrong_call_of_limits(
    tmp_path: Path, header: str, body: str, wrong: str, reason: str
) -> None:
    """TC-DGN-030: a call that is not as REQ-SYN-064 says is an error.

    Example: `so.limits(max_parts=10 * 2000)`.
    """
    # Given a model with a wrong call of `limits`
    # When it is translated
    code, messages, written = call(tmp_path, body, header=header)

    # Then one error at the line of the call says what is wrong, and nothing is written
    line = line_of(header + body, wrong)
    assert (code, written) == (1, None)
    errors = [m for m in messages.splitlines() if ": error: " in m]
    assert len(errors) == 1, messages
    assert f"m.pyoil:{line}:" in errors[0]
    assert "limits" in errors[0]
    assert reason in errors[0]
