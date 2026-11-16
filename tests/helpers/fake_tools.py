"""Fake command line tools for the dev script checks (TR-ENV-001)."""

import os
import stat
from pathlib import Path


def make_fake_tool(folder: Path, name: str, exit_code: int) -> Path:
    """Create an executable that records its arguments and exits with a code."""
    folder.mkdir(parents=True, exist_ok=True)
    tool = folder / name
    calls = folder / f"{name}.calls"
    tool.write_text(f'#!/usr/bin/env bash\necho "$@" >> "{calls}"\nexit {exit_code}\n')
    tool.chmod(tool.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    return tool


def calls_of(folder: Path, name: str) -> list[str]:
    """Return the argument lines a fake tool recorded."""
    calls = folder / f"{name}.calls"
    return calls.read_text().splitlines() if calls.exists() else []


def clean_env(path: str, **extra: str) -> dict[str, str]:
    """Environment with only the given PATH and extra variables."""
    env = {"PATH": path, "HOME": os.environ.get("HOME", "/tmp")}
    env.update(extra)
    return env
