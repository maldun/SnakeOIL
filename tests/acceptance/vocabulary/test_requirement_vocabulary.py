"""Checks of the requirement names of the language library (N-1, stage 1)."""

import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]


@pytest.mark.req("REQ-LIB-009")
def test_tc_lib_009_requirement_decorator_keeps_the_class_and_marks_the_id() -> None:
    """TC-LIB-009: `requirement(id=...)` returns the class and carries the id.

    Example: the reader looks for `__snakeoil_requirement__`.
    """
    # Given a class decorated with requirement
    from snakeoil import requirement

    @requirement(id="REQ-X-1")
    class Positive:
        pass

    # When it is inspected
    # Then it is still a class and carries the id
    assert isinstance(Positive, type)
    assert getattr(Positive, "__snakeoil_requirement__", None) == "REQ-X-1"


@pytest.mark.req("REQ-LIB-010")
@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (True, True, True),
        (True, False, False),
        (False, True, True),
        (False, False, True),
    ],
)
def test_tc_lib_010_implies_is_false_only_for_true_then_false(
    a: bool, b: bool, expected: bool
) -> None:
    """TC-LIB-010: implies(a, b) follows the truth table of implication.

    Example: implies(True, False) is False.
    """
    # Given the function implies
    from snakeoil import implies

    # When it is called with the four combinations
    # Then it is false only for a true and b false
    assert implies(a, b) is expected


@pytest.mark.req("REQ-LIB-011")
@pytest.mark.parametrize("value", [True, False])
def test_tc_lib_011_always_returns_its_argument(value: bool) -> None:
    """TC-LIB-011: always(p) returns p.

    Example: always(False) is False.
    """
    # Given the function always
    from snakeoil import always

    # When it is called
    # Then it returns its argument
    assert always(value) is value


@pytest.mark.req("REQ-LIB-012")
def test_tc_lib_012_example_with_requirements_passes_the_strict_type_check(
    tmp_path: Path,
) -> None:
    """TC-LIB-012: the example with requirement classes passes strict mypy.

    Example: examples/thermostat.pyoil copied to a .py file.
    """
    # Given the example with requirement classes copied to a .py file
    copy = tmp_path / "thermostat.py"
    shutil.copy(ROOT / "examples" / "thermostat.pyoil", copy)

    # When the strict type checker runs on the copy
    done = subprocess.run(
        [sys.executable, "-m", "mypy", "--strict", str(copy)],
        cwd=ROOT,
        check=False,
        capture_output=True,
        text=True,
    )

    # Then it reports no findings
    assert done.returncode == 0, done.stdout
