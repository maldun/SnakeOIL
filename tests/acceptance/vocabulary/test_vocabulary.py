"""Checks of the language library (N-1, stage 1). The marker the reader looks for
on a signature port is the attribute `__snakeoil_port__` (IF-001)."""

import ast
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
VOCABULARY = ROOT / "src" / "snakeoil" / "vocabulary.py"
EXAMPLE = ROOT / "examples" / "thermostat_structure.pyoil"


@pytest.mark.req("REQ-LIB-001")
def test_tc_lib_001_part_is_a_base_class() -> None:
    """TC-LIB-001: a model class can derive from Part.

    Example: `class Heater(Part)`.
    """
    # Given the library
    from snakeoil import Part

    # When a class derives from Part
    class Heater(Part):
        pass

    # Then it is a subclass of Part
    assert issubclass(Heater, Part)


@pytest.mark.req("REQ-LIB-002")
def test_tc_lib_002_attribute_annotations_evaluate() -> None:
    """TC-LIB-002: attribute[T] works as an annotation for several types.

    Example: `attribute[int]`.
    """
    # Given the library
    from snakeoil import attribute

    # When the annotations are evaluated
    # Then none of them raises
    assert attribute[int] is not None
    assert attribute[float] is not None
    assert attribute[str] is not None


@pytest.mark.req("REQ-LIB-003")
def test_tc_lib_003_port_annotations_evaluate() -> None:
    """TC-LIB-003: Port[direction, T] works as an annotation.

    Example: `Port[In, bool]`.
    """
    # Given the library
    from snakeoil import In, Out, Port

    # When the annotations are evaluated
    # Then neither raises
    assert Port[In, bool] is not None
    assert Port[Out, float] is not None


@pytest.mark.req("REQ-LIB-004")
def test_tc_lib_004_directions_are_two_markers() -> None:
    """TC-LIB-004: In and Out exist and differ.

    Example: In is not Out.
    """
    # Given the library
    from snakeoil import In, Out

    # When they are compared
    # Then they are different
    assert In is not Out


@pytest.mark.req("REQ-LIB-005")
def test_tc_lib_005_port_decorator_marks_and_keeps_the_function() -> None:
    """TC-LIB-005: `port` returns a callable function that carries the marker.

    Example: the decorated function still returns its value.
    """
    # Given a function decorated with port
    from snakeoil import port

    @port
    def status(self: object, x: float) -> float:
        return x * 2

    # When it is called and inspected
    result = status(None, 2.0)

    # Then it returns what the function returns and carries the marker
    assert result == 4.0
    assert getattr(status, "__snakeoil_port__", False) is True


@pytest.mark.req("REQ-LIB-006")
def test_tc_lib_006_library_uses_only_the_standard_library() -> None:
    """TC-LIB-006: every import of the vocabulary module is standard library.

    Example: `from typing import Generic`.
    """
    # Given the source of the vocabulary module
    assert VOCABULARY.exists(), "src/snakeoil/vocabulary.py is missing"
    tree = ast.parse(VOCABULARY.read_text())

    # When its imports are read from the syntax tree
    modules = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            modules |= {alias.name.split(".")[0] for alias in node.names}
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            modules.add(node.module.split(".")[0])

    # Then each one is part of the standard library or of snakeoil
    allowed = set(sys.stdlib_module_names) | {"snakeoil"}
    assert modules <= allowed, modules - allowed


def mypy(target: Path) -> subprocess.CompletedProcess[str]:
    """Run the strict type checker of the locked version on one file."""
    return subprocess.run(
        [sys.executable, "-m", "mypy", "--strict", str(target)],
        cwd=ROOT,
        env={**os.environ},
        check=False,
        capture_output=True,
        text=True,
    )


@pytest.mark.req("REQ-LIB-007")
def test_tc_lib_007_vocabulary_passes_the_strict_type_check() -> None:
    """TC-LIB-007: the vocabulary module has no strict type findings.

    Example: `mypy --strict src/snakeoil/vocabulary.py` reports success.
    """
    # Given the vocabulary module
    assert VOCABULARY.exists(), "src/snakeoil/vocabulary.py is missing"

    # When the strict type checker runs on it
    done = mypy(VOCABULARY)

    # Then it reports no findings
    assert done.returncode == 0, done.stdout


@pytest.mark.req("REQ-LIB-008")
def test_tc_lib_008_example_model_passes_the_strict_type_check(tmp_path: Path) -> None:
    """TC-LIB-008: the example model, copied to a .py file, passes strict mypy.

    Example: a model that only uses names of the library is checkable (FR-1).
    """
    # Given the example model copied to a .py file
    copy = tmp_path / "thermostat_structure.py"
    shutil.copy(EXAMPLE, copy)

    # When the strict type checker runs on the copy
    done = mypy(copy)

    # Then it reports no findings
    assert done.returncode == 0, done.stdout
