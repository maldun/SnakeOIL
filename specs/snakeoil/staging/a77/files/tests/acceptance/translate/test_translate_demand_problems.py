# SPDX-License-Identifier: MPL-2.0
"""Problems of the demand forms through the translate command (stage 1).

Each check asserts kind, line, name and effect, that nothing is written after an error,
and has a counter-case without a problem (TR-DEM-002). Lines are those of the model
text, found with `line_of`.
"""

from pathlib import Path

import pytest

from .test_translate_demand import LONG, Found, Result, function, line_of, translate

LAMP = "class Lamp(Part):\n    level: attribute[int]\n\n\n"


def one_error(result: Result, snippet: str, *words: str) -> Found:
    """The one error at the line of the snippet; nothing was written."""
    assert [p.kind for p in result.problems] == ["error"], result.problems
    (error,) = result.problems
    assert error.line == line_of(result.source, snippet), error
    assert all(word in error.text for word in words), error.text
    assert (result.code, result.written, result.stdout) == (1, None, "")
    return error


def accepted(result: Result) -> None:
    """A counter-case: no problem and a result."""
    assert (result.code, result.problems) == (0, [])
    assert result.written is not None


def valued(*values: str, short: str = "R1") -> str:
    """A requirement class with the given value lines before its constraint."""
    lines = "".join(f"    {v}\n" for v in values)
    return (
        f'@requirement(id="{short}")\nclass Valued:\n{lines}\n'
        "    def constraint(self, c: Clock) -> bool:\n"
        "        return c.limit > 0.0\n\n\n"
    )


def version(*lines: str) -> str:
    """A version of `Valued` with its id and the given lines."""
    body = "".join(f"    {line}\n" for line in lines)
    return f'@requirement(id="R2")\nclass Stricter(Valued):\n{body}'


@pytest.mark.req("REQ-DGN-008")
@pytest.mark.req("REQ-RQR-045")
@pytest.mark.parametrize(
    "statements",
    [
        ["assert c.limit > 0.0"],
        ["if c.ringing:", "    assert c.limit > 0.0", "    return True"],
    ],
    ids=["ends with assert", "return inside if"],
)
def test_tc_dgn_008_a_missing_return_true_is_an_error(
    tmp_path: Path, statements: list[str]
) -> None:
    """TC-DGN-008: the error names the requirement and the line of the function.

    Example: class `NoEnding` whose constraint ends with an assert.
    """
    # Given a constraint without a final `return True`
    lines = "".join(f"        {s}\n" for s in statements)
    body = (
        '@requirement(id="R1")\nclass NoEnding:\n'
        f"    def constraint(self, c: Clock) -> bool:\n{lines}"
    )

    # When it is translated
    result = translate(tmp_path, body)

    # Then one error names NoEnding at the function line
    one_error(result, "def constraint", "NoEnding", "return True")


@pytest.mark.req("REQ-DGN-008")
def test_tc_dgn_008_with_return_true_there_is_no_error(tmp_path: Path) -> None:
    """TC-DGN-008: counter case.

    Example: the assert is followed by `return True`.
    """
    # Given / When / Then
    body = function("ending", "assert c.limit > 0.0", "return True")
    accepted(translate(tmp_path, body))


@pytest.mark.req("REQ-DGN-009")
@pytest.mark.req("REQ-RQR-046")
def test_tc_dgn_009_a_loop_is_an_error(tmp_path: Path) -> None:
    """TC-DGN-009: the error names the statement and its line.

    Example: `for _ in range(3):`.
    """
    # Given a constraint with a for loop
    body = function(
        "looped", "for _ in range(3):", "    assert c.limit > 0.0", "return True"
    )

    # When it is translated
    result = translate(tmp_path, body)

    # Then one error names the loop
    error = one_error(result, "for _ in range(3):")
    assert error.name.startswith("for _ in range(3)")


@pytest.mark.req("REQ-DGN-009")
@pytest.mark.req("REQ-RQR-046")
def test_tc_dgn_009_a_name_assigned_twice_is_an_error(tmp_path: Path) -> None:
    """TC-DGN-009: a local name is assigned once.

    Example: `late` assigned twice; the error is at the second assignment.
    """
    # Given two assignments of one name
    body = function(
        "twice",
        "late = c.elapsed > c.limit",
        "late = c.ringing",
        "assert late",
        "return True",
    )

    # When it is translated
    result = translate(tmp_path, body)

    # Then one error names late at the second one
    one_error(result, "late = c.ringing", "late")


@pytest.mark.req("REQ-DGN-009")
def test_tc_dgn_009_one_assignment_is_no_error(tmp_path: Path) -> None:
    """TC-DGN-009: counter case.

    Example: `late` assigned once.
    """
    # Given / When / Then
    body = function("once", "late = c.ringing", "assert late", "return True")
    accepted(translate(tmp_path, body))


@pytest.mark.req("REQ-DGN-010")
@pytest.mark.req("REQ-RQR-047")
def test_tc_dgn_010_only_return_true_demands_nothing(tmp_path: Path) -> None:
    """TC-DGN-010: a constraint without a demand is an error naming the line.

    Example: `def empty(c: Clock) -> bool: return True`, written on one line so that
    the line of the function and of the return are the same.
    """
    # Given a constraint that is only `return True`
    body = '@requirement(id="R1")\ndef empty(c: Clock) -> bool: return True\n'

    # When it is translated
    result = translate(tmp_path, body)

    # Then one error at that line
    one_error(result, "def empty", "nothing")


@pytest.mark.req("REQ-DGN-010")
@pytest.mark.req("REQ-RQR-047")
def test_tc_dgn_010_an_assert_of_a_tuple_is_an_error(tmp_path: Path) -> None:
    """TC-DGN-010: an assert of a tuple is always true and is an error.

    Example: `assert (c.ringing, c.ringing)`.
    """
    # Given an assert of a tuple
    body = function("pair", "assert (c.ringing, c.ringing)", "return True")

    # When it is translated
    result = translate(tmp_path, body)

    # Then one error at the assert
    one_error(result, "assert (c.ringing", "tuple")


@pytest.mark.req("REQ-DGN-010")
def test_tc_dgn_010_an_assert_in_parentheses_is_no_error(tmp_path: Path) -> None:
    """TC-DGN-010: counter case.

    Example: `assert (c.ringing)` is no tuple.
    """
    # Given / When / Then
    body = function("single", "assert (c.ringing)", "return True")
    accepted(translate(tmp_path, body))


@pytest.mark.req("REQ-DGN-011")
@pytest.mark.req("REQ-RQR-048")
def test_tc_dgn_011_two_different_subjects(tmp_path: Path) -> None:
    """TC-DGN-011: `subject` and the parameter must name the same part.

    Example: `subject = Clock` with a parameter annotated `Lamp`.
    """
    # Given a requirement naming Clock and Lamp
    body = LAMP + (
        '@requirement(id="R1")\nclass Mixed:\n    subject = Clock\n\n'
        "    def constraint(self, c: Lamp) -> bool:\n        return c.level > 0\n"
    )

    # When it is translated
    result = translate(tmp_path, body)

    # Then one error at the parameter line names both
    one_error(result, "def constraint", "Clock", "Lamp")


@pytest.mark.req("REQ-DGN-011")
def test_tc_dgn_011_the_same_subject_twice_is_no_error(tmp_path: Path) -> None:
    """TC-DGN-011: counter case.

    Example: `subject = Clock` with a parameter annotated `Clock`.
    """
    # Given / When / Then
    body = (
        '@requirement(id="R1")\nclass Same:\n    subject = Clock\n\n'
        "    def constraint(self, c: Clock) -> bool:\n        return c.limit > 0.0\n"
    )
    accepted(translate(tmp_path, body))


@pytest.mark.req("REQ-DGN-011")
@pytest.mark.req("REQ-RQR-048")
def test_tc_dgn_011_a_version_with_another_subject(tmp_path: Path) -> None:
    """TC-DGN-011: a version keeps the subject of its base.

    Example: `subject = Lamp` in a version of a requirement on `Clock`.
    """
    # Given a version that names Lamp over a base on Clock
    body = LAMP + valued("longest = 60.0") + version("subject = Lamp")

    # When it is translated
    result = translate(tmp_path, body)

    # Then one error at the subject line names both
    one_error(result, "subject = Lamp", "Lamp", "Clock")


@pytest.mark.req("REQ-DGN-011")
def test_tc_dgn_011_a_version_with_the_same_subject_is_no_error(tmp_path: Path) -> None:
    """TC-DGN-011: counter case.

    Example: `subject = Clock` in a version of a requirement on `Clock`.
    """
    # Given / When / Then
    body = valued("longest = 60.0") + version("subject = Clock", "longest = 5.0")
    accepted(translate(tmp_path, body))


@pytest.mark.req("REQ-DGN-012")
@pytest.mark.req("REQ-RQR-049")
def test_tc_dgn_012_an_unknown_value(tmp_path: Path) -> None:
    """TC-DGN-012: a misspelt value name is an error at its line.

    Example: `self.longets` for `longest`.
    """
    # Given a constraint with a misspelt value
    body = LONG.replace("self.longest", "self.longets")

    # When it is translated
    result = translate(tmp_path, body)

    # Then one error names longets
    one_error(result, "self.longets", "longets")


@pytest.mark.req("REQ-DGN-012")
def test_tc_dgn_012_a_known_value_is_no_error(tmp_path: Path) -> None:
    """TC-DGN-012: counter case.

    Example: `self.longest`.
    """
    # Given / When / Then
    accepted(translate(tmp_path, LONG))


@pytest.mark.req("REQ-DGN-017")
@pytest.mark.req("REQ-RQR-050")
def test_tc_dgn_017_a_written_false_is_a_warning(tmp_path: Path) -> None:
    """TC-DGN-017: a result that is the constant False gives a warning, not an error.

    Example: `... if c.ringing else False` warns; `c.limit > 0.0` does not.
    """
    # Given two requirements written on one line each, the first with a False result
    body = (
        '@requirement(id="R1")\n'
        "def falls(c: Clock) -> bool: return c.limit > 0.0 if c.ringing else False\n\n\n"
        '@requirement(id="R2")\n'
        "def holds(c: Clock) -> bool: return c.limit > 0.0\n"
    )

    # When they are translated
    result = translate(tmp_path, body)

    # Then one warning names the first at its line and both are written
    assert result.code == 0
    (warning,) = result.problems
    assert (warning.kind, warning.line) == (
        "warning",
        line_of(result.source, "def falls"),
    )
    assert "falls" in warning.text
    assert "False" in warning.message
    assert result.definition("R1") and result.definition("R2")


@pytest.mark.req("REQ-DGN-018")
@pytest.mark.req("REQ-RQR-051")
def test_tc_dgn_018_a_version_without_an_id(tmp_path: Path) -> None:
    """TC-DGN-018: a derived class needs its own `requirement` decorator.

    Example: `class Short(Long)` without it.
    """
    # Given a version without the decorator
    body = LONG + "class Short(Long):\n    longest = 5.0\n"

    # When it is translated
    result = translate(tmp_path, body)

    # Then one error names Short
    one_error(result, "class Short", "Short")


@pytest.mark.req("REQ-SRD-130")
@pytest.mark.req("REQ-DGN-018")
def test_tc_dgn_018_a_version_with_an_id_is_no_error(tmp_path: Path) -> None:
    """TC-DGN-018: counter case.

    Example: `@requirement(id="R2")` above `class Short(Long)`.
    """
    # Given / When / Then
    body = LONG + '@requirement(id="R2")\nclass Short(Long):\n    longest = 5.0\n'
    accepted(translate(tmp_path, body))


@pytest.mark.req("REQ-DGN-019")
@pytest.mark.req("REQ-RQR-052")
def test_tc_dgn_019_a_version_with_a_constraint(tmp_path: Path) -> None:
    """TC-DGN-019: a version keeps the constraint of its base.

    Example: `Stricter` defines `constraint` again.
    """
    # Given a version with a constraint of its own
    body = valued("longest = 60.0") + version(
        "longest = 5.0",
        "",
        "def constraint(self, k: Clock) -> bool:",
        "    return True",
    )

    # When it is translated
    result = translate(tmp_path, body)

    # Then one error at that line names the class
    one_error(result, "def constraint(self, k", "Stricter")


@pytest.mark.req("REQ-DGN-019")
def test_tc_dgn_019_a_version_without_a_constraint_is_no_error(tmp_path: Path) -> None:
    """TC-DGN-019: counter case.

    Example: `Stricter` gives only `longest`.
    """
    # Given / When / Then
    body = valued("longest = 60.0") + version("longest = 5.0")
    accepted(translate(tmp_path, body))


@pytest.mark.req("REQ-RDR-018")
@pytest.mark.req("REQ-DGN-020")
@pytest.mark.req("REQ-SRD-129")
def test_tc_dgn_020_a_function_without_a_mark(tmp_path: Path) -> None:
    """TC-DGN-020: an unmarked function is left out and the user is told.

    Example: `half`; exit code 0.
    """
    # Given an unmarked helper
    helper = "def half(x: float) -> float:\n    return x / 2.0\n\n\n"
    body = helper + function("positive", "return c.limit > 0.0")

    # When it is translated
    result = translate(tmp_path, body)

    # Then one warning names it, says it is left out, and it is not in the result
    assert result.code == 0
    (warning,) = result.problems
    assert (warning.kind, warning.name) == ("warning", "half")
    assert warning.line == line_of(result.source, "def half")
    assert "left out" in warning.message
    assert result.written is not None
    assert "half" not in result.written


@pytest.mark.req("REQ-DGN-020")
def test_tc_dgn_020_a_requirement_function_is_not_warned(tmp_path: Path) -> None:
    """TC-DGN-020: counter case.

    Example: the requirement function alone.
    """
    # Given / When / Then
    body = function("positive", "return c.limit > 0.0")
    accepted(translate(tmp_path, body))


@pytest.mark.req("REQ-DGN-021")
@pytest.mark.req("REQ-RQR-053")
def test_tc_dgn_021_an_assert_with_a_message(tmp_path: Path) -> None:
    """TC-DGN-021: an assert message is not read, so it is an error.

    Example: `assert c.limit > 0.0, "limit"`.
    """
    # Given an assert with a message
    body = function("told", 'assert c.limit > 0.0, "limit"', "return True")

    # When it is translated
    result = translate(tmp_path, body)

    # Then one error at that line
    one_error(result, '"limit"', "message")


@pytest.mark.req("REQ-DGN-021")
def test_tc_dgn_021_an_assert_without_a_message_is_no_error(tmp_path: Path) -> None:
    """TC-DGN-021: counter case.

    Example: `assert c.limit > 0.0`.
    """
    # Given / When / Then
    body = function("told", "assert c.limit > 0.0", "return True")
    accepted(translate(tmp_path, body))


@pytest.mark.req("REQ-DGN-022")
@pytest.mark.req("REQ-RQR-056")
@pytest.mark.parametrize(
    "written",
    ["base * 2", "math.sqrt(2.0)", "2 ** 10", "1 / 0", "-True", "1 or 2", "not 5"],
)
def test_tc_dgn_022_a_value_that_is_not_constant(tmp_path: Path, written: str) -> None:
    """TC-DGN-022: a value without a constant result is an error naming it.

    Example: `longest = 1 / 0`.
    """
    # Given a value that has no constant result
    body = valued(f"longest = {written}")

    # When it is translated
    result = translate(tmp_path, body)

    # Then one error names the value at its line
    one_error(result, "longest =", "longest")


@pytest.mark.req("REQ-DGN-022")
def test_tc_dgn_022_a_constant_value_is_no_error(tmp_path: Path) -> None:
    """TC-DGN-022: counter case.

    Example: `longest = -(2 * 5)`.
    """
    # Given / When / Then
    accepted(translate(tmp_path, valued("longest = -(2 * 5)")))


@pytest.mark.req("REQ-DGN-023")
@pytest.mark.req("REQ-RQR-058")
def test_tc_dgn_023_a_value_named_like_the_parameter(tmp_path: Path) -> None:
    """TC-DGN-023: a value may not be named like the parameter of its constraint.

    Example: `c = 3.0` with `constraint(self, c: Clock)`.
    """
    # Given a value named c
    body = valued("c = 3.0")

    # When it is translated
    result = translate(tmp_path, body)

    # Then one error names it at its line
    error = one_error(result, "c = 3.0")
    assert error.name == "c"


@pytest.mark.req("REQ-DGN-023")
@pytest.mark.req("REQ-RQR-058")
def test_tc_dgn_023_the_same_in_a_version(tmp_path: Path) -> None:
    """TC-DGN-023: the parameter of the base counts for a version too.

    Example: `c = 3.0` in a version of a requirement with `c: Clock`.
    """
    # Given a value named c in the version
    body = valued("longest = 60.0") + version("c = 3.0")

    # When it is translated
    result = translate(tmp_path, body)

    # Then one error names it at its line
    error = one_error(result, "c = 3.0")
    assert error.name == "c"


@pytest.mark.req("REQ-DGN-023")
def test_tc_dgn_023_another_name_is_no_error(tmp_path: Path) -> None:
    """TC-DGN-023: counter case.

    Example: `d = 3.0`, and `d = 4.0` in a version.
    """
    # Given / When / Then
    body = valued("d = 3.0") + version("d = 4.0")
    accepted(translate(tmp_path, body))


@pytest.mark.req("REQ-DGN-024")
@pytest.mark.req("REQ-RQR-059")
@pytest.mark.parametrize("given", ["count = 4.5", "count = True"])
def test_tc_dgn_024_another_type_in_a_version(tmp_path: Path, given: str) -> None:
    """TC-DGN-024: a version keeps the type of a value.

    Example: `count = 4.5` where the base has `count = 3`.
    """
    # Given a base with an integer and a float, and a version with another type
    body = valued("count = 3", "longest = 60.0") + version(given)

    # When it is translated
    result = translate(tmp_path, body)

    # Then one error names count at its line
    one_error(result, given, "count")


@pytest.mark.req("REQ-RQW-022")
@pytest.mark.req("REQ-DGN-024")
def test_tc_dgn_024_a_whole_number_for_a_float_is_accepted(tmp_path: Path) -> None:
    """TC-DGN-024: counter case.

    Example: `longest = 5` where the base has 60.0 is written 5.0.
    """
    # Given a base with a float and a version with a whole number
    body = valued("count = 3", "longest = 60.0") + version("longest = 5")

    # When it is translated
    result = translate(tmp_path, body)

    # Then there is no problem and the value is a float
    accepted(result)
    assert "        attribute :>> longest default = 5.0;" in result.definition("R2")


@pytest.mark.req("REQ-DGN-025")
@pytest.mark.req("REQ-RQR-060")
@pytest.mark.parametrize(
    "body",
    [
        valued("x = 1.0", "x = 2.0"),
        valued("x = 0.5") + version("x = 1.0", "x = 2.0"),
    ],
    ids=["requirement", "version"],
)
def test_tc_dgn_025_a_value_given_twice(tmp_path: Path, body: str) -> None:
    """TC-DGN-025: a class gives each value once.

    Example: `x = 1.0` and then `x = 2.0`; the error is at the second one.
    """
    # Given a class with the value x twice / When it is translated
    result = translate(tmp_path, body)

    # Then one error names x at the second one
    error = one_error(result, "x = 2.0")
    assert error.name == "x"


@pytest.mark.req("REQ-DGN-025")
def test_tc_dgn_025_once_in_the_base_and_once_in_the_version(tmp_path: Path) -> None:
    """TC-DGN-025: counter case.

    Example: `x = 1.0` in the base and `x = 2.0` in the version.
    """
    # Given / When / Then
    accepted(translate(tmp_path, valued("x = 1.0") + version("x = 2.0")))


@pytest.mark.req("REQ-DGN-026")
@pytest.mark.req("REQ-RQR-061")
def test_tc_dgn_026_a_new_value_in_a_version_is_a_warning(tmp_path: Path) -> None:
    """TC-DGN-026: no constraint uses a value that is new in a version.

    Example: `longets = 5.0` over `longest = 60.0`.
    """
    # Given a version with a misspelt value
    body = valued("longest = 60.0") + version("longets = 5.0")

    # When it is translated
    result = translate(tmp_path, body)

    # Then one warning names longets at its line, and the result is written
    (warning,) = result.problems
    assert (warning.kind, warning.name) == ("warning", "longets")
    assert warning.line == line_of(result.source, "longets = 5.0")
    assert result.code == 0
    assert result.definition("R2")[0] == (
        "    requirement def <'R2'> Stricter :> Valued {"
    )


@pytest.mark.req("REQ-DGN-026")
def test_tc_dgn_026_a_value_of_the_base_gives_no_warning(tmp_path: Path) -> None:
    """TC-DGN-026: counter case, also over two steps.

    Example: `longest = 5.0` in a version, and in a version of a version.
    """
    # Given / When / Then
    body = valued("longest = 60.0") + version("longest = 5.0")
    accepted(translate(tmp_path, body))
    body = valued("longest = 60.0") + version("pass")
    body += '\n\n@requirement(id="R3")\nclass Third(Stricter):\n    longest = 5.0\n'
    accepted(translate(tmp_path, body))


@pytest.mark.req("REQ-DGN-027")
@pytest.mark.req("REQ-RQR-062")
@pytest.mark.parametrize("further", ["Second", "Part", "Undefined"])
def test_tc_dgn_027_a_version_with_a_further_base(tmp_path: Path, further: str) -> None:
    """TC-DGN-027: a version has one base.

    Example: `class Short(Long, Second)`, with `Second` another requirement.
    """
    # Given a version of Long with a further base
    second = (
        '@requirement(id="R3")\nclass Second:\n'
        "    def constraint(self, c: Clock) -> bool:\n"
        "        return c.limit > 0.0\n\n\n"
    )
    short = f'@requirement(id="R2")\nclass Short(Long, {further}):\n    longest = 5.0\n'

    # When it is translated
    result = translate(tmp_path, LONG + second + short)

    # Then one error at the class line names Short and the further base
    one_error(result, "class Short", "Short", further)


@pytest.mark.req("REQ-DGN-027")
def test_tc_dgn_027_one_base_is_no_error(tmp_path: Path) -> None:
    """TC-DGN-027: counter case.

    Example: `class Short(Long)`.
    """
    # Given / When / Then
    short = '@requirement(id="R2")\nclass Short(Long):\n    longest = 5.0\n'
    accepted(translate(tmp_path, LONG + short))


def checked(*statements: str) -> str:
    """A requirement class whose constraint method has the given lines."""
    lines = "".join(f"        {s}\n" for s in statements)
    return (
        '@requirement(id="R1")\nclass Checked:\n'
        f"    def constraint(self, c: Clock) -> bool:\n{lines}"
    )


@pytest.mark.req("REQ-DGN-028")
@pytest.mark.req("REQ-RQR-063")
@pytest.mark.parametrize(
    "body",
    [
        checked("late = c.limit > 9.0", "assert c.ringing", "return True"),
        checked("late: bool = c.limit > 9.0", "return c.ringing"),
        function("checked", "late = c.limit > 9.0", "assert c.ringing", "return True"),
        checked(
            "bound = c.limit",
            "late = bound > 9.0",
            "assert c.ringing",
            "return True",
        ),
    ],
    ids=["method", "single return", "function", "read only by an unused name"],
)
def test_tc_dgn_028_a_local_name_that_nothing_reads(tmp_path: Path, body: str) -> None:
    """TC-DGN-028: an unused local name is often a forgotten assert.

    Example: `late = c.limit > 9.0` and then `assert c.ringing`.
    """
    # Given a constraint with the local name `late` that nothing reads
    # When it is translated
    result = translate(tmp_path, body)

    # Then one warning names `late` at its line, and the result is written
    (warning,) = result.problems
    assert (warning.kind, warning.name) == ("warning", "late")
    assert warning.line == line_of(result.source, "late")
    assert result.code == 0
    assert result.written is not None


@pytest.mark.req("REQ-DGN-028")
@pytest.mark.parametrize(
    "statements",
    [
        ["late = c.limit > 9.0", "assert late", "return True"],
        [
            "late = c.limit > 9.0",
            "if late:",
            "    assert c.ringing",
            "return True",
        ],
        ["bound = c.limit", "late = bound > 9.0", "assert late", "return True"],
        ["late = c.limit > 9.0", "return late"],
        ["late = c.limit > 9.0", "assert always(late)", "return True"],
    ],
    ids=["asserted", "condition of an if", "through another", "returned", "always"],
)
def test_tc_dgn_028_a_local_name_that_is_read(
    tmp_path: Path, statements: list[str]
) -> None:
    """TC-DGN-028: counter case.

    Example: `late = c.limit > 9.0` and then `assert late`.
    """
    # Given / When / Then
    accepted(translate(tmp_path, checked(*statements)))
