# SPDX-License-Identifier: MPL-2.0
"""The limits of the translator, and the call `limits(...)` that sets them in a file.

The call is read from the syntax tree, never run (REQ-SYN-064). The module is not
called `limits`: that would hide the function `snakeoil.limits`.
"""

import ast
import sys
from collections.abc import Generator
from contextlib import contextmanager
from dataclasses import dataclass

from snakeoil.constants import HIGHEST_LIMIT, LOWEST_LIMITS
from snakeoil.limits_calls import settings_calls

_DEFINITIONS = (
    ast.ClassDef,
    ast.FunctionDef,
    ast.AsyncFunctionDef,
    ast.Assign,
    ast.AnnAssign,
)


@dataclass(frozen=True)
class Limits:
    """The limits of a call or of a file; None where it sets none."""

    max_parts: int | None = None
    recursion: int | None = None


class WrongLimits(Exception):
    """A call of `limits` that is not as REQ-SYN-064 says; the message is for the user."""

    def __init__(self, call: ast.Call, message: str) -> None:
        super().__init__(message)
        self.call, self.message = call, message


def allowed(name: str, value: int) -> bool:
    """The value can be the limit of this name: `max_parts` or `recursion`."""
    return LOWEST_LIMITS[name] <= value <= HIGHEST_LIMIT


@contextmanager
def recursion_limit_kept() -> Generator[None]:
    """Put the recursion limit of Python back after the block."""
    before = sys.getrecursionlimit()
    try:
        yield
    finally:
        sys.setrecursionlimit(before)


def _places(tree: ast.Module) -> dict[int, int]:
    """The calls above the first definition: id of the call -> index of its statement."""
    places = dict[int, int]()
    for index, statement in enumerate(tree.body):
        if isinstance(statement, _DEFINITIONS):
            break
        if isinstance(statement, ast.Expr):
            places[id(statement.value)] = index
    return places


def _number(keyword: ast.keyword) -> int | None:
    """The allowed plain whole number of one setting, else None."""
    value = keyword.value.value if isinstance(keyword.value, ast.Constant) else None
    name = keyword.arg or ""  # `**settings` has no name
    if name not in LOWEST_LIMITS or type(value) is not int:
        return None
    return value if allowed(name, value) else None


def _settings(call: ast.Call) -> Limits:
    names = [k.arg for k in call.keywords if k.arg]
    if len(names) > len(set(names)):
        # Python refuses this only when it compiles; the call is never run
        raise WrongLimits(call, "'limits' takes each setting once")
    numbers = {str(k.arg): _number(k) for k in call.keywords}
    if call.args or not numbers or None in numbers.values():
        lowest = LOWEST_LIMITS
        message = (
            f"'limits' takes max_parts=N (at least {lowest['max_parts']}) and "
            f"recursion=N (at least {lowest['recursion']}), each a plain whole number "
            f"up to {HIGHEST_LIMIT}"
        )
        raise WrongLimits(call, message)
    return Limits(**numbers)


def read_limits(tree: ast.Module) -> tuple[Limits, int | None]:
    """The limits of the file and the index of the statement that sets them.

    Raises WrongLimits at the first wrong call (REQ-DGN-030).
    """
    calls, places = settings_calls(tree), _places(tree)
    limits, index = Limits(), None
    for call in calls:
        if id(call) not in places:
            message = "'limits' must stand at the top level, above the first definition"
            raise WrongLimits(call, message)
        if index is not None:
            raise WrongLimits(call, "a second 'limits' in this file: one is allowed")
        limits, index = _settings(call), places[id(call)]
    return limits, index
