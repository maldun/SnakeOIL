"""N-0 step 6: the whole translator, no stand-in (TC-INT-007; IF-003 real end to end).

Decides the whole-node requirements of N-0 that need reader and writer together.
"""

import io
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from snakeoil.refcheck.cli import main as refcheck

ROOT = Path(__file__).resolve().parents[4]
GOLDEN = ROOT / "tests" / "helpers" / "golden"
EXAMPLES = ("thermostat", "thermostat_structure", "snake")
PORTS = (
    "flashlight",
    "package_example",
    "comment_example",
    "documentation_example",
    "part_definition_example",
    "generalization_example",
    "subsetting_example",
    "redefinition_example",
    "requirement_derivation_example",
)
needs_engine = pytest.mark.skipif(
    shutil.which("podman") is None and shutil.which("docker") is None,
    reason="no container engine",
)


def translate(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "snakeoil", "translate", *args],
        env={**os.environ, "PYTHONPATH": str(ROOT / "src")},
        capture_output=True,
        text=True,
        check=False,
    )


@pytest.mark.req("IF-003")
@pytest.mark.req("REQ-TRN-001")
@pytest.mark.req("REQ-STR-002")
@pytest.mark.req("REQ-STR-003")
@pytest.mark.req("REQ-STR-005")
@pytest.mark.req("REQ-STR-007")
@pytest.mark.req("REQ-STR-008")
@pytest.mark.req("REQ-STR-009")
@pytest.mark.req("REQ-STR-010")
@pytest.mark.parametrize("name", EXAMPLES)
def test_tc_int_007_the_translation_equals_the_expected_file(
    name: str, tmp_path: Path
) -> None:
    """TC-INT-007: standard output and -o give the expected text.

    Example: `snake.pyoil` gives `snake.sysml`.
    """
    # Given an example / When it is translated to standard output and to a file
    model = str(ROOT / "examples" / f"{name}.pyoil")
    target = tmp_path / f"{name}.sysml"
    shown, written = translate(model), translate(model, "-o", str(target))

    # Then both are the expected text
    expected = (GOLDEN / f"{name}.sysml").read_text()
    assert (shown.returncode, written.returncode) == (0, 0)
    assert shown.stdout == expected
    assert target.read_text() == expected


@pytest.mark.req("REQ-TRN-002")
@pytest.mark.req("REQ-TRN-003")
def test_tc_int_007_the_exit_codes(tmp_path: Path) -> None:
    """TC-INT-007: 1 for a wrong model, 2 with the path for a missing one.

    Example: `nope.pyoil`.
    """
    # Given a broken model and a missing path
    broken = tmp_path / "broken.pyoil"
    broken.write_text("class Lamp(:\n")
    missing = tmp_path / "nope.pyoil"

    # When each is translated
    first, second = translate(str(broken)), translate(str(missing))

    # Then the exit codes follow and the path is named
    assert (first.returncode, second.returncode) == (1, 2)
    assert str(missing) in second.stderr


@pytest.mark.req("REQ-RQT-003")
@pytest.mark.req("REQ-RQT-005")
def test_tc_int_007_documentation_and_always_marker() -> None:
    """TC-INT-007: the requirement prose and the always comment are written.

    Example: REQ-T-002.
    """
    # Given the thermostat example / When it is translated
    text = translate(str(ROOT / "examples" / "thermostat.pyoil")).stdout

    # Then documentation and marker are there
    assert (
        "doc /* Prose hint, not verified: the hysteresis is always greater than zero. */"
        in text
    )
    assert "        // always\n" in text


def accepted(path: Path) -> None:
    out = io.StringIO()
    code = refcheck(["check", str(path)], root=ROOT, stdout=out)
    assert "ACCEPTED" in out.getvalue() and code == 0, out.getvalue()


@pytest.mark.large
@needs_engine
@pytest.mark.req("IF-003")
@pytest.mark.parametrize("name", EXAMPLES)
def test_tc_int_007_the_real_pilot_accepts_the_example(
    name: str, tmp_path: Path
) -> None:
    """TC-INT-007: verdict ACCEPTED for the translated example.

    Example: `thermostat`.
    """
    # Given the translated example
    target = tmp_path / f"{name}.sysml"
    assert (
        translate(
            str(ROOT / "examples" / f"{name}.pyoil"), "-o", str(target)
        ).returncode
        == 0
    )

    # When the real pilot checks it / Then it is accepted
    accepted(target)


@pytest.mark.large
@needs_engine
@pytest.mark.req("REQ-REF-004")
@pytest.mark.req("REQ-REF-010")
@pytest.mark.parametrize("name", PORTS)
def test_tc_int_007_the_real_pilot_accepts_the_port(name: str, tmp_path: Path) -> None:
    """TC-INT-007: verdict ACCEPTED for each OMG port that is present.

    Example: `flashlight`; skipped without the port.
    """
    port = ROOT / "third_party" / "omg-ports" / f"{name}.pyoil"
    if not port.exists():
        pytest.skip(f"the port {port.name} is not fetched")

    # Given the translated port
    target = tmp_path / f"{name}.sysml"
    assert translate(str(port), "-o", str(target)).returncode == 0

    # When the real pilot checks it / Then it is accepted
    accepted(target)
