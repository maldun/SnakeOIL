"""A-23: one command per check and the container recipe (REQ-REP-003, REQ-REP-004)."""

import os
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]


@pytest.mark.req("REQ-REP-003")
@pytest.mark.parametrize(
    ("command", "expected"),
    [("test", "pytest tests"), ("lint", "ruff check src tests"), ("types", "mypy src")],
)
def test_tc_rep_003_one_command_per_check(command: str, expected: str) -> None:
    """TC-REP-003: `./dev --dry-run <command>` prints the tool call.

    Example: `test` prints `pytest tests`.
    """
    # Given local mode / When the command is run dry
    done = subprocess.run(
        [str(ROOT / "dev"), "--dry-run", command],
        env={**os.environ, "DEV_MODE": "local"},
        capture_output=True,
        text=True,
        check=False,
    )

    # Then it ends cleanly and prints the call
    assert done.returncode == 0, done.stderr
    assert done.stdout.strip() == expected


@pytest.mark.req("REQ-REP-004")
def test_tc_rep_004_the_container_recipe() -> None:
    """TC-REP-004: Python 3.12, Java 21 JDK and the pinned tools.

    Example: every requirement line is `name==version` (hash lines since A-52).
    """
    # Given the recipe and the lock / When they are read
    recipe = (ROOT / "containers" / "Containerfile").read_text()
    lock = [
        line.strip().removesuffix(" \\")
        for line in (ROOT / "requirements-dev.lock").read_text().splitlines()
        if line.strip()
        and not line.startswith("#")
        and not line.lstrip().startswith("--hash=")
    ]

    # Then the recipe names both and installs from the lock
    assert "python3.12" in recipe.lower() or "python 3.12" in recipe.lower()
    assert "21-jdk" in recipe
    assert "requirements-dev.lock" in recipe
    # And the lock pins the tools
    assert all("==" in line for line in lock)
    assert {"pytest", "ruff", "mypy"} <= {line.split("==")[0] for line in lock}
