"""Running the pilot implementation (real runner follows with task T-06)."""

from pathlib import Path
from typing import Protocol

from snakeoil.refcheck.errors import PilotUnavailable


class PilotRunner(Protocol):
    """Runs the pilot of the given release on one file; returns its transcript."""

    def run(self, path: Path, tag: str) -> str:
        """Return the pilot's output for the file."""
        ...


class ContainerRunner:
    """Runs the pilot in the development container (not yet implemented)."""

    def run(self, path: Path, tag: str) -> str:
        raise PilotUnavailable("the real pilot runner is not implemented yet")
