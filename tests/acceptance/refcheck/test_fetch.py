"""Checks of `fetch` (N-5, stage 1, offline)."""

import io
from pathlib import Path

import pytest

from snakeoil.refcheck.cli import main
from tests.acceptance.refcheck.conftest import write_pins
from tests.helpers.fake_pilot import FakeDownloader

FLASHLIGHT = "sysml/src/examples/Flashlight Example/Flashlight Example.sysml"


def run_fetch(root: Path, downloader: FakeDownloader) -> tuple[int, str]:
    out = io.StringIO()
    code = main(["fetch"], downloader=downloader, root=root, stdout=out)
    return code, out.getvalue()


@pytest.mark.req("REQ-CHK-006")
def test_tc_chk_006_examples_land_in_the_third_party_folder(root: Path) -> None:
    """TC-CHK-006: the examples are downloaded under third_party/omg-examples.

    Example: third_party/omg-examples/T1/sysml/src/examples/... exists.
    """
    # Given a fake downloader with a small archive and an empty project
    downloader = FakeDownloader("T1")

    # When fetch is run
    code, _ = run_fetch(root, downloader)

    # Then the Flashlight file exists under the tag folder
    target = root / "third_party" / "omg-examples" / "T1" / FLASHLIGHT
    assert target.exists()
    # And the exit code is 0
    assert code == 0


@pytest.mark.req("REQ-CHK-007")
def test_tc_chk_007_url_contains_exactly_the_pinned_tag(root: Path) -> None:
    """TC-CHK-007: the download URL carries the pinned tag only.

    Example: examples_tag = "T2" gives a URL with T2 and not T1.
    """
    # Given a pin file with T1, then one with T2
    first, second = FakeDownloader("T1"), FakeDownloader("T2")

    # When fetch is run once for each
    write_pins(root, examples_tag="T1")
    run_fetch(root, first)
    write_pins(root, examples_tag="T2")
    run_fetch(root, second)

    # Then each URL contains its tag and not the other
    assert len(first.urls) == 1 and len(second.urls) == 1
    assert "T1" in first.urls[0] and "T2" not in first.urls[0]
    assert "T2" in second.urls[0] and "T1" not in second.urls[0]


@pytest.mark.req("REQ-CHK-008")
def test_tc_chk_008_failed_download_changes_nothing(root: Path) -> None:
    """TC-CHK-008: a failed download is reported and leaves files unchanged.

    Example: an existing example file stays byte-identical.
    """
    # Given an existing example file and a downloader that fails
    existing = root / "third_party" / "omg-examples" / "T1" / "keep.sysml"
    existing.parent.mkdir(parents=True)
    existing.write_bytes(b"package Keep {}\n")
    before = existing.read_bytes()

    # When fetch is run
    code, output = run_fetch(root, FakeDownloader("T1", fail=True))

    # Then the failure is reported
    assert "fail" in output.lower()
    # And the existing file is byte-identical
    assert existing.read_bytes() == before
    # And the exit code is 2
    assert code == 2
