"""Checks of the language library for slice 9 (N-1, stage 1): derivation forms."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
EXAMPLE = ROOT / "examples" / "corpus_derivation.pyoil"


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


@pytest.mark.req("REQ-LIB-034")
def test_tc_lib_034_the_derivation_names_do_nothing_when_run() -> None:
    """TC-LIB-034: usage, ref and satisfy give back their input or an instance, Part takes parts.

    Example: `ref(x) is x` and `Part(sub=Part())`.
    """
    # Given the names of the derivation vocabulary
    from snakeoil import Derivation, Part, Requirement, ref, satisfy, usage

    class Stop(Requirement): ...

    class Context(Part): ...

    # When they are called
    marked = usage(Context)
    target = Part()
    referenced = ref(target)
    declared = satisfy(Stop, by="a.b")
    nested = Part(sub=Part())
    connection = Derivation(a=declared)

    # Then they return their input or an instance and do nothing else
    assert marked is Context
    assert referenced is target
    assert isinstance(declared, Stop)
    assert isinstance(nested, Part)
    assert isinstance(connection, Derivation)


@pytest.mark.req("REQ-LIB-034")
def test_tc_lib_034_the_forms_pass_strict_mypy(tmp_path: Path) -> None:
    """TC-LIB-034: `Original[R]`, `Derivation(a=b)` and `Part(sub=Part())` pass strict mypy.

    Example: `r1: Original[Req1]`.
    """
    # Given a small model with the annotated ends and the calls
    source = tmp_path / "forms.py"
    source.write_text(
        "from snakeoil import (\n"
        "    Derivation,\n    Derived,\n    Original,\n    Part,\n    Requirement,\n"
        "    ref,\n    satisfy,\n    usage,\n)\n\n\n"
        "class R1(Requirement): ...\n\n\n"
        "class R2(Requirement): ...\n\n\n"
        "class D(Derivation):\n"
        "    a: Original[R1]\n"
        "    b: Derived[R2]\n\n\n"
        "system = Part(sub=Part())\n\n\n"
        "@usage\n"
        "class Context(Part):\n"
        "    system = ref(system)\n"
        '    x = satisfy(R1, by="system")\n'
        '    y = satisfy(R2, by="system.sub")\n'
        "    D(a=x, b=y)\n"
    )

    # When strict mypy and ruff are run on it
    # Then both report no findings
    check_clean(source)


@pytest.mark.req("REQ-LIB-035")
def test_tc_lib_035_the_derivation_example_passes_the_checks(tmp_path: Path) -> None:
    """TC-LIB-035: the shipped derivation example passes strict mypy and ruff.

    Example: `examples/corpus_derivation.pyoil` copied to a .py file.
    """
    # Given the original copied to a .py file
    copy = tmp_path / EXAMPLE.with_suffix(".py").name
    copy.write_text(EXAMPLE.read_text())

    # When strict mypy and ruff are run on the copy
    # Then both report no findings
    check_clean(copy)
