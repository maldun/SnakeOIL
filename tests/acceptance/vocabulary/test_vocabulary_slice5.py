"""Checks of the language library for slice 5 (N-1, stage 1): action forms."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
LAMP = ROOT / "examples" / "lamp_actions.pyoil"
IMPORTS = (
    "from snakeoil import (\n"
    "    Action, Attribute, Conjugate, In, Out, Param, Part, Port, PortDef, connect, flow, perform\n"
    ")\n\n\n"
)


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


def strict(tmp_path: Path, source: str) -> subprocess.CompletedProcess[str]:
    target = tmp_path / "forms.py"
    target.write_text(source)
    return run_tool("mypy", "--strict", str(target))


@pytest.mark.req("REQ-LIB-018")
def test_tc_lib_018_a_class_can_derive_from_action() -> None:
    """TC-LIB-018: an action class and a class nested in it are valid classes.

    Example: `class IlluminateRegion(Action)` with `class SendOnOffCmd(Action)` inside.
    """
    # Given the library
    from snakeoil import Action

    # When a class derives from Action and holds a nested class derived from Action
    class A(Action):
        class B(Action):
            pass

    # Then both are subclasses of Action
    assert issubclass(A, Action)
    assert issubclass(A.B, Action)


@pytest.mark.req("REQ-LIB-019")
def test_tc_lib_019_parameter_annotations_pass_the_strict_type_check(
    tmp_path: Path,
) -> None:
    """TC-LIB-019: Param[D, T], In and Out as annotations give no strict mypy finding.

    Example: `light: Param[Out, Light]` and `on_off_cmd: In`.
    """
    # Given an action class with typed and untyped parameters
    source = (
        IMPORTS
        + "class Light(Attribute):\n    pass\n\n\n"
        + "class A(Action):\n"
        + "    light: Param[Out, Light]\n    glow: Param[In, Light]\n"
        + "    cmd: In\n    result: Out\n"
    )

    # When the strict type checker runs on it
    done = strict(tmp_path, source)

    # Then it reports no findings
    assert done.returncode == 0, done.stdout


@pytest.mark.req("REQ-LIB-020")
def test_tc_lib_020_flow_and_perform_pass_the_strict_type_check(
    tmp_path: Path,
) -> None:
    """TC-LIB-020: flow, perform and the perform keyword of connect give no strict mypy finding.

    Example: `flow(A.p, B.q)`, `perform(u.A, p=port.f)`, `connect(X.p, Y.q, perform=u.f)`.
    """
    # Given a model that uses the three forms
    source = (
        IMPORTS
        + "class Light(Attribute):\n    pass\n\n\n"
        + "class LightPort(PortDef):\n    light: Port[Out, Light]\n\n\n"
        + "class Act(Action):\n"
        + "    class A(Action):\n        p: Param[Out, Light]\n\n"
        + "    class B(Action):\n        p: Param[In, Light]\n\n"
        + "    the_flow = flow(A.p, B.p)\n\n\n"
        + "act = Act()\n\n\n"
        + "class Room(Part):\n"
        + "    class X(Part):\n        port: LightPort\n"
        + "        perform(act.A, p=port.light)\n\n"
        + "    class Y(Part):\n        port: Conjugate[LightPort]\n"
        + "        perform(act.B)\n\n"
        + "    link = connect(X.port, Y.port, perform=act.the_flow)\n"
    )

    # When the strict type checker runs on it
    done = strict(tmp_path, source)

    # Then it reports no findings
    assert done.returncode == 0, done.stdout
    # And the functions can be called
    from snakeoil import flow, perform

    assert flow("a", "b") is not None
    perform("a")


@pytest.mark.req("REQ-LIB-021")
def test_tc_lib_021_action_example_passes_the_strict_type_check_and_the_style_check(
    tmp_path: Path,
) -> None:
    """TC-LIB-021: the action look-alike, copied to a .py file, passes strict mypy and ruff.

    Example: both tools report no findings (OC-2, FR-1).
    """
    # Given the action look-alike copied to a .py file
    copy = tmp_path / "lamp_actions.py"
    shutil.copy(LAMP, copy)

    # When the strict type checker and the style checker run on the copy
    typed = run_tool("mypy", "--strict", str(copy))
    styled = run_tool(
        "ruff", "check", "--config", str(ROOT / "pyproject.toml"), str(copy)
    )

    # Then both report no findings
    assert typed.returncode == 0, typed.stdout
    assert styled.returncode == 0, styled.stdout
