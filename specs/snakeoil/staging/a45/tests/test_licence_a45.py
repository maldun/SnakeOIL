"""A-45: the licence of the files (REQ-REP-005)."""

import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
LINE = "SPDX-License-Identifier: MPL-2.0"
MARKED = (".py", ".pyoil", ".toml", ".java", ".el")
FOLDERS = ("src", "examples", "tools")
HEAD_LINES = 3


def _marked_files() -> list[Path]:
    """Every file of the three folders that can carry the line, without caches."""
    return sorted(
        path
        for folder in FOLDERS
        for path in (ROOT / folder).rglob("*")
        if path.is_file() and path.suffix in MARKED and "__pycache__" not in path.parts
    )


def _without_line(files: list[Path]) -> list[str]:
    """Names of the files that have no identifier line in their first lines."""
    return [
        str(path.relative_to(ROOT) if path.is_relative_to(ROOT) else path)
        for path in files
        if LINE
        not in "\n".join(path.read_text(encoding="utf-8").splitlines()[:HEAD_LINES])
    ]


@pytest.mark.req("REQ-REP-005")
def test_tc_rep_005_every_source_file_carries_the_identifier() -> None:
    """TC-REP-005: each source, example and tool file names the licence.

    Example: `src/snakeoil/model.py` begins with `# SPDX-License-Identifier: MPL-2.0`.
    """
    # Given the files of src, examples and tools / When the first lines are read
    files = _marked_files()

    # Then none is without the identifier line
    assert len(files) >= 60, "the scan found too few files"
    assert _without_line(files) == []


@pytest.mark.req("REQ-REP-005")
def test_tc_rep_005_the_scan_reports_a_file_without_the_line(tmp_path: Path) -> None:
    """TC-REP-005: the scan can fail.

    Example: a file with `LGPL-3.0-or-later` is reported.
    """
    # Given one file with the line, one with another licence, one without any
    good = tmp_path / "good.py"
    good.write_text(f"# {LINE}\nx = 1\n", encoding="utf-8")
    other = tmp_path / "other.py"
    other.write_text(
        "# SPDX-License-Identifier: LGPL-3.0-or-later\nx = 1\n", encoding="utf-8"
    )
    none = tmp_path / "none.py"
    none.write_text("x = 1\n", encoding="utf-8")

    # When they are scanned
    reported = _without_line([good, other, none])

    # Then the two without the line are reported, and only they
    assert reported == [str(other), str(none)]


@pytest.mark.req("REQ-REP-005")
def test_tc_rep_005_the_licence_text_and_the_project_name_it() -> None:
    """TC-REP-005: `LICENSE` holds MPL-2.0, `pyproject.toml` and the README name it.

    Example: `LICENSE` starts with `Mozilla Public License Version 2.0`.
    """
    # Given the licence file, the project file and the README / When they are read
    text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    # Then the text is the MPL-2.0 text and no other licence file is left
    assert text.splitlines()[0] == "Mozilla Public License Version 2.0"
    assert "Exhibit A - Source Code Form License Notice" in text
    assert not (ROOT / "COPYING").exists()
    assert not (ROOT / "COPYING.LESSER").exists()
    # And the project and the README name the same licence
    assert project["project"]["license"] == "MPL-2.0"
    assert "Mozilla Public License, version 2.0" in readme
    assert "LGPL" not in readme
