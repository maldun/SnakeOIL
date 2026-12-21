"""Checks of the language library for slice 4 (N-1, stage 1): port, attribute and interface forms."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
LAMP = ROOT / "examples" / "lamp_structure.pyoil"
IMPORTS = (
    "from snakeoil import Attribute, Conjugate, Out, Part, Port, PortDef, connect\n\n\n"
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


@pytest.mark.req("REQ-LIB-013")
def test_tc_lib_013_a_class_can_derive_from_attribute() -> None:
    """TC-LIB-013: a model class can derive from Attribute.

    Example: `class Request(Attribute)`.
    """
    # Given the library
    from snakeoil import Attribute

    # When a class derives from Attribute
    class Request(Attribute):
        pass

    # Then it is a subclass of Attribute
    assert issubclass(Request, Attribute)


@pytest.mark.req("REQ-LIB-014")
def test_tc_lib_014_a_class_can_derive_from_portdef() -> None:
    """TC-LIB-014: a model class can derive from PortDef and has a Port member.

    Example: `class RequestPort(PortDef)` with `request: Port[Out, float]`.
    """
    # Given the library
    from snakeoil import Out, Port, PortDef

    # When a class derives from PortDef with a Port annotation
    class RequestPort(PortDef):
        request: Port[Out, float]

    # Then it is a subclass of PortDef
    assert issubclass(RequestPort, PortDef)


@pytest.mark.req("REQ-LIB-015")
def test_tc_lib_015_conjugate_passes_the_strict_type_check(tmp_path: Path) -> None:
    """TC-LIB-015: an annotation Conjugate[P] gives no strict mypy finding.

    Example: `request_port: Conjugate[RequestPort]`.
    """
    # Given a part with a conjugated port in a file
    source = (
        IMPORTS
        + "class RequestPort(PortDef):\n    request: Port[Out, float]\n\n\n"
        + "class Lamp(Part):\n    request_port: Conjugate[RequestPort]\n"
    )
    target = tmp_path / "conjugate.py"
    target.write_text(source)

    # When the strict type checker runs on it
    done = run_tool("mypy", "--strict", str(target))

    # Then it reports no findings
    assert done.returncode == 0, done.stdout


@pytest.mark.req("REQ-LIB-016")
def test_tc_lib_016_connect_passes_the_strict_type_check(tmp_path: Path) -> None:
    """TC-LIB-016: connect(first, second) is accepted by strict mypy and can be called.

    Example: `person_to_lamp = connect(Person.request_port, Lamp.request_port)`.
    """
    # Given a part with two nested parts and an interface
    source = (
        IMPORTS
        + "class RequestPort(PortDef):\n    request: Port[Out, float]\n\n\n"
        + "class Room(Part):\n"
        + "    class Person(Part):\n        request_port: RequestPort\n\n"
        + "    class Lamp(Part):\n        request_port: Conjugate[RequestPort]\n\n"
        + "    person_to_lamp = connect(Person.request_port, Lamp.request_port)\n"
    )
    target = tmp_path / "interface.py"
    target.write_text(source)

    # When the strict type checker runs on it
    done = run_tool("mypy", "--strict", str(target))

    # Then it reports no findings
    assert done.returncode == 0, done.stdout
    # And the function can be called with two values
    from snakeoil import connect

    assert connect("a", "b") is not None


@pytest.mark.req("REQ-LIB-017")
def test_tc_lib_017_lamp_example_passes_the_strict_type_check_and_the_style_check(
    tmp_path: Path,
) -> None:
    """TC-LIB-017: the lamp example, copied to a .py file, passes strict mypy and ruff.

    Example: both tools report no findings (OC-2, FR-1).
    """
    # Given the lamp example copied to a .py file
    copy = tmp_path / "lamp_structure.py"
    shutil.copy(LAMP, copy)

    # When the strict type checker and the style checker run on the copy
    typed = run_tool("mypy", "--strict", str(copy))
    styled = run_tool(
        "ruff", "check", "--config", str(ROOT / "pyproject.toml"), str(copy)
    )

    # Then both report no findings
    assert typed.returncode == 0, typed.stdout
    assert styled.returncode == 0, styled.stdout
