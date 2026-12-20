"""A-52: downloads are checked against the SHA-256 of the pin file (N-5, stage 1, offline).

REQ-CHK-013 (the pilot archive) and REQ-CHK-014 (the examples archive).
"""

import gzip
import hashlib
import io
import zipfile
from pathlib import Path

import pytest

from snakeoil.refcheck.errors import PilotUnavailable
from snakeoil.refcheck.fetch import fetch_examples
from snakeoil.refcheck.pins import read_pins
from snakeoil.refcheck.runner import ContainerRunner
from tests.helpers.fake_pilot import example_archive

ROOT = Path(__file__).resolve().parents[3]
HEX = set("0123456789abcdef")


class BytesDownloader:
    """Downloader that writes the given bytes; never uses the network."""

    def __init__(self, data: bytes) -> None:
        self.data = data

    def download(self, url: str, dest: Path) -> None:
        dest.write_bytes(self.data)


def pilot_zip() -> bytes:
    """A small archive with the folder the runner looks for."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as bundle:
        bundle.writestr("sysml/pilot-all.jar", b"jar")
    return buffer.getvalue()


def project(tmp_path: Path, extra: str) -> Path:
    """A project folder with a pin file of tag T1 and the given extra lines."""
    root = tmp_path / "proj"
    (root / "tools").mkdir(parents=True)
    (root / "tools" / "pins.toml").write_text(
        'pilot_tag = "T1"\nexamples_tag = "T1"\nkernel_zip = "k.zip"\n' + extra
    )
    return root


def is_sha256(value: str) -> bool:
    return len(value) == 64 and set(value) <= HEX


@pytest.mark.req("REQ-CHK-013")
def test_tc_chk_013_a_pilot_archive_with_another_hash_is_refused(
    tmp_path: Path,
) -> None:
    """TC-CHK-013: the pilot zip must have the pinned SHA-256, else nothing is unpacked.

    Example: pin = sha256 of zip A, download = zip B: PilotUnavailable, no sysml folder.
    """
    # Given a pin with the hash of one archive and two possible downloads
    good = pilot_zip()
    pin = f'kernel_sha256 = "{hashlib.sha256(good).hexdigest()}"\n'
    wrong = good + b"x"

    # When the pilot is prepared from the wrong archive
    refused = project(tmp_path / "a", pin)
    with pytest.raises(PilotUnavailable) as caught:
        ContainerRunner(refused, BytesDownloader(wrong))._ensure_pilot("T1")

    # Then it is refused with both hashes in the message and nothing is unpacked
    assert hashlib.sha256(wrong).hexdigest() in str(caught.value)
    assert hashlib.sha256(good).hexdigest() in str(caught.value)
    assert not (refused / "third_party" / "pilot" / "T1").exists()
    # And the right archive is unpacked
    accepted = project(tmp_path / "b", pin)
    folder = ContainerRunner(accepted, BytesDownloader(good))._ensure_pilot("T1")
    assert (folder / "sysml" / "pilot-all.jar").exists()
    # And the committed pin file carries a SHA-256 for the pilot archive
    assert is_sha256(read_pins(ROOT).kernel_sha256)


@pytest.mark.req("REQ-CHK-014")
def test_tc_chk_014_an_examples_archive_with_another_hash_is_refused(
    tmp_path: Path,
) -> None:
    """TC-CHK-014: the examples tar must have the pinned SHA-256, whatever its compression.

    Example: pin = sha256 of the tar; level 1 and level 9 give the same result.
    """
    # Given the tar of an example release and two compressions of it
    packed = example_archive("T1")
    tar = gzip.decompress(packed)
    pin = f'examples_sha256 = "{hashlib.sha256(tar).hexdigest()}"\n'
    level_1 = gzip.compress(tar, compresslevel=1)
    level_9 = gzip.compress(tar, compresslevel=9)
    assert level_1 != level_9

    # When each is fetched with the pin
    results = []
    for number, data in enumerate((level_1, level_9)):
        root = project(tmp_path / f"ok{number}", pin)
        results.append(
            (fetch_examples(root, BytesDownloader(data), io.StringIO()), root)
        )

    # Then both are accepted and unpacked
    for code, root in results:
        assert code == 0
        assert (root / "third_party" / "omg-examples" / "T1").is_dir()
    # And another tar is refused with exit code 2, a message with both hashes, and no folder
    other = gzip.compress(tar + b"\0" * 512)
    root = project(tmp_path / "bad", pin)
    out = io.StringIO()
    assert fetch_examples(root, BytesDownloader(other), out) == 2
    assert hashlib.sha256(tar).hexdigest() in out.getvalue()
    assert not (root / "third_party" / "omg-examples").exists()
    # And the committed pin file carries a SHA-256 for the examples
    assert is_sha256(read_pins(ROOT).examples_sha256)
