"""Checks of the language library for slice 8 (N-1, stage 1): package forms."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
EXAMPLES = [
    ROOT / "examples" / f"corpus_{name}.pyoil"
    for name in ("packages", "comments", "documentation")
]


def run_tool(*argv: str) -> subprocess.CompletedProcess[str]:
    """Run a tool of the locked version from the repository root."""
    return subprocess.run(
        [sys.executable, "-m", *argv],
        cwd=ROOT,
        env={**os.environ},
        check=False,
        capture_output=True,
        text=True,
    )


def check_clean(target: Path) -> None:
    typed = run_tool("mypy", "--strict", str(target))
    styled = run_tool(
        "ruff", "check", "--config", str(ROOT / "pyproject.toml"), str(target)
    )
    assert typed.returncode == 0, typed.stdout
    assert styled.returncode == 0, styled.stdout


@pytest.mark.req("REQ-LIB-030")
def test_tc_lib_030_library_modules_hold_the_names_of_the_examples(
    tmp_path: Path,
) -> None:
    """TC-LIB-030: snakeoil.lib.isq and snakeoil.lib.scalar_values give typed library names.

    Example: `from snakeoil.lib.isq import TorqueValue` and `x: attribute[TorqueValue]`.
    """
    # Given the library modules
    from snakeoil import Attribute
    from snakeoil.lib import isq, scalar_values

    # When their names are read
    # Then TorqueValue is an attribute class and the scalar names exist
    assert issubclass(isq.TorqueValue, Attribute)
    assert {"Integer", "Real", "Boolean", "String"} <= set(dir(scalar_values))

    # And a file that uses them passes strict mypy
    target = tmp_path / "lib_names.py"
    target.write_text(
        "from snakeoil import Part, attribute\n"
        "from snakeoil.lib.isq import TorqueValue\n"
        "from snakeoil.lib.scalar_values import Integer\n\n\n"
        "class Axle(Part):\n"
        "    torque: attribute[TorqueValue]\n"
        "    count: attribute[Integer]\n"
    )
    typed = run_tool("mypy", "--strict", str(target))
    assert typed.returncode == 0, typed.stdout


@pytest.mark.req("REQ-LIB-031")
def test_tc_lib_031_private_and_public_return_their_class() -> None:
    """TC-LIB-031: the decorators private and public return the same class.

    Example: `@private class Automobile(Part)`.
    """
    # Given the library
    from snakeoil import Part, private, public

    # When two part classes are decorated
    class A(Part): ...

    class B(Part): ...

    # Then each is returned unchanged and is still a part
    assert private(A) is A
    assert public(B) is B
    assert issubclass(A, Part)


@pytest.mark.req("REQ-LIB-032")
def test_tc_lib_032_comment_doc_and_public_import_do_nothing() -> None:
    """TC-LIB-032: comment, doc and public_import can be called and return nothing.

    Example: `comment("text", about=Car)`.
    """
    # Given the library and a class
    from snakeoil import Part, comment, doc, public_import

    class A(Part): ...

    # When the four calls are made
    results = [
        comment("t"),
        comment("t", about=A),
        doc("t", about=A),
        public_import(A),
    ]

    # Then each returns None
    assert results == [None, None, None, None]


@pytest.mark.req("REQ-LIB-032")
def test_tc_lib_032_a_comment_can_be_assigned_to_a_name(tmp_path: Path) -> None:
    """TC-LIB-032: `Comment1 = comment("t")` passes strict mypy.

    Example: the named comment of training 01.
    """
    # Given a file that assigns the result of comment
    target = tmp_path / "named_comment.py"
    target.write_text(
        'from snakeoil import comment\n\nComment1 = comment("A named comment.")\n'
    )

    # When strict mypy and ruff run on it
    # Then both report no findings
    check_clean(target)


@pytest.mark.req("REQ-LIB-033")
@pytest.mark.parametrize("example", EXAMPLES, ids=[e.stem for e in EXAMPLES])
def test_tc_lib_033_the_package_examples_pass_the_checks(
    example: Path, tmp_path: Path
) -> None:
    """TC-LIB-033: each package example, copied to a .py file, passes mypy and ruff.

    Example: `examples/corpus_packages.pyoil` (OC-2, FR-1).
    """
    # Given the example copied to a .py file
    copy = tmp_path / f"{example.stem}.py"
    shutil.copy(example, copy)

    # When the strict type checker and the style checker run on the copy
    # Then both report no findings
    check_clean(copy)
