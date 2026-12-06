# SPDX-License-Identifier: LGPL-3.0-or-later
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


def main(arguments: list[str]) -> int:
    with tempfile.TemporaryDirectory() as folder:
        report = Path(folder) / "report.xml"
        code = subprocess.run(
            [sys.executable, "-m", "pytest", *arguments, f"--junitxml={report}"],
            check=False,
        ).returncode
        skipped = (
            sum(1 for _ in ET.parse(report).getroot().iter("skipped"))
            if report.exists()
            else 0
        )
    if code == 0 and skipped:
        print(
            f"no_skips: {skipped} skipped: a skipped check proves nothing", flush=True
        )
        return 1
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
