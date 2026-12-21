"""Checks of the language library for slice 6 (N-1, stage 1): state machine forms."""

import importlib.util
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
SNAKE = ROOT / "examples" / "snake.pyoil"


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


@pytest.mark.req("REQ-LIB-022")
def test_tc_lib_022_a_class_can_derive_from_statemachine_and_state() -> None:
    """TC-LIB-022: a machine class and a state class nested in it are valid classes.

    Example: `class GameFlow(StateMachine)` with `class Idle(State)` inside.
    """
    # Given the library
    from snakeoil import State, StateMachine

    # When a class derives from StateMachine and holds a nested class derived from State
    class GameFlow(StateMachine):
        class Idle(State):
            pass

    # Then both are subclasses of the base classes
    assert issubclass(GameFlow, StateMachine)
    assert issubclass(GameFlow.Idle, State)


@pytest.mark.req("REQ-LIB-023")
def test_tc_lib_023_the_decorators_pass_the_strict_type_check(tmp_path: Path) -> None:
    """TC-LIB-023: on_entry, on_exit and transition (with a trigger) give no strict mypy finding.

    Example: `@transition(Idle, Running, trigger=lambda g: g.key_in == "space")`.
    """
    # Given a machine that uses the three decorators, with and without a trigger
    source = (
        "from snakeoil import (\n"
        "    Part, State, StateMachine, attribute, on_entry, on_exit, transition\n"
        ")\n\n\n"
        "class Game(Part):\n    key_in: attribute[str]\n\n\n"
        "class Flow(StateMachine):\n"
        "    subject = Game\n\n"
        "    class Idle(State):\n        initial = True\n\n"
        "    class Running(State):\n"
        "        @on_entry\n        @staticmethod\n        def start_up(g: Game) -> None: ...\n\n"
        "        @on_exit\n        @staticmethod\n        def shut_down(g: Game) -> None: ...\n\n"
        "    class Over(State): ...\n\n"
        '    @transition(Idle, Running, trigger=lambda g: g.key_in == "space")\n'
        "    @staticmethod\n"
        "    def begin(g: Game) -> bool:\n        return True\n\n"
        "    @transition(Running, Over)\n"
        "    @staticmethod\n"
        "    def crash(g: Game) -> bool:\n        return False\n"
    )
    target = tmp_path / "forms.py"
    target.write_text(source)

    # When the strict type checker runs on it
    done = run_tool("mypy", "--strict", str(target))

    # Then it reports no findings
    assert done.returncode == 0, done.stdout
    # And the module can be loaded, so the decorators can be applied at run time
    spec = importlib.util.spec_from_file_location("forms", target)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)


@pytest.mark.req("REQ-LIB-024")
def test_tc_lib_024_snake_example_passes_the_strict_type_check_and_the_style_check(
    tmp_path: Path,
) -> None:
    """TC-LIB-024: the Snake model, copied to a .py file, passes strict mypy and ruff.

    Example: both tools report no findings (OC-2, FR-1).
    """
    # Given the Snake model copied to a .py file
    copy = tmp_path / "snake.py"
    shutil.copy(SNAKE, copy)

    # When the strict type checker and the style checker run on the copy
    typed = run_tool("mypy", "--strict", str(copy))
    styled = run_tool(
        "ruff", "check", "--config", str(ROOT / "pyproject.toml"), str(copy)
    )

    # Then both report no findings
    assert typed.returncode == 0, typed.stdout
    assert styled.returncode == 0, styled.stdout
