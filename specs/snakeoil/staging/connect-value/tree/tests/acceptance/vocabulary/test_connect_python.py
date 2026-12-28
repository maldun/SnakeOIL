"""Checks that models with the connecting forms are ordinary Python (G-CONNECT.VALUE).

Each model runs in a process of its own with the library of the tree under test
(TR-CON-005), and the real checkers read it with the project's settings (TR-CON-004).
"""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from tests.helpers.connect_models import RUNNABLE

ROOT = Path(__file__).resolve().parents[3]
PLACEHOLDER = """
from snakeoil import Part, attribute


class Motor(Part):
    speed: attribute[float]


motor = Motor()
placeholder = motor.speed
assert placeholder.instance is motor
assert placeholder.name == "speed"
try:
    motor.nothing
except AttributeError:
    pass
else:
    raise SystemExit("an unknown name did not raise AttributeError")
"""


def run(script: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(script)],
        cwd=script.parent,
        env={**os.environ, "PYTHONPATH": str(ROOT / "src")},
        check=False,
        capture_output=True,
        text=True,
    )


@pytest.mark.req("REQ-SYN-073")
@pytest.mark.parametrize("name", sorted(RUNNABLE))
def test_tc_con_009_a_model_runs_as_python(tmp_path: Path, name: str) -> None:
    """TC-CON-009: each model runs without an exception.

    Example: `bind(motor.speed, gearbox.input_speed)` with `motor: Motor = Motor()`.
    """
    # Given the model as a file
    script = tmp_path / f"{name}.py"
    script.write_text(RUNNABLE[name])

    # When Python runs it
    result = run(script)

    # Then there is no exception
    assert (result.returncode, result.stderr) == (0, "")


@pytest.mark.req("REQ-LIB-042")
def test_tc_con_009_a_part_value_gives_a_placeholder(tmp_path: Path) -> None:
    """TC-CON-009: the placeholder keeps the instance and the name; unknown names raise.

    Example: `Motor().speed` and `Motor().nothing`.
    """
    # Given the statements
    script = tmp_path / "placeholder.py"
    script.write_text(PLACEHOLDER)

    # When Python runs them / Then every assertion holds
    result = run(script)
    assert (result.returncode, result.stderr) == (0, "")


def check(tmp_path: Path, script: Path) -> dict[str, str]:
    """The output of every checker that reports a finding, with the project settings."""
    project = json.loads((ROOT / "pyrightconfig.json").read_text())
    for key in ("include", "exclude", "venv", "venvPath"):
        project.pop(key, None)
    project |= {"include": ["."], "extraPaths": [str(ROOT / "src")]}
    (tmp_path / "pyrightconfig.json").write_text(json.dumps(project))
    python = ["--pythonpath", sys.executable]
    commands = {
        "ruff": (ROOT, ["ruff", "check", "--config", str(ROOT / "ruff.toml")]),
        "mypy": (ROOT, ["mypy", "--strict"]),
        "pyright": (tmp_path, ["pyright", "-p", "pyrightconfig.json", *python]),
        "ty": (
            tmp_path,
            ["ty", "check", "--python", sys.prefix]
            + ["--extra-search-path", str(ROOT / "src")],
        ),
    }
    found = {}
    for name, (folder, command) in commands.items():
        files = [] if name == "pyright" else [str(script)]
        result = subprocess.run(
            [sys.executable, "-m", *command, *files],
            cwd=folder,
            check=False,
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            found[name] = result.stdout + result.stderr
    return found


VALUES = (
    " = Motor()",
    " = Gearbox()",
    " = Inner()",
    " = P()",
    " = VerificationSkill()",
)


def without_values(source: str) -> str:
    for value in VALUES:
        source = source.replace(value, "")
    return source


@pytest.mark.req("REQ-SYN-074")
@pytest.mark.parametrize("name", sorted(RUNNABLE))
def test_tc_con_010_a_model_passes_the_checkers(tmp_path: Path, name: str) -> None:
    """TC-CON-010: ruff, mypy --strict, pyright and ty report nothing.

    Example: `motor.speed` is a known name because `motor: Motor = Motor()`.
    """
    # Given the model without a suppression, and without the values as the control
    source = RUNNABLE[name]
    assert "noqa" not in source
    assert "type: ignore" not in source
    script = tmp_path / "with" / f"{name}.py"
    control = tmp_path / "without" / f"{name}.py"
    for path, text in ((script, source), (control, without_values(source))):
        path.parent.mkdir()
        path.write_text(text)

    # When the four checkers read it
    # Then there is no finding
    assert check(script.parent, script) == {}

    # And the control without the values is reported
    assert check(control.parent, control) != {}
