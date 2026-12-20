"""Container recipe and lock file checks (N-6, stage 0)."""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]


@pytest.mark.req("REQ-ENV-001")
def test_tc_env_001_containerfile_names_python_and_jdk() -> None:
    """TC-ENV-001: the recipe names Python 3.12 and a Java 21 JDK.

    Example: containers/Containerfile has `FROM ...temurin:21-jdk` and
    installs python3.12.
    """
    # Given the container recipe as committed
    recipe = ROOT / "containers" / "Containerfile"
    assert recipe.exists(), "containers/Containerfile is missing"
    text = recipe.read_text()

    # When the recipe text is read
    # Then it names a JDK 21 base image and installs python3.12
    assert re.search(r"temurin:21-jdk|openjdk-21", text)
    assert "python3.12" in text
    # And it names no other Python version
    assert not re.search(r"python3\.(?!12)\d+", text)


@pytest.mark.req("REQ-ENV-002")
def test_tc_env_002_lock_file_pins_every_tool() -> None:
    """TC-ENV-002: every requirement line is name==version; the tools are listed.

    Example: `pytest==9.2.0` (since A-52 followed by its `--hash` lines).
    """
    # Given the lock file and the container recipe
    lock = (ROOT / "requirements-dev.lock").read_text().splitlines()
    lines = [x for x in lock if x.strip() and not x.startswith("#")]
    # And the hash lines that A-52 adds below each requirement are not requirements
    lines = [x for x in lines if not x.lstrip().startswith("--hash=")]

    # When both are read
    # Then every line is name==version (a trailing backslash continues it)
    assert lines
    assert all(re.fullmatch(r"[A-Za-z0-9_.\-]+==[0-9][^\s]*( \\)?", x) for x in lines)
    # And pytest, ruff and mypy are listed
    names = {x.split("==")[0].lower() for x in lines}
    assert {"pytest", "ruff", "mypy"} <= names
    # And the container recipe installs from the lock file
    recipe = ROOT / "containers" / "Containerfile"
    assert recipe.exists(), "containers/Containerfile is missing"
    assert "requirements-dev.lock" in recipe.read_text()
