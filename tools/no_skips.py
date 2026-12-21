# SPDX-License-Identifier: MPL-2.0
"""Run pytest and fail when any check was skipped.

A large check that is skipped (no `third_party/`, no container engine) proves
nothing; a stage that must give evidence runs its checks through this wrapper
(TR-A24-003, finding F-1 of verification-report-a24-a25.md).
Usage: python tools/no_skips.py <pytest arguments>
"""

import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path


def _junit_path(arguments: list[str], fallback: Path) -> tuple[Path, list[str]]:
    """The junit file of the caller if it gave one, else ours (added to the arguments)."""
    for index, argument in enumerate(arguments):
        option, equals, value = argument.partition("=")
        if option not in ("--junitxml", "--junit-xml"):
            continue
        if equals:
            return Path(value), arguments
        if index + 1 < len(arguments):
            return Path(arguments[index + 1]), arguments
    return fallback, [*arguments, f"--junitxml={fallback}"]


def _reasons(report: Path) -> list[str]:
    reasons = []
    root = ET.parse(report).getroot()  # noqa: S314 - the report pytest has just written
    for case in root.iter("testcase"):
        for skipped in case.iter("skipped"):
            name = f"{case.get('classname', '')}::{case.get('name', '')}"
            reasons.append(f"  {name}: {skipped.get('message', '')}")
    return reasons


def main(arguments: list[str]) -> int:
    with tempfile.TemporaryDirectory() as folder:
        report, arguments = _junit_path(arguments, Path(folder) / "report.xml")
        code = subprocess.run(  # noqa: S603 - our own interpreter and pytest
            [sys.executable, "-m", "pytest", *arguments], check=False
        ).returncode
        reasons = _reasons(report) if report.exists() else []
    if code == 0 and reasons:
        print(
            f"no_skips: {len(reasons)} skipped or xfailed: a skipped check proves nothing",
            flush=True,
        )
        print("\n".join(reasons), flush=True)
        return 1
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
