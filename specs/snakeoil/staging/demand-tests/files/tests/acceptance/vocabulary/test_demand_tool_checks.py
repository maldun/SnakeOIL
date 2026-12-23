# SPDX-License-Identifier: MPL-2.0
"""The demand forms under strict mypy and ruff (N-1, stage 1, TR-DEM-005).

The tools run at the versions of `requirements-dev.lock` on a copy of the model named
`.py`, with `src` as the only added path.
"""

import os
import re
import subprocess
import sys
from importlib.metadata import version
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]

HEADER = (
    "from snakeoil import Part, attribute, requirement\n\n\n"
    "class Clock(Part):\n"
    "    elapsed: attribute[float]\n"
    "    limit: attribute[float]\n\n\n"
)
# the forms of SYN-043 to SYN-046: function, method with self, value, version
FORMS = HEADER + (
    '@requirement(id="R1")\n'
    "def positive(c: Clock) -> bool:\n"
    "    return c.limit > 0.0\n\n\n"
    '@requirement(id="R2")\n'
    "class Running:\n"
    "    def constraint(self, c: Clock) -> bool:\n"
    "        return c.elapsed >= 0.0\n\n\n"
    '@requirement(id="R3")\n'
    "class Long:\n"
    "    longest = 60.0\n\n"
    "    def constraint(self, c: Clock) -> bool:\n"
    "        return c.elapsed <= self.longest\n\n\n"
    '@requirement(id="R4")\n'
    "class Short(Long):\n"
    "    longest = 5.0\n"
)
MISSPELT = HEADER + (
    '@requirement(id="R1")\n'
    "def positive(c: Clock) -> bool:\n"
    "    return c.limt > 0.0\n\n\n"  # first misspelling
    '@requirement(id="R2")\n'
    "class Running:\n"
    "    def constraint(self, c: Clock) -> bool:\n"
    "        return c.limt >= 0.0\n"  # second misspelling
)


def locked(tool: str) -> str:
    """The version of a tool in requirements-dev.lock."""
    lock = (ROOT / "requirements-dev.lock").read_text()
    found = re.search(rf"^{tool}==([^\s\\;]+)", lock, re.MULTILINE)
    assert found, tool
    return found[1]


def run(tmp_path: Path, source: str, *command: str) -> subprocess.CompletedProcess[str]:
    """Run a tool on the source written as a .py file, at the locked version."""
    tool = command[0]
    assert version(tool) == locked(tool)
    copy = tmp_path / "model.py"
    copy.write_text(source)
    return subprocess.run(
        [sys.executable, "-m", *command, str(copy)],
        cwd=tmp_path,
        env={**os.environ, "MYPYPATH": str(ROOT / "src")},
        check=False,
        capture_output=True,
        text=True,
    )


def mypy(tmp_path: Path, source: str) -> subprocess.CompletedProcess[str]:
    """Strict mypy on the source."""
    return run(
        tmp_path, source, "mypy", "--strict", "--cache-dir", str(tmp_path / "cache")
    )


def ruff(tmp_path: Path, source: str) -> subprocess.CompletedProcess[str]:
    """`ruff check` with the project's configuration."""
    return run(
        tmp_path,
        source,
        "ruff",
        "check",
        "--no-cache",
        "--config",
        str(ROOT / "ruff.toml"),
    )


@pytest.mark.req("REQ-LIB-038")
@pytest.mark.req("REQ-LIB-036")
@pytest.mark.req("REQ-LIB-037")
def test_tc_lib_038_the_demand_forms_pass_mypy_and_ruff(tmp_path: Path) -> None:
    """TC-LIB-038: a model with the demand forms has no finding.

    Example: a requirement function, a method with self, a value and a version.
    """
    # Given a model with the forms of SYN-043 to SYN-046 / When both tools check it
    types, style = mypy(tmp_path, FORMS), ruff(tmp_path, FORMS)

    # Then neither reports a finding
    assert types.returncode == 0, types.stdout + types.stderr
    assert style.returncode == 0, style.stdout + style.stderr


@pytest.mark.req("REQ-LIB-039")
def test_tc_lib_039_a_misspelt_member_is_found_by_mypy(tmp_path: Path) -> None:
    """TC-LIB-039: `c.limt` is reported at both places.

    Example: in a requirement function and in a constraint method.
    """
    # Given a model with the member misspelt twice / When mypy checks it
    done = mypy(tmp_path, MISSPELT)

    # Then it ends with findings (1; 2 would be a failed call) and names both lines
    assert done.returncode == 1, done.stdout + done.stderr
    lines = [n for n, text in enumerate(MISSPELT.splitlines(), 1) if "c.limt" in text]
    findings = [
        int(m[1])
        for m in re.finditer(r'model\.py:(\d+): error: [^\n]*"limt"', done.stdout)
    ]
    assert findings == lines, done.stdout


@pytest.mark.req("REQ-LIB-036")
@pytest.mark.req("REQ-LIB-037")
def test_tc_lib_038_the_marks_return_the_function_itself() -> None:
    """TC-LIB-038: `requirement` and `unsafe` return the very function they mark.

    Example: a function keeps its identity and its result under both.
    """
    # Given the two decorators and a function
    from snakeoil import requirement, unsafe

    def half(x: float) -> float:
        return x / 2.0

    # When each marks it / Then the same object comes back
    assert requirement(id="R1")(half) is half
    assert unsafe(half) is half
