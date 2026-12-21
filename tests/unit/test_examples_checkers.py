"""Every shipped example passes the style and type check (OC-2; verification of G-MVP, F-8).

`ruff check examples` finds no `.pyoil` file, so each one is checked as a `.py` copy.
"""

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
EXAMPLES = sorted((ROOT / "examples").glob("*.pyoil"))


@pytest.mark.parametrize("example", EXAMPLES, ids=lambda path: path.stem)
def test_example_has_no_style_or_type_finding(example: Path, tmp_path: Path) -> None:
    """OC-2: ruff and strict mypy report nothing for a shipped example.

    Example: `thermostat.pyoil` has no unused `noqa`.
    """
    # Given a copy of the example as a Python file
    copy = tmp_path / f"{example.stem}.py"
    copy.write_text(example.read_text())

    # When ruff and strict mypy of the locked versions are run on it
    results = [
        subprocess.run(
            [sys.executable, "-m", *argv, str(copy)],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
        )
        for argv in (
            ["ruff", "check", "--config", str(ROOT / "pyproject.toml")],
            ["mypy", "--strict"],
        )
    ]

    # Then neither reports a finding
    assert [r.stdout for r in results if r.returncode != 0] == []
