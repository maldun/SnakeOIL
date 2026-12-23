# SPDX-License-Identifier: MPL-2.0
"""The demand forms of G-BEHAVIOR.DEMAND through the translate command (stage 1).

Expected blocks are written by hand from the requirement texts (TR-DEM-001). Problems are
asserted by kind, line, name and effect (TR-DEM-002). The shared header has 9 lines, so
the body of a model starts at line 10.
"""

import io
import re
from dataclasses import dataclass
from pathlib import Path

import pytest

from snakeoil.translate import main

HEADER = (
    "from snakeoil import Part, always, attribute, requirement, unsafe\n\n\n"  # 1-3
    "class Clock(Part):\n"  # 4
    "    elapsed: attribute[float]\n"  # 5
    "    limit: attribute[float]\n"  # 6
    "    ringing: attribute[bool]\n"  # 7
    "\n\n"  # 8-9
)
_PROBLEM = re.compile(
    r"^.*?:(?P<line>\d+):\d+: (?P<kind>error|warning): (?P<message>.*) \[(?P<name>.*)\]$"
)


@dataclass
class Found:
    """One problem the translator printed."""

    kind: str
    line: int
    name: str
    message: str

    @property
    def text(self) -> str:
        """The message with the name, as the user reads it."""
        return f"{self.message} [{self.name}]"


@dataclass
class Result:
    """What one run of the translate command gave."""

    code: int
    written: str | None  # the output file, None if there is none
    stdout: str
    problems: list[Found]
    source: str

    def errors(self) -> list[Found]:
        """The problems of the kind error."""
        return [p for p in self.problems if p.kind == "error"]

    def definition(self, short: str) -> list[str]:
        """The lines of the requirement definition with the given id."""
        assert self.written is not None, self.problems
        lines = self.written.splitlines()
        start = next(
            i
            for i, line in enumerate(lines)
            if line.startswith(f"    requirement def <'{short}'> ")
        )
        return lines[start : lines.index("    }", start) + 1]


def translate(tmp_path: Path, body: str) -> Result:
    """Translate HEADER + body into an output file."""
    model, output = tmp_path / "m.pyoil", tmp_path / "out.sysml"
    output.unlink(missing_ok=True)
    model.write_text(HEADER + body)
    out, err = io.StringIO(), io.StringIO()
    code = main([str(model), "-o", str(output)], stdout=out, stderr=err)
    problems = [
        Found(m["kind"], int(m["line"]), m["name"], m["message"])
        for m in map(_PROBLEM.match, err.getvalue().splitlines())
        if m
    ]
    written = output.read_text() if output.exists() else None
    return Result(code, written, out.getvalue(), problems, HEADER + body)


def line_of(source: str, snippet: str) -> int:
    """The line number of the one place where the snippet stands."""
    assert source.count(snippet) == 1, snippet
    return source[: source.index(snippet)].count("\n") + 1


def block(condition: str, *, always: bool = False) -> list[str]:
    """The lines of one `require constraint` block."""
    mark = ["        // always"] if always else []
    return [
        *mark,
        "        require constraint {",
        f"            {condition}",
        "        }",
    ]


def definition(header: str, *parts: list[str] | str) -> list[str]:
    """A requirement definition from its header and its lines or blocks."""
    lines = [f"    requirement def {header} {{"]
    for part in parts:
        lines += [f"        {part}"] if isinstance(part, str) else part
    return [*lines, "    }"]


SUBJECT = "subject c : Clock;"
LONG = (
    '@requirement(id="R1")\n'
    "class Long:\n"
    "    longest = 60.0\n\n"
    "    def constraint(self, c: Clock) -> bool:\n"
    "        return c.elapsed <= self.longest\n\n\n"
)


def function(name: str, *statements: str, short: str = "R1") -> str:
    """A requirement function on the clock with the given statements."""
    body = "".join(f"    {s}\n" for s in statements)
    return f'@requirement(id="{short}")\ndef {name}(c: Clock) -> bool:\n{body}\n\n'


@pytest.mark.req("REQ-RQR-036")
@pytest.mark.req("REQ-SYN-043")
def test_tc_syn_043_a_function_is_a_requirement(tmp_path: Path) -> None:
    """TC-SYN-043: a marked function is a requirement on the type of its parameter.

    Example: `def positive(c: Clock) -> bool: return c.limit > 0.0`.
    """
    # Given a requirement function
    body = function("positive", "return c.limit > 0.0")

    # When it is translated
    result = translate(tmp_path, body)

    # Then the definition has the subject and one block
    assert result.code == 0
    assert result.definition("R1") == definition(
        "<'R1'> positive", SUBJECT, block("c.limit > 0.0")
    )


@pytest.mark.req("REQ-RQR-037")
@pytest.mark.req("REQ-SYN-044")
def test_tc_syn_044_a_constraint_method_with_self(tmp_path: Path) -> None:
    """TC-SYN-044: `constraint(self, c: Clock)` needs no `subject` line.

    Example: `return c.limit > 0.0` gives `subject c : Clock;`.
    """
    # Given a requirement class with a constraint method and no subject
    body = (
        '@requirement(id="R1")\nclass Positive:\n'
        "    def constraint(self, c: Clock) -> bool:\n        return c.limit > 0.0\n"
    )

    # When it is translated
    result = translate(tmp_path, body)

    # Then the subject comes from the parameter
    assert result.code == 0
    assert result.definition("R1") == definition(
        "<'R1'> Positive", SUBJECT, block("c.limit > 0.0")
    )


@pytest.mark.req("REQ-RQR-038")
@pytest.mark.req("REQ-RQW-020")
@pytest.mark.req("REQ-RQW-023")
@pytest.mark.req("REQ-SYN-045")
@pytest.mark.req("REQ-RQR-044")
def test_tc_syn_045_a_value_of_a_requirement(tmp_path: Path) -> None:
    """TC-SYN-045: a value becomes an attribute that the constraint reaches by name.

    Example: `longest = 60.0` and `c.elapsed <= self.longest`.
    """
    # Given a requirement class with a value
    # When it is translated
    result = translate(tmp_path, LONG)

    # Then the attribute stands before the block, which uses its name
    assert result.code == 0
    assert result.definition("R1") == definition(
        "<'R1'> Long",
        SUBJECT,
        "attribute longest : Real default = 60.0;",
        block("c.elapsed <= longest"),
    )


@pytest.mark.req("REQ-RQR-039")
@pytest.mark.req("REQ-RQW-021")
@pytest.mark.req("REQ-SYN-046")
def test_tc_syn_046_a_version_of_a_requirement(tmp_path: Path) -> None:
    """TC-SYN-046: a derived requirement class is a specialization with its new values.

    Example: `class Short(Long)` with `longest = 5.0`.
    """
    # Given a requirement and a stricter version of it
    body = LONG + '@requirement(id="R2")\nclass Short(Long):\n    longest = 5.0\n'

    # When they are translated
    result = translate(tmp_path, body)

    # Then the version has no subject and no block of its own
    assert result.code == 0
    assert result.definition("R2") == definition(
        "<'R2'> Short :> Long", "attribute :>> longest default = 5.0;"
    )


@pytest.mark.req("REQ-SYN-047")
@pytest.mark.req("REQ-RQR-040")
def test_tc_syn_047_an_assert_is_a_demand(tmp_path: Path) -> None:
    """TC-SYN-047: an assert followed by `return True` is one condition.

    Example: `assert c.limit > 0.0`.
    """
    # Given a constraint with one assert
    body = function("positive", "assert c.limit > 0.0", "return True")

    # When it is translated
    result = translate(tmp_path, body)

    # Then there is one block with the condition
    assert result.code == 0
    assert result.definition("R1") == definition(
        "<'R1'> positive", SUBJECT, block("c.limit > 0.0")
    )


@pytest.mark.req("REQ-SYN-047")
@pytest.mark.req("REQ-RQR-041")
def test_tc_syn_047_an_assert_under_if_holds_with_its_case(tmp_path: Path) -> None:
    """TC-SYN-047: the condition holds whenever the conditions of the if statements hold.

    Example: `if c.ringing: assert c.limit > 0.0` gives `c.ringing implies c.limit > 0.0`,
    and the condition under `else` holds where `not c.ringing`.
    """
    # Given an assert inside an if
    body = function(
        "ringing",
        "if c.ringing:",
        "    assert c.limit > 0.0",
        "else:",
        "    assert c.elapsed >= 0.0",
        "return True",
    )

    # When it is translated
    result = translate(tmp_path, body)

    # Then the case stands with the condition
    assert result.code == 0
    assert result.definition("R1") == definition(
        "<'R1'> ringing",
        SUBJECT,
        block("c.ringing implies c.limit > 0.0"),
        block("not c.ringing implies c.elapsed >= 0.0"),
    )


@pytest.mark.req("REQ-SYN-048")
@pytest.mark.req("REQ-RQR-042")
def test_tc_syn_048_a_conditional_expression(tmp_path: Path) -> None:
    """TC-SYN-048: `b if a else c` demands b where a holds and c otherwise.

    Example: `c.elapsed < c.limit if c.ringing else c.elapsed >= 0.0`.
    """
    # Given a conditional result
    body = function(
        "either", "return c.elapsed < c.limit if c.ringing else c.elapsed >= 0.0"
    )

    # When it is translated
    result = translate(tmp_path, body)

    # Then the block holds the SysML conditional
    assert result.code == 0
    assert result.definition("R1") == definition(
        "<'R1'> either",
        SUBJECT,
        block("if c.ringing ? c.elapsed < c.limit else c.elapsed >= 0.0"),
    )


@pytest.mark.req("REQ-SYN-049")
@pytest.mark.req("REQ-RQR-043")
def test_tc_syn_049_a_named_value_stands_for_its_expression(tmp_path: Path) -> None:
    """TC-SYN-049: a local name is replaced by the assigned expression.

    Example: `late: bool = c.elapsed > c.limit`, `assert not late`.
    """
    # Given a constraint with a local name
    body = function(
        "in_time",
        "late: bool = c.elapsed > c.limit",
        "assert not late",
        "return True",
    )

    # When it is translated
    result = translate(tmp_path, body)

    # Then the expression stands there and the name is nowhere
    assert result.code == 0
    assert result.definition("R1") == definition(
        "<'R1'> in_time", SUBJECT, block("not (c.elapsed > c.limit)")
    )
    assert "late" not in (result.written or "")


@pytest.mark.req("REQ-SYN-050")
def test_tc_syn_050_always_is_understood(tmp_path: Path) -> None:
    """TC-SYN-050: `p` and `always(p)` give the same block; only the second is marked.

    Example: `// always` above the second block only.
    """
    # Given the same condition without and with always
    body = function("plain", "return c.limit > 0.0") + function(
        "marked", "return always(c.limit > 0.0)", short="R2"
    )

    # When both are translated
    result = translate(tmp_path, body)

    # Then the blocks are equal and the mark stands above the second only
    assert result.code == 0
    assert result.definition("R1") == definition(
        "<'R1'> plain", SUBJECT, block("c.limit > 0.0")
    )
    assert result.definition("R2") == definition(
        "<'R2'> marked", SUBJECT, block("c.limit > 0.0", always=True)
    )


@pytest.mark.req("REQ-RQR-036")
@pytest.mark.req("REQ-SYN-061")
def test_tc_syn_061_name_and_prose_of_a_function(tmp_path: Path) -> None:
    """TC-SYN-061: the function name is the name and the docstring is the prose.

    Example: `limit_is_positive` with `The limit is above zero.`.
    """
    # Given a requirement function with a docstring
    body = function(
        "limit_is_positive",
        '"""The limit is above zero."""',
        "return c.limit > 0.0",
    )

    # When it is translated
    result = translate(tmp_path, body)

    # Then name and prose are written and the prose is said not to be verified
    assert result.code == 0
    assert result.definition("R1") == definition(
        "<'R1'> limit_is_positive",
        "doc /* The limit is above zero. */",
        SUBJECT,
        block("c.limit > 0.0"),
    )
    (warning,) = result.problems
    assert (warning.kind, warning.line, warning.name) == (
        "warning",
        line_of(result.source, "def limit_is_positive"),
        "R1",
    )
    assert "not verified" in warning.message


@pytest.mark.req("REQ-SRD-128")
@pytest.mark.req("REQ-SYN-062")
def test_tc_syn_062_an_unsafe_function_is_left_out_with_a_warning(
    tmp_path: Path,
) -> None:
    """TC-SYN-062: `@unsafe` keeps the function working in Python and out of the result.

    Example: `third(3.0)` returns 1.0; one warning at its line.
    """
    # Given a marked helper next to a part and a requirement
    helper = "@unsafe\ndef third(x: float) -> float:\n    return x / 3.0\n\n\n"
    body = helper + function("positive", "return c.limit > 0.0")

    # When it is translated, and the file is run as Python
    result = translate(tmp_path, body)
    names: dict[str, object] = {"__name__": "m"}
    exec(compile(result.source, "m.pyoil", "exec"), names)

    # Then one warning says that unsafe code remains
    assert result.code == 0
    (warning,) = result.problems
    assert (warning.kind, warning.name) == ("warning", "third")
    assert warning.line == line_of(result.source, "def third")
    assert "unsafe code remains" in warning.message
    # And the function is not in the result but still works (3.0 / 3.0)
    assert result.written is not None
    assert "third" not in result.written
    third = names["third"]
    assert callable(third) and third(3.0) == 1.0


@pytest.mark.req("REQ-SYN-062")
def test_tc_syn_062_without_a_helper_there_is_no_warning(tmp_path: Path) -> None:
    """TC-SYN-062: counter case.

    Example: the requirement alone gives no problem.
    """
    # Given the same model without the helper / When it is translated
    result = translate(tmp_path, function("positive", "return c.limit > 0.0"))

    # Then nothing is reported
    assert (result.code, result.problems) == (0, [])


@pytest.mark.req("REQ-RQR-038")
@pytest.mark.req("REQ-SYN-063")
def test_tc_syn_063_a_constant_expression_is_its_result(tmp_path: Path) -> None:
    """TC-SYN-063: a value written as a constant expression is its result.

    Example: `24 * 60 * 60` is 86400 (a Real by its annotation);
    `1 < 2 and not False` is true.
    """
    # Given two constant expressions
    body = (
        '@requirement(id="R1")\nclass Day:\n'
        "    one_day: float = 24 * 60 * 60\n"
        "    strict = 1 < 2 and not False\n\n"
        "    def constraint(self, c: Clock) -> bool:\n"
        "        return c.elapsed <= self.one_day\n"
    )

    # When they are translated
    result = translate(tmp_path, body)

    # Then the results are the defaults
    assert result.code == 0
    assert result.definition("R1") == definition(
        "<'R1'> Day",
        SUBJECT,
        "attribute one_day : Real default = 86400.0;",
        "attribute strict : Boolean default = true;",
        block("c.elapsed <= one_day"),
    )


@pytest.mark.req("REQ-RQW-016")
@pytest.mark.req("REQ-RQT-006")
def test_tc_rqt_006_one_block_for_each_assert(tmp_path: Path) -> None:
    """TC-RQT-006: two asserts give two blocks in source order.

    Example: `c.limit > 0.0` before `c.elapsed >= 0.0`.
    """
    # Given a constraint with two asserts
    body = function(
        "both", "assert c.limit > 0.0", "assert c.elapsed >= 0.0", "return True"
    )

    # When it is translated
    result = translate(tmp_path, body)

    # Then each has its own block
    assert result.code == 0
    assert result.definition("R1") == definition(
        "<'R1'> both", SUBJECT, block("c.limit > 0.0"), block("c.elapsed >= 0.0")
    )


@pytest.mark.req("REQ-RQW-018")
@pytest.mark.req("REQ-RQT-007")
def test_tc_rqt_007_a_conditional_in_sysml(tmp_path: Path) -> None:
    """TC-RQT-007: `b if a else c` is written `if a ? b else c`.

    Example: `assert c.elapsed >= 0.0 if c.limit > 0.0 else c.ringing`.
    """
    # Given a conditional inside an assert
    body = function(
        "either",
        "assert c.elapsed >= 0.0 if c.limit > 0.0 else c.ringing",
        "return True",
    )

    # When it is translated
    result = translate(tmp_path, body)

    # Then the SysML conditional is written
    assert result.code == 0
    assert result.definition("R1") == definition(
        "<'R1'> either",
        SUBJECT,
        block("if c.limit > 0.0 ? c.elapsed >= 0.0 else c.ringing"),
    )
