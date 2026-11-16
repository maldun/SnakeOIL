"""Regression tests for the error paths of the reference check CLI.

Found by the independent verification of slice 1 (findings F-1 and F-2):
bad usage must end with exit code 2 and a message, never with silence,
a traceback or the code 1 that means "rejected" (REQ-CHK-004).
"""

import io
from pathlib import Path

import pytest

from snakeoil.refcheck.cli import main
from tests.acceptance.refcheck.conftest import write_pins
from tests.helpers.fake_pilot import FakeDownloader, FakeRunner, transcript


def run(root: Path, *argv: str, **kwargs: object) -> tuple[int, str]:
    out = io.StringIO()
    code = main(list(argv), root=root, stdout=out, **kwargs)  # type: ignore[arg-type]
    return code, out.getvalue()


@pytest.fixture
def root(tmp_path: Path) -> Path:
    write_pins(tmp_path)
    return tmp_path


@pytest.mark.req("REQ-CHK-004")
@pytest.mark.parametrize(
    "argv",
    [(), ("check",), ("corpus",), ("nonsense",)],
    ids=["no command", "check without file", "corpus without list", "unknown command"],
)
def test_bad_usage_gives_message_and_code_2(root: Path, argv: tuple[str, ...]) -> None:
    """A call that cannot work says so and exits with 2.

    Example: `check` without a file used to print nothing and exit 0.
    """
    # Given a bad call and a runner that must not be used
    runner = FakeRunner(transcript("accepted_clean.txt"))

    # When it is run
    code, output = run(root, *argv, runner=runner)

    # Then the exit code is 2, a usage message is printed, the pilot was not run
    assert code == 2
    assert "usage" in output.lower()
    assert runner.calls == []


@pytest.mark.req("REQ-CHK-004")
def test_missing_corpus_list_is_reported(root: Path) -> None:
    """A list file that does not exist is named and ends with exit code 2.

    Example: `corpus /nope.txt`.
    """
    # Given no list file
    # When corpus is run on it
    code, output = run(root, "corpus", str(root / "nope.txt"), runner=FakeRunner())

    # Then the path is named and the exit code is 2
    assert "nope.txt" in output
    assert code == 2


@pytest.mark.req("REQ-CHK-004")
def test_unreadable_file_is_a_failure_not_a_crash(root: Path) -> None:
    """An operating system error while checking a file ends with exit code 2.

    Example: a file that cannot be copied for the pilot.
    """

    class Unreadable:
        def run(self, path: Path, tag: str) -> str:
            raise PermissionError(13, "Permission denied", str(path))

    # Given a file and a runner that fails with a permission error
    model = root / "a.sysml"
    model.write_text("package A {}\n")

    # When check is run
    code, output = run(root, "check", str(model), runner=Unreadable())

    # Then the failure is reported and the exit code is 2
    assert "Permission denied" in output
    assert code == 2


@pytest.mark.req("REQ-CHK-008")
def test_corrupt_archive_is_a_failure_not_a_crash(root: Path) -> None:
    """A downloaded archive that cannot be unpacked ends with exit code 2.

    Example: the download returns text instead of a tar file.
    """

    class Garbage(FakeDownloader):
        def download(self, url: str, dest: Path) -> None:
            dest.write_bytes(b"this is not a tar archive")

    # Given a downloader that delivers garbage
    # When fetch is run
    code, output = run(root, "fetch", downloader=Garbage())

    # Then the failure is reported and the exit code is 2
    assert "fail" in output.lower()
    assert code == 2


@pytest.mark.req("REQ-CHK-004")
def test_missing_pin_file_is_reported(tmp_path: Path) -> None:
    """A project without tools/pins.toml says so and ends with exit code 2.

    Example: `check a.sysml` in an empty folder.
    """
    # Given a folder without a pin file and a file to check
    model = tmp_path / "a.sysml"
    model.write_text("package A {}\n")

    # When check is run
    code, output = run(tmp_path, "check", str(model), runner=FakeRunner())

    # Then the missing pin file is named and the exit code is 2
    assert "pins.toml" in output
    assert code == 2


@pytest.mark.req("REQ-CHK-008")
def test_archive_that_breaks_halfway_leaves_the_target_unchanged(root: Path) -> None:
    """A truncated archive adds nothing to the target folder (finding F-3).

    Example: the first file unpacks fine, the second is cut off; the first file
    must not be left behind.
    """
    import io
    import tarfile

    # Given an existing example file and an archive cut off inside its second file
    existing = root / "third_party" / "omg-examples" / "T1" / "keep.sysml"
    existing.parent.mkdir(parents=True)
    existing.write_bytes(b"package Keep {}\n")
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w:gz") as archive:
        for name, data in (
            ("top/a.txt", b"first"),
            ("top/b.bin", bytes(range(256)) * 800),
        ):
            info = tarfile.TarInfo(name)
            info.size = len(data)
            archive.addfile(info, io.BytesIO(data))
    cut = buffer.getvalue()[: len(buffer.getvalue()) // 2]

    class Truncated(FakeDownloader):
        def download(self, url: str, dest: Path) -> None:
            dest.write_bytes(cut)

    # When fetch is run
    code, output = run(root, "fetch", downloader=Truncated())

    # Then the failure is reported and the exit code is 2
    assert "fail" in output.lower()
    assert code == 2
    # And nothing of the archive was written, the existing file is unchanged
    assert not (existing.parent / "a.txt").exists()
    assert existing.read_bytes() == b"package Keep {}\n"
