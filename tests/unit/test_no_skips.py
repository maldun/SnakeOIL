# SPDX-License-Identifier: LGPL-3.0-or-later
"""Finding F-1 of verification-report-a24-a25.md: a skipped large check is no proof."""

import subprocess
import sys
from pathlib import Path

TOOL = Path(__file__).resolve().parents[2] / "tools" / "no_skips.py"


def _run(tmp_path: Path, body: str) -> subprocess.CompletedProcess[str]:
    (tmp_path / "test_x.py").write_text(body)
    return subprocess.run(
        [sys.executable, str(TOOL), str(tmp_path), "-q", "-p", "no:cacheprovider"],
        capture_output=True,
        text=True,
        check=False,
    )


def test_a_skipped_check_fails_the_step(tmp_path: Path) -> None:
    """Example: one `skip` among passing checks gives a non-zero exit and names the count."""
    # Given a test directory with one passing and one skipped check
    body = (
        "import pytest\n\ndef test_a():\n    pass\n\n"
        "@pytest.mark.skip(reason='no engine')\ndef test_b():\n    pass\n"
    )

    # When the wrapper runs it
    result = _run(tmp_path, body)

    # Then it fails and says why
    assert result.returncode == 1
    assert "1 skipped" in result.stdout + result.stderr


def test_all_checks_passing_gives_zero(tmp_path: Path) -> None:
    """Example: a directory with one passing check gives exit 0."""
    # Given a test directory with passing checks only
    # When the wrapper runs it
    result = _run(tmp_path, "def test_a():\n    pass\n")

    # Then it succeeds
    assert result.returncode == 0


def test_a_failing_check_keeps_its_exit_code(tmp_path: Path) -> None:
    """Example: a failing check gives pytest's non-zero exit."""
    # Given a failing check
    # When the wrapper runs it
    result = _run(tmp_path, "def test_a():\n    assert False\n")

    # Then the exit code is not zero
    assert result.returncode != 0
