# SPDX-License-Identifier: MPL-2.0
"""Running the pilot implementation in the development container (REQ-CHK-001).

The pilot is the self-contained kernel jar of the pinned release (no Maven
needed, round 03). A small Java program, tools/Check.java, calls it. Both run
inside the `snakeoil-dev` image, which holds the JDK.
"""

import shutil
import subprocess
import tempfile
import zipfile
from collections.abc import Sequence
from pathlib import Path
from typing import Protocol

from snakeoil.refcheck.checksum import verify_sha256
from snakeoil.refcheck.constants import CONTAINER_OPTIONS, IMAGE, KERNEL_URL
from snakeoil.refcheck.errors import DownloadError, PilotUnavailable
from snakeoil.refcheck.fetch import Downloader, UrlDownloader
from snakeoil.refcheck.pins import read_pins


class PilotRunner(Protocol):
    """Runs the pilot of the given release on one file; returns its transcript."""

    def run(self, path: Path, tag: str) -> str:
        """Return the pilot's output for the file."""
        ...


def _mount(host: Path, target: str, read_only: bool, label: str) -> str:
    """The `-v` value of one mount: `host:target`, with `ro` and the SELinux label."""
    options = ",".join(o for o in ("ro" if read_only else "", label) if o)
    return f"{host}:{target}" + (f":{options}" if options else "")


class ContainerRunner:
    """Runs the pilot in the development container."""

    def __init__(self, root: Path, downloader: Downloader | None = None) -> None:
        self.root = root
        self.downloader = downloader or UrlDownloader()

    def run(self, path: Path, tag: str) -> str:
        return self.run_set([path], tag)

    def run_set(self, paths: Sequence[Path], tag: str) -> str:
        """Run the pilot on several files in one session, in the given order."""
        engine = shutil.which("podman") or shutil.which("docker")
        if engine is None:
            raise PilotUnavailable("no container engine found")
        pilot = self._ensure_pilot(tag)
        jar = next((pilot / "sysml").glob("*-all.jar"), None)
        if jar is None:
            raise PilotUnavailable(f"no pilot jar found in {pilot}")
        self._ensure_checker(engine, pilot, jar)
        return self._run_checker(engine, paths, pilot, jar)

    def _ensure_pilot(self, tag: str) -> Path:
        """Download and unpack the pinned pilot kernel once (cached)."""
        pilot = self.root / "third_party" / "pilot" / tag
        if (pilot / "sysml").is_dir():
            return pilot
        pins = read_pins(self.root)
        archive_name = pins.kernel_zip
        if not archive_name:
            raise PilotUnavailable("kernel_zip is missing in tools/pins.toml")
        with tempfile.TemporaryDirectory() as scratch:
            archive = Path(scratch) / archive_name
            try:
                url = KERNEL_URL.format(tag=tag, zip=archive_name)
                self.downloader.download(url, archive)
                verify_sha256(archive, pins.kernel_sha256, "the pilot archive")
            except DownloadError as problem:
                raise PilotUnavailable(f"pilot download failed: {problem}") from problem
            pilot.mkdir(parents=True, exist_ok=True)
            with zipfile.ZipFile(archive) as bundle:
                bundle.extractall(pilot)
        return pilot

    def _container(
        self, engine: str, mounts: list[tuple[Path, str, bool]], *args: str
    ) -> str:
        """Run a command in the image; mounts are (host folder, container path, read-only).

        Only the given folders are mounted, with the shared SELinux label `z`.
        The private label `Z` relabels a folder for one container; overlapping
        runs then broke each other (verification findings of slices 1 and 2).
        """
        label = "z" if Path(engine).name == "podman" else ""
        command = [engine, "run", "--rm", *CONTAINER_OPTIONS]
        for host, target, read_only in mounts:
            command += ["-v", _mount(host, target, read_only, label)]
        done = subprocess.run(  # noqa: S603 - the engine and the arguments are ours
            [*command, IMAGE, *args], check=False, capture_output=True, text=True
        )
        if done.returncode != 0 and not done.stdout.strip():
            tail = done.stderr.strip().splitlines()[-1:] or ["no output"]
            raise PilotUnavailable(f"container command failed: {tail[0]}")
        return done.stdout + done.stderr

    def _ensure_checker(self, engine: str, pilot: Path, jar: Path) -> Path:
        """Compile tools/Check.java once per pilot release."""
        classes = pilot / "classes"
        if (classes / "Check.class").exists():
            return classes
        mounts = [(pilot, "/pilot", False), (self.root / "tools", "/tools", True)]
        self._container(
            engine,
            mounts,
            "javac",
            "-cp",
            f"/pilot/sysml/{jar.name}",
            "-d",
            "/pilot/classes",
            "/tools/Check.java",
        )
        if not (classes / "Check.class").exists():
            raise PilotUnavailable("could not compile tools/Check.java")
        return classes

    def _run_checker(
        self, engine: str, paths: Sequence[Path], pilot: Path, jar: Path
    ) -> str:
        """Run the checker on copies of the files, mounted read-only at /input.

        The copies live in a fresh temporary folder, so no folder of the user is
        mounted or relabeled.
        """
        classpath = f"/pilot/classes:/pilot/sysml/{jar.name}"
        with tempfile.TemporaryDirectory() as scratch:
            for path in paths:
                shutil.copy(path, Path(scratch) / path.name)
            mounts = [(pilot, "/pilot", True), (Path(scratch), "/input", True)]
            return self._container(
                engine,
                mounts,
                "java",
                "-cp",
                classpath,
                "Check",
                "/pilot/sysml/sysml.library",
                *(f"/input/{path.name}" for path in paths),
            )
