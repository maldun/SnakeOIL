# SPDX-License-Identifier: LGPL-3.0-or-later
"""Problems with place and name (N-4, IF-004, REQ-DIA-001 to REQ-DIA-007)."""

from dataclasses import dataclass

# Names the SysML libraries already use for inherited members. Found in round 03
# (`start` of StateAction, `self`); more are expected from later models (VAL-003).
RESERVED_NAMES: frozenset[str] = frozenset({"start", "self"})

KINDS = ("error", "warning")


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

    def __init__(self) -> None:
        self._problems: list[Problem] = []

    def report(self, problem: Problem) -> None:
        """Record a problem; only the kinds error and warning exist."""
        if problem.kind not in KINDS:
            raise ValueError(f"unknown problem kind: {problem.kind!r}")
        self._problems.append(problem)

    @property
    def problems(self) -> list[Problem]:
        """The problems in the order they were reported."""
        return list(self._problems)

    @property
    def has_errors(self) -> bool:
        """True if at least one problem has the kind error."""
        return any(p.kind == "error" for p in self._problems)

    def format(self, problem: Problem) -> str:
        """The problem as `file:line:column: kind: message [name]`."""
        place = f"{problem.file}:{problem.line}:{problem.column}"
        return f"{place}: {problem.kind}: {problem.message} [{problem.name}]"

    def check_name(self, name: str, file: str, line: int, column: int) -> None:
        """Warn if the name is one the SysML libraries already use."""
        if name in RESERVED_NAMES:
            message = f"the name '{name}' is already used by the SysML libraries"
            self.report(Problem(file, line, column, name, "warning", message))
