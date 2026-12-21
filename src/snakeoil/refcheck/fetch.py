# SPDX-License-Identifier: MPL-2.0
"""Fetching the OMG example models (REQ-CHK-006, REQ-CHK-007, REQ-CHK-008).

The examples are EPL-2.0 and are never committed: they land in the untracked
folder `third_party/omg-examples/<tag>/`.
"""

import shutil
import tarfile
import tempfile
import urllib.error
import urllib.request
import zlib
from pathlib import Path
from typing import Protocol, TextIO

from snakeoil.refcheck.checksum import verify_sha256
from snakeoil.refcheck.constants import (
    DOWNLOAD_TIMEOUT_SECONDS,
    FETCH_FAILED,
    RELEASE_URL,
)
from snakeoil.refcheck.errors import DownloadError
from snakeoil.refcheck.pins import read_pins


class Downloader(Protocol):
    """Downloads one URL into a file."""

    def download(self, url: str, dest: Path) -> None:
        """Write the content of the URL to dest or raise DownloadError."""
        ...


class UrlDownloader:
    """Downloader over the network."""

    def download(self, url: str, dest: Path) -> None:
        try:
            with (
                urllib.request.urlopen(  # noqa: S310 - https URL from RELEASE_URL
                    url, timeout=DOWNLOAD_TIMEOUT_SECONDS
                ) as response,
                dest.open("wb") as target,
            ):
                shutil.copyfileobj(response, target)
        except (urllib.error.URLError, OSError) as problem:
            raise DownloadError(str(problem)) from problem


def extract_without_top_folder(archive: Path, target: Path) -> None:
    """Extract a release archive into target, dropping its top-level folder."""
    with tarfile.open(archive) as tar:
        for member in tar.getmembers():
            parts = Path(member.name).parts[1:]
            if not parts:
                continue
            member.name = str(Path(*parts))
            tar.extract(member, target, filter="data")


def fetch_examples(root: Path, downloader: Downloader, out: TextIO) -> int:
    """Download the examples of the pinned release; return the exit code."""
    pins = read_pins(root)
    tag = pins.examples_tag
    target = root / "third_party" / "omg-examples" / tag
    with tempfile.TemporaryDirectory() as scratch:
        archive = Path(scratch) / "release.tar.gz"
        try:
            downloader.download(RELEASE_URL.format(tag=tag), archive)
            verify_sha256(
                archive, pins.examples_sha256, "the examples archive", decompress=True
            )
        except DownloadError as problem:
            print(f"fetch failed, existing files unchanged: {problem}", file=out)
            return FETCH_FAILED
        # Unpack into a staging folder first; the target is touched only after
        # the whole archive was read, so a broken archive changes nothing.
        staging = Path(scratch) / "unpacked"
        try:
            extract_without_top_folder(archive, staging)
            shutil.copytree(staging, target, dirs_exist_ok=True)
        except (tarfile.TarError, OSError, EOFError, zlib.error) as problem:
            print(
                f"fetch failed, the archive could not be unpacked: {problem}", file=out
            )
            return FETCH_FAILED
    print(f"fetched release {tag} into {target}", file=out)
    return 0
