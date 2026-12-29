# SPDX-License-Identifier: MPL-2.0
"""Names in the SysML text: as written, quoting, the first-letter rule (A-57, SWR-013)."""

from snakeoil.support.constants import PLAIN_NAME, ROOT, SYSML_KEYWORDS


def derived(name: str) -> str:
    """The subject reference of a state machine: `SnakeGame` gives `_SnakeGame` (A-58).

    The only name the writer derives. A reference named like its type is rejected by the
    pilot; the prefix keeps the mapping one-to-one.
    """
    return "_" + name


def written(name: str) -> str:
    """A name as it is written in the model (A-57)."""
    return name


def quote(name: str) -> str:
    """The name as SysML text: in single quotes if it is no plain name."""
    if name in SYSML_KEYWORDS or not PLAIN_NAME.fullmatch(name):
        escaped = name.replace("\\", "\\\\").replace("'", "\\'")
        return f"'{escaped}'"
    return name


def qualified(name: str) -> str:
    """A name with `::` in it (`package::Class`, `Class::member`) as SysML text.

    A leading `$` is the root of the namespace and stays as it is (A-99).
    """
    return "::".join(part if part == ROOT else quote(part) for part in name.split("::"))


def spelled_with_class(replaces: list[str], generals: list[str]) -> bool:
    """The member is written `:>> A::x`, not `:>> x` (REQ-SWR-072).

    So if it replaces two or more, or one that is no direct general type.
    """
    return len(replaces) > 1 or (len(replaces) == 1 and replaces[0] not in generals)


def literal(value: float | str | bool) -> str:
    """A default value as a SysML literal."""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, str):
        escaped = value.replace("\\", "\\\\").replace('"', '\\"')
        return f'"{escaped}"'
    return repr(value)
