"""Smoke checks against the real pilot and engine (stage 3, owner's machine)."""

import io
import shutil
import subprocess
from pathlib import Path

import pytest

from snakeoil.refcheck.cli import main

ROOT = Path(__file__).resolve().parents[2]
pytestmark = [
    pytest.mark.large,
    pytest.mark.skipif(
        shutil.which("podman") is None and shutil.which("docker") is None,
        reason="no container engine",
    ),
]
FLASHLIGHT = (
    ROOT / "third_party/omg-examples/2026-09.1/sysml/src/examples"
    "/Flashlight Example/Flashlight Example.sysml"
)


@pytest.mark.req("REQ-ENV-001")
def test_smoke_env_001_image_builds_with_python_and_jdk() -> None:
    """SMOKE-ENV-001: the image builds; Python 3.12 and javac 21 are inside.

    Example: `./dev image` exits 0.
    """
    # Given a rootless engine on the owner's machine
    # When ./dev image is built and queried
    build = subprocess.run(
        [str(ROOT / "dev"), "image"], check=False, capture_output=True, text=True
    )
    # Then the build succeeds
    assert build.returncode == 0, build.stderr
    versions = subprocess.run(
        [str(ROOT / "dev"), "exec", "sh", "-c", "python3.12 --version; javac -version"],
        check=False,
        capture_output=True,
        text=True,
    )
    # And Python is 3.12 and javac is 21
    assert "Python 3.12" in versions.stdout + versions.stderr
    assert "javac 21" in versions.stdout + versions.stderr


@pytest.mark.req("REQ-CHK-001")
def test_smoke_chk_001_real_pilot_accepts_flashlight() -> None:
    """SMOKE-CHK-001: the real pilot accepts the OMG Flashlight example.

    Example: verdict ACCEPTED, exit code 0.
    """
    # Given the pinned pilot and the fetched Flashlight example
    out = io.StringIO()
    # When check is run on it
    code = main(["check", str(FLASHLIGHT)], root=ROOT, stdout=out)
    # Then the verdict is ACCEPTED and the exit code 0
    assert "ACCEPTED" in out.getvalue()
    assert code == 0


@pytest.mark.req("REQ-CHK-002")
def test_smoke_chk_002_real_pilot_rejects_broken_file(tmp_path: Path) -> None:
    """SMOKE-CHK-002: the real pilot rejects a file with an undefined type.

    Example: `attribute x : Undefined;` is REJECTED with line and column.
    """
    # Given a file with an undefined type
    broken = tmp_path / "broken.sysml"
    broken.write_text("package B {\n  part def A { attribute x : Undefined; }\n}\n")
    out = io.StringIO()
    # When check is run on it
    code = main(["check", str(broken)], root=ROOT, stdout=out)
    # Then the verdict is REJECTED with the exit code 1
    assert "REJECTED" in out.getvalue()
    assert code == 1
    # And a message with line and column names the undefined type
    assert "Undefined" in out.getvalue()
    assert "line 2" in out.getvalue()


@pytest.mark.req("REQ-CHK-001")
def test_smoke_chk_003_file_directly_in_tmp_is_checked() -> None:
    """SMOKE-CHK-003: a file directly in /tmp is checked, not refused.

    Example: podman refuses SELinux relabeling of /tmp itself, so the file
    is copied to a fresh temporary folder first (amendment A-02).
    """
    # Given a file with an undefined type directly in /tmp
    broken = Path("/tmp") / "snakeoil_smoke_broken.sysml"
    broken.write_text("package B { part p : Missing; }\n")
    out = io.StringIO()
    try:
        # When check is run on it
        code = main(["check", str(broken)], root=ROOT, stdout=out)
    finally:
        broken.unlink(missing_ok=True)

    # Then the verdict is REJECTED with exit code 1, not a pilot failure
    assert "REJECTED" in out.getvalue()
    assert code == 1
