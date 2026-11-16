"""Checks of the ./dev entry script (N-6, stage 1)."""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

from tests.helpers.fake_tools import calls_of, clean_env, make_fake_tool

ROOT = Path(__file__).resolve().parents[3]
BASH = shutil.which("bash") or "/usr/bin/bash"


def run_dev(
    project: Path, env: dict[str, str], *args: str
) -> subprocess.CompletedProcess[str]:
    """Run the project's ./dev script with a clean environment."""
    return subprocess.run(
        [BASH, str(project / "dev"), *args],
        cwd=project,
        env=env,
        text=True,
        check=False,
        capture_output=True,
        timeout=60,
    )


@pytest.fixture
def project(tmp_path: Path) -> Path:
    """A project folder holding only a copy of the dev script (TR-GEN-003)."""
    folder = tmp_path / "proj"
    folder.mkdir()
    shutil.copy(ROOT / "dev", folder / "dev")
    (folder / "dev").chmod(0o755)
    return folder


@pytest.mark.req("REQ-ENV-003")
def test_tc_env_003_container_mounts_project_folder(
    project: Path, tmp_path: Path
) -> None:
    """TC-ENV-003: the container command mounts the project folder at /work.

    Example: `podman run ... -v /tmp/x/proj:/work ...`.
    """
    # Given a fake podman first on PATH
    fakes = tmp_path / "fakes"
    make_fake_tool(fakes, "podman", 0)
    env = clean_env(f"{fakes}:/usr/bin:/bin")

    # When ./dev --dry-run test is run in container mode
    result = run_dev(project, env, "--dry-run", "test")

    # Then it prints a podman run command that mounts the project folder
    assert result.returncode == 0, result.stderr
    assert "podman run" in result.stdout
    assert f"-v {project}:/work" in result.stdout
    # And nothing was started
    assert calls_of(fakes, "podman") == []


@pytest.mark.req("REQ-ENV-004")
def test_tc_env_004_venv_recipe_prints_commands(project: Path) -> None:
    """TC-ENV-004: the venv recipe creates a 3.12 venv and installs the lock.

    Example: `python3.12 -m venv .venv`.
    """
    # Given no tool is installed (empty PATH)
    empty = project.parent / "empty"
    empty.mkdir()
    env = clean_env(str(empty))

    # When ./dev --dry-run venv is run
    result = run_dev(project, env, "--dry-run", "venv")

    # Then it prints the venv creation and the install from the lock file
    assert result.returncode == 0, result.stderr
    assert "python3.12 -m venv" in result.stdout
    assert "pip install -r requirements-dev.lock" in result.stdout


def tool_run(
    project: Path, tmp_path: Path, command: str, tool: str, code: int
) -> tuple[subprocess.CompletedProcess[str], list[str]]:
    """Run ./dev <command> in local mode with a fake tool exiting with code."""
    fakes = tmp_path / f"fakes-{tool}-{code}"
    make_fake_tool(fakes, tool, code)
    env = clean_env(str(fakes), DEV_MODE="local")
    result = run_dev(project, env, command)
    return result, calls_of(fakes, tool)


@pytest.mark.req("REQ-ENV-005")
@pytest.mark.parametrize("code", [0, 1])
def test_tc_env_005_test_command_follows_pytest(
    project: Path, tmp_path: Path, code: int
) -> None:
    """TC-ENV-005: ./dev test runs pytest and returns its exit code state.

    Example: fake pytest exits 1, so ./dev test exits non-zero.
    """
    # Given local mode and a fake pytest exiting with the given code
    # When ./dev test is run
    result, calls = tool_run(project, tmp_path, "test", "pytest", code)

    # Then pytest was run once
    assert len(calls) == 1
    # And the exit code is 0 only if pytest passed
    assert (result.returncode == 0) == (code == 0)


@pytest.mark.req("REQ-ENV-006")
@pytest.mark.parametrize("code", [0, 1])
def test_tc_env_006_lint_command_follows_ruff(
    project: Path, tmp_path: Path, code: int
) -> None:
    """TC-ENV-006: ./dev lint runs `ruff check` and returns its state.

    Example: fake ruff exits 1, so ./dev lint exits non-zero.
    """
    # Given local mode and a fake ruff exiting with the given code
    # When ./dev lint is run
    result, calls = tool_run(project, tmp_path, "lint", "ruff", code)

    # Then ruff check was run once
    assert len(calls) == 1
    assert calls[0].startswith("check")
    # And the exit code is 0 only if ruff passed
    assert (result.returncode == 0) == (code == 0)


@pytest.mark.req("REQ-ENV-007")
@pytest.mark.parametrize("code", [0, 1])
def test_tc_env_007_types_command_follows_mypy(
    project: Path, tmp_path: Path, code: int
) -> None:
    """TC-ENV-007: ./dev types runs mypy and returns its state.

    Example: fake mypy exits 1, so ./dev types exits non-zero.
    """
    # Given local mode and a fake mypy exiting with the given code
    # When ./dev types is run
    result, calls = tool_run(project, tmp_path, "types", "mypy", code)

    # Then mypy was run once
    assert len(calls) == 1
    # And the exit code is 0 only if mypy passed
    assert (result.returncode == 0) == (code == 0)


@pytest.mark.req("REQ-ENV-008")
def test_tc_env_008_missing_container_engine_is_reported(
    project: Path, tmp_path: Path
) -> None:
    """TC-ENV-008: without podman and docker a clear message appears.

    Example: stderr contains `no container engine`.
    """
    # Given container mode and a PATH folder without podman and docker
    empty = tmp_path / "nothing"
    empty.mkdir()
    env = clean_env(str(empty))

    # When ./dev test is run
    result = run_dev(project, env, "test")

    # Then the message says there is no container engine
    assert "no container engine" in (result.stdout + result.stderr).lower()
    # And there is no stack trace
    assert "Traceback" not in result.stderr
    # And the exit code is non-zero
    assert result.returncode != 0
    assert os.path.exists(project / "dev")
