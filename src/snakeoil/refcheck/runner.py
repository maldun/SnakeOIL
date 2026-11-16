"""Running the pilot implementation in the development container (REQ-CHK-001).

The pilot is the self-contained kernel jar of the pinned release (no Maven
needed, round 03). A small Java program, tools/Check.java, calls it. Both run
inside the `snakeoil-dev` image, which holds the JDK.
"""

import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path
from typing import Protocol

from snakeoil.refcheck.errors import DownloadError, PilotUnavailable
from snakeoil.refcheck.fetch import Downloader, UrlDownloader
from snakeoil.refcheck.pins import read_pins

IMAGE = "snakeoil-dev"
KERNEL_URL = (
    "https://github.com/Systems-Modeling/SysML-v2-Pilot-Implementation/"
    "releases/download/{tag}/{zip}"
)


class PilotRunner(Protocol):
    """Runs the pilot of the given release on one file; returns its transcript."""

    def run(self, path: Path, tag: str) -> str:
        """Return the pilot's output for the file."""
        ...


class ContainerRunner:
    """Runs the pilot in the development container."""

    def __init__(self, root: Path, downloader: Downloader | None = None) -> None:
        self.root = root
        self.downloader = downloader or UrlDownloader()

    def run(self, path: Path, tag: str) -> str:
        engine = shutil.which("podman") or shutil.which("docker")
        if engine is None:
            raise PilotUnavailable("no container engine found")
        pilot = self._ensure_pilot(tag)
        jar = next((pilot / "sysml").glob("*-all.jar"), None)
        if jar is None:
            raise PilotUnavailable(f"no pilot jar found in {pilot}")
        classes = self._ensure_checker(engine, pilot, jar)
        return self._run_checker(engine, path, pilot, jar, classes)

    def _ensure_pilot(self, tag: str) -> Path:
        """Download and unpack the pinned pilot kernel once (cached)."""
        pilot = self.root / "third_party" / "pilot" / tag
        if (pilot / "sysml").is_dir():
            return pilot
        archive_name = read_pins(self.root).kernel_zip
        if not archive_name:
            raise PilotUnavailable("kernel_zip is missing in tools/pins.toml")
        with tempfile.TemporaryDirectory() as scratch:
            archive = Path(scratch) / archive_name
            try:
                url = KERNEL_URL.format(tag=tag, zip=archive_name)
                self.downloader.download(url, archive)
            except DownloadError as problem:
                raise PilotUnavailable(f"pilot download failed: {problem}") from problem
            pilot.mkdir(parents=True, exist_ok=True)
            with zipfile.ZipFile(archive) as bundle:
                bundle.extractall(pilot)
        return pilot

    def _rel(self, path: Path) -> Path:
        """Path relative to the project folder (the container's /work)."""
        return path.relative_to(self.root)

    def _container(
        self, engine: str, *args: str, extra: list[str] | None = None
    ) -> str:
        """Run a command in the image on the project folder; return its output."""
        mount = f"{self.root}:/work" + (":Z" if Path(engine).name == "podman" else "")
        command = [engine, "run", "--rm", "-v", mount, "-w", "/work", *(extra or [])]
        done = subprocess.run(
            [*command, IMAGE, *args], check=False, capture_output=True, text=True
        )
        if done.returncode != 0 and not done.stdout.strip():
            tail = done.stderr.strip().splitlines()[-1:] or ["no output"]
            raise PilotUnavailable(f"container command failed: {tail[0]}")
        return done.stdout + done.stderr

    def _ensure_checker(self, engine: str, pilot: Path, jar: Path) -> Path:
        """Compile tools/Check.java once per pilot release."""
        classes = pilot / "classes"
        source = self.root / "tools" / "Check.java"
        if (classes / "Check.class").exists():
            return classes
        self._container(
            engine,
            "javac",
            "-cp",
            str(self._rel(jar)),
            "-d",
            str(self._rel(classes)),
            str(self._rel(source)),
        )
        if not (classes / "Check.class").exists():
            raise PilotUnavailable("could not compile tools/Check.java")
        return classes

    def _run_checker(
        self, engine: str, path: Path, pilot: Path, jar: Path, classes: Path
    ) -> str:
        """Run the checker on a copy of the file, mounted read-only at /input.

        The copy lives in a fresh temporary folder, so no folder of the user is
        mounted or relabeled (SELinux `:Z` is refused for /tmp itself).
        """
        suffix = ",Z" if Path(engine).name == "podman" else ""
        classpath = f"{self._rel(classes)}:{self._rel(jar)}"
        library = "/work/" + str(self._rel(pilot / "sysml" / "sysml.library"))
        with tempfile.TemporaryDirectory() as scratch:
            shutil.copy(path, Path(scratch) / path.name)
            return self._container(
                engine,
                "java",
                "-cp",
                classpath,
                "Check",
                library,
                f"/input/{path.name}",
                extra=["-v", f"{scratch}:/input:ro{suffix}"],
            )
