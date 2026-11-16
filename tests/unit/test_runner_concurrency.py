"""Overlapping pilot runs must not disturb each other (slice 1 finding F-7, slice 2 report).

Each real run used to relabel the whole project folder (SELinux `:Z`), so runs
that overlapped failed at random with Java errors.
"""

import io
import shutil
from concurrent.futures import ThreadPoolExecutor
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


def verdict(path: Path) -> str:
    out = io.StringIO()
    main(["check", str(path)], root=ROOT, stdout=out)
    return out.getvalue().splitlines()[0].split(": ", 1)[1]


@pytest.mark.req("REQ-CHK-001")
def test_overlapping_pilot_runs_give_the_right_verdicts(tmp_path: Path) -> None:
    """Eight overlapping real checks all give their own correct verdict.

    Example: four accepted and four rejected files, run at the same time.
    """
    # Given four good and four broken files
    good = ROOT / "tests" / "helpers" / "golden" / "thermostat_structure.sysml"
    files = []
    for index in range(4):
        bad = tmp_path / f"bad{index}.sysml"
        bad.write_text("package B { part p : Missing; }\n")
        files += [good, bad]

    # When all eight are checked at the same time
    with ThreadPoolExecutor(max_workers=8) as pool:
        verdicts = list(pool.map(verdict, files))

    # Then every file got its own right verdict
    assert verdicts == ["ACCEPTED", "REJECTED"] * 4
