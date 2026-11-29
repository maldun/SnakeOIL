"""Stand-in of IF-004: a problem sink that keeps problems in reporting order.

Does: collects problems, refuses unknown kinds, formats a problem.
Does not: know reserved names (check_name never records anything).
"""

from snakeoil.diagnostics import Problem


class FakeDiagnostics:
    """Minimal sink with the interface of the Diagnostics."""

    def __init__(self) -> None:
        self._problems: list[Problem] = []

    def report(self, problem: Problem) -> None:
        if problem.kind not in ("error", "warning"):
            raise ValueError(problem.kind)
        self._problems.append(problem)

    @property
    def problems(self) -> list[Problem]:
        return list(self._problems)

    @property
    def has_errors(self) -> bool:
        return any(p.kind == "error" for p in self._problems)

    def format(self, problem: Problem) -> str:
        where = f"{problem.file}:{problem.line}:{problem.column}"
        return f"{where}: {problem.kind}: {problem.message} [{problem.name}]"

    def check_name(self, name: str, file: str, line: int, column: int) -> None:
        return None
