"""Checks of the diagnostics (N-4, stage 1)."""

import pytest

from snakeoil.diagnostics import RESERVED_NAMES, Diagnostics, Problem

PROBLEM = Problem("m.pyoil", 4, 5, "Foo", "error", "undefined type")


@pytest.mark.req("REQ-DIA-001")
def test_tc_dia_001_record_keeps_all_six_fields() -> None:
    """TC-DIA-001: a reported problem is read back with all six fields.

    Example: file m.pyoil, line 4, column 5, name Foo.
    """
    # Given a problem with six values
    diagnostics = Diagnostics()

    # When it is reported and read back
    diagnostics.report(PROBLEM)
    (problem,) = diagnostics.problems

    # Then every field is the given value
    assert (problem.file, problem.line, problem.column) == ("m.pyoil", 4, 5)
    assert (problem.name, problem.kind, problem.message) == (
        "Foo",
        "error",
        "undefined type",
    )


@pytest.mark.req("REQ-DIA-002")
def test_tc_dia_002_only_error_and_warning_are_kinds() -> None:
    """TC-DIA-002: error and warning are accepted, info is refused.

    Example: kind "info" raises ValueError.
    """
    # Given a Diagnostics
    diagnostics = Diagnostics()

    # When the three kinds are reported
    diagnostics.report(Problem("f", 1, 1, "a", "error", "m"))
    diagnostics.report(Problem("f", 1, 1, "b", "warning", "m"))

    # Then error and warning are accepted and info raises ValueError
    assert len(diagnostics.problems) == 2
    with pytest.raises(ValueError):
        diagnostics.report(Problem("f", 1, 1, "c", "info", "m"))


@pytest.mark.req("REQ-DIA-003")
def test_tc_dia_003_format_is_file_line_column_kind_message_name() -> None:
    """TC-DIA-003: the problem line has the shape editors can jump from.

    Example: `m.pyoil:4:5: error: undefined type [Foo]`.
    """
    # Given the problem of TC-DIA-001
    # When it is formatted
    text = Diagnostics().format(PROBLEM)

    # Then the line is exactly the expected one
    assert text == "m.pyoil:4:5: error: undefined type [Foo]"


@pytest.mark.req("REQ-DIA-004")
def test_tc_dia_004_problems_keep_reporting_order() -> None:
    """TC-DIA-004: the list follows the order of reporting, not of the lines.

    Example: reported A (line 9), B (line 2), C (line 5): listed A, B, C.
    """
    # Given three problems with lines 9, 2 and 5
    diagnostics = Diagnostics()

    # When they are reported in this order
    for name, line in (("A", 9), ("B", 2), ("C", 5)):
        diagnostics.report(Problem("f", line, 1, name, "error", "m"))

    # Then they are listed in the same order
    assert [p.name for p in diagnostics.problems] == ["A", "B", "C"]


@pytest.mark.req("REQ-DIA-005")
def test_tc_dia_005_error_flag_follows_errors_only() -> None:
    """TC-DIA-005: warnings do not set the error flag, an error does.

    Example: one warning gives False, then an error gives True.
    """
    # Given a Diagnostics with one warning
    diagnostics = Diagnostics()
    diagnostics.report(Problem("f", 1, 1, "w", "warning", "m"))

    # When the flag is read, an error is reported and it is read again
    before = diagnostics.has_errors
    diagnostics.report(Problem("f", 2, 1, "e", "error", "m"))

    # Then it was False for the warning and is True after the error
    assert before is False
    assert diagnostics.has_errors is True


@pytest.mark.req("REQ-DIA-006")
def test_tc_dia_006_reserved_name_gives_one_warning() -> None:
    """TC-DIA-006: `start` is warned about at its place, `speed` is not.

    Example: warning at line 7 column 9 naming start.
    """
    # Given a Diagnostics
    diagnostics = Diagnostics()

    # When the names start and speed are checked at line 7 column 9
    diagnostics.check_name("start", "m.pyoil", 7, 9)
    diagnostics.check_name("speed", "m.pyoil", 7, 9)

    # Then one warning names start at 7:9 and none names speed
    (problem,) = diagnostics.problems
    assert (problem.kind, problem.name) == ("warning", "start")
    assert (problem.line, problem.column) == (7, 9)


@pytest.mark.req("REQ-DIA-007")
def test_tc_dia_007_reserved_list_has_start_and_self() -> None:
    """TC-DIA-007: the reserved-name list holds start and self.

    Example: both names seen as inherited names in round 03.
    """
    # Given the reserved-name list
    # When it is read
    # Then it contains start and self
    assert {"start", "self"} <= set(RESERVED_NAMES)
