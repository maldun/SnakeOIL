# SPDX-License-Identifier: LGPL-3.0-or-later
"""Finding F-1 of verification-report-a24-a25.md: a skipped large check is no proof."""

import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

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


def test_the_message_says_skipped_or_xfailed_and_gives_the_reason(
    tmp_path: Path,
) -> None:
    """Example: a strict xfail (a deferral) counts too, and the reason is printed."""
    # Given a skipped check and a strict xfail
    body = (
        "import pytest\n\n"
        "@pytest.mark.skip(reason='no engine')\ndef test_b():\n    pass\n\n"
        "@pytest.mark.xfail(strict=True, reason='deferred')\ndef test_c():\n    assert False\n"
    )

    # When the wrapper runs it
    result = _run(tmp_path, body)

    # Then it fails, counts both, and names both reasons
    output = result.stdout + result.stderr
    assert result.returncode == 1
    assert "2 skipped or xfailed" in output
    assert "no engine" in output
    assert "deferred" in output


def test_a_caller_junit_file_is_kept(tmp_path: Path) -> None:
    """Example: `--junitxml=<path>` of the caller is written there, not replaced."""
    # Given a caller that asks for its own junit file
    (tmp_path / "test_x.py").write_text("def test_a():\n    pass\n")
    mine = tmp_path / "mine.xml"

    # When the wrapper runs it
    result = subprocess.run(
        [
            sys.executable,
            str(TOOL),
            str(tmp_path / "test_x.py"),
            "-q",
            "-p",
            "no:cacheprovider",
            f"--junitxml={mine}",
        ],
        capture_output=True,
        text=True,
        check=False,
    )

    # Then the file exists and the run is green
    assert result.returncode == 0
    assert mine.exists()


def test_a_collection_error_fails(tmp_path: Path) -> None:
    """Example: a file that does not import gives a non-zero exit."""
    # Given a file with a syntax error
    # When the wrapper runs it
    result = _run(tmp_path, "def test_a(:\n")

    # Then the exit code is not zero
    assert result.returncode != 0


def test_no_collected_check_keeps_exit_code_five(tmp_path: Path) -> None:
    """Example: a directory without checks gives pytest's exit code 5 (nothing proved)."""
    # Given an empty test file
    # When the wrapper runs it
    result = _run(tmp_path, "x = 1\n")

    # Then the exit code is 5
    assert result.returncode == 5


def test_a_skip_beside_a_collection_error_keeps_the_exit_code(tmp_path: Path) -> None:
    """Example: pytest's exit code 2 is not turned into 1 because something was skipped."""
    # Given a module skipped as a whole and a file that does not import
    (tmp_path / "test_skipped.py").write_text(
        "import pytest\n\npytest.skip('no engine', allow_module_level=True)\n"
    )

    # When the wrapper runs both
    result = _run(tmp_path, "def test_a(:\n")

    # Then the exit code of pytest is kept
    assert result.returncode == 2


@pytest.mark.parametrize(
    "option",
    [["--junitxml", "{}"], ["--junit-xml={}"], ["--junit-xml", "{}"]],
    ids=["two arguments", "dashed", "dashed two arguments"],
)
def test_every_spelling_of_the_caller_junit_file_is_kept(
    tmp_path: Path, option: list[str]
) -> None:
    """Example: `--junitxml mine.xml` is written, not replaced by the wrapper's own file."""
    # Given a passing check and a caller that asks for its own junit file
    (tmp_path / "test_x.py").write_text("def test_a():\n    pass\n")
    mine = tmp_path / "mine.xml"
    arguments = [part.format(mine) for part in option]

    # When the wrapper runs it
    result = subprocess.run(
        [sys.executable, str(TOOL), str(tmp_path / "test_x.py"), "-q", *arguments],
        capture_output=True,
        text=True,
        check=False,
    )

    # Then the file exists and the run is green
    assert result.returncode == 0
    assert mine.exists()


def test_a_junit_option_without_a_value_is_left_to_pytest(tmp_path: Path) -> None:
    """Given `--junitxml` as the last argument,
    When the junit file is chosen,
    Then ours is added and nothing raises.

    Example:
        --junitxml
    """
    # Given the tool as a module
    spec = importlib.util.spec_from_file_location("no_skips", TOOL)
    assert spec is not None and spec.loader is not None
    no_skips = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(no_skips)
    fallback = tmp_path / "ours.xml"
    # When the option has no value
    path, arguments = no_skips._junit_path(["--junitxml"], fallback)
    # Then ours is added
    assert path == fallback
    assert arguments == ["--junitxml", f"--junitxml={fallback}"]
