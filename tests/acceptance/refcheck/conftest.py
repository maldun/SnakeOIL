"""Shared fixtures of the reference check checks."""

from pathlib import Path

import pytest


def write_pins(root: Path, pilot_tag: str = "T1", examples_tag: str = "T1") -> None:
    """Write a pin file into root/tools/pins.toml."""
    (root / "tools").mkdir(parents=True, exist_ok=True)
    (root / "tools" / "pins.toml").write_text(
        f'pilot_tag = "{pilot_tag}"\nexamples_tag = "{examples_tag}"\n'
    )


@pytest.fixture
def root(tmp_path: Path) -> Path:
    """A project folder with a pin file (TR-GEN-003)."""
    folder = tmp_path / "proj"
    folder.mkdir()
    write_pins(folder)
    return folder


@pytest.fixture
def sysml_file(root: Path) -> Path:
    """A SysML file to check."""
    path = root / "a.sysml"
    path.write_text("package A {}\n")
    return path
