"""Fake pilot runner and downloader (TR-CHK-001, TR-CHK-003)."""

import io
import tarfile
from pathlib import Path

from snakeoil.refcheck.errors import DownloadError, PilotUnavailable

TRANSCRIPTS = Path(__file__).parent / "pilot_transcripts"


def transcript(name: str) -> str:
    """Return a recorded transcript of the real pilot."""
    return (TRANSCRIPTS / name).read_text()


class FakeRunner:
    """Pilot runner that returns a recorded transcript and records calls."""

    def __init__(self, *outputs: str, fail: bool = False) -> None:
        self.outputs = list(outputs)
        self.fail = fail
        self.calls: list[tuple[Path, str]] = []

    def run(self, path: Path, tag: str) -> str:
        self.calls.append((Path(path), tag))
        if self.fail:
            raise PilotUnavailable("pilot could not be started")
        index = min(len(self.calls) - 1, len(self.outputs) - 1)
        return self.outputs[index]


def example_archive(tag: str) -> bytes:
    """A small archive laid out like a GitHub release archive."""
    top = f"SysML-v2-Release-{tag}"
    name = f"{top}/sysml/src/examples/Flashlight Example/Flashlight Example.sysml"
    data = b"package 'Flashlight Example' {}\n"
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w:gz") as archive:
        info = tarfile.TarInfo(name)
        info.size = len(data)
        archive.addfile(info, io.BytesIO(data))
    return buffer.getvalue()


class FakeDownloader:
    """Downloader that writes a small archive or fails; never uses the network."""

    def __init__(self, tag: str = "T1", fail: bool = False) -> None:
        self.tag = tag
        self.fail = fail
        self.urls: list[str] = []

    def download(self, url: str, dest: Path) -> None:
        self.urls.append(url)
        if self.fail:
            raise DownloadError("download failed")
        dest.write_bytes(example_archive(self.tag))
