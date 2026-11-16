"""Problems with place and name (IF-004). Stub: real code comes with task T-08."""

from dataclasses import dataclass

RESERVED_NAMES: frozenset[str] = frozenset()


@dataclass(frozen=True)
class Problem:
    """One problem found in a model."""

    file: str
    line: int
    column: int
    name: str
    kind: str
    message: str


class Diagnostics:
    """Collects problems in reporting order."""

    def report(self, problem: Problem) -> None:
        """Record a problem (stub: does nothing)."""

    @property
    def problems(self) -> list[Problem]:
        """The problems in reporting order (stub: always empty)."""
        return []

    @property
    def has_errors(self) -> bool:
        """True if a problem of kind error exists (stub: always False)."""
        return False

    def format(self, problem: Problem) -> str:
        """The problem as `file:line:column: kind: message [name]` (stub)."""
        return ""

    def check_name(self, name: str, file: str, line: int, column: int) -> None:
        """Warn if the name is reserved (stub: does nothing)."""
