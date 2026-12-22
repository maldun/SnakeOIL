# SPDX-License-Identifier: MPL-2.0
"""Says which rule the code of a model breaks, and where (NFR-13).

This check is made in Python, and Python code can get around it: it stops nothing that
matters. The box (`sandbox.py`) does the stopping. The check gives the message with the
place, and it is the only thing that stands against time and chance.
"""

import _random
import datetime
import os
import random  # noqa: F401 - loaded before the watch: it seeds itself when loaded
import sys
import time
from collections.abc import Generator
from contextlib import contextmanager
from types import FrameType

from snakeoil.overlay.constants import (
    CHANCE,
    CHANGES,
    CLOCK,
    CLOCKS,
    DELETES,
    FORBIDDEN_EVENTS,
    IMPORTING,
    LISTS,
    READ_PLACES,
    STRICT_EVENTS,
    SYSTEM,
    SYSTEM_CHANCE,
    TODAY,
)
from snakeoil.overlay.problems import ForbiddenError
from snakeoil.support.constants import LISTING

_WRITING = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC


def _within(path: str, places: tuple[str, ...]) -> bool:
    return any(path == p or path.startswith(p + os.sep) for p in places)


def _path(value: object) -> str | None:
    """The full path an event speaks of; None for an open file number."""
    if isinstance(value, int):
        return None
    if value is None:
        return os.getcwd()
    assert isinstance(value, str | bytes | os.PathLike)
    return os.path.realpath(os.fsdecode(value))


def _clock(owner: object, name: str) -> str | None:
    if owner is time and name in CLOCKS:
        return f"uses the time, time.{name}"
    if isinstance(owner, type) and issubclass(owner, datetime.date) and name in TODAY:
        return f"uses the time of day, {owner.__name__}.{name}"
    return None


def _time_or_chance(function: object) -> tuple[str, str] | None:
    """The kind and the words of a call of a built-in that touches rule 4."""
    owner = getattr(function, "__self__", None)
    name = getattr(function, "__name__", "")
    if isinstance(owner, _random.Random):
        return CHANCE, "uses chance"
    posix = getattr(function, "__module__", None) == "posix"
    if posix and name in SYSTEM_CHANCE:
        return SYSTEM, f"uses chance or time, os.{name}"
    clock = _clock(owner, name) or (posix and name in CLOCKS and f"uses os.{name}")
    return (CLOCK, clock) if clock else None


class Guard:
    """Watches the code of the model in one folder and notes what it reads there."""

    def __init__(
        self, folder: str, model: str, strict: bool = False, seeded: bool = False
    ) -> None:
        self.folder = folder
        self.strict, self.seeded = strict, seeded  # what the person asked for
        self.used: set[str] = set()  # the kinds of time and chance that were met
        self.inputs = dict.fromkeys([model])  # names below the folder, in order
        self.broken: list[ForbiddenError] = []
        self.active = False
        sys.addaudithook(self._audit)

    def _refuse(self, reason: str) -> None:
        """Note the broken rule at the line of the model, and raise it."""
        frame: FrameType | None = sys._getframe()
        place = (self.folder, 0)
        while frame:
            if _within(frame.f_code.co_filename, (self.folder,)):
                place = (frame.f_code.co_filename, frame.f_lineno)
                break
            frame = frame.f_back
        error = ForbiddenError(*place, f"the code of the model {reason}")
        self.broken.append(error)
        raise error

    def _read(self, path: str, listed: bool) -> None:
        if _within(path, (self.folder,)):
            if listed and path == self.folder:
                self.inputs[LISTING] = None
            elif os.path.isfile(path):
                self.inputs[os.path.relpath(path, self.folder)] = None
        elif not _within(path, READ_PLACES):
            self._refuse(
                f"reads '{path}': only the folder of the model may be read (rule 2)"
            )

    def _open(self, args: tuple[object, ...]) -> None:
        path = _path(args[0])
        if path is None:
            return
        flags = args[2] if isinstance(args[2], int) else 0
        if flags & _WRITING and path != os.devnull:
            self._refuse(f"writes '{path}': a model writes nothing (rule 2)")
        self._read(path, listed=False)

    def _files(self, event: str, args: tuple[object, ...]) -> None:
        if event == "open":
            self._open(args)
        elif event in LISTS:
            path = _path(args[0])
            if path is not None:
                self._read(path, listed=True)
        elif event in DELETES:
            self._refuse(f"deletes '{_path(args[0])}': a model writes nothing (rule 2)")
        elif event in CHANGES:
            self._refuse(f"changes files ({event} {args[0]!r}) (rule 2)")

    def _audit(self, event: str, args: tuple[object, ...]) -> None:
        if not self.active:
            return
        rules = (*FORBIDDEN_EVENTS, *(STRICT_EVENTS if self.strict else ()))
        for starts, reason in rules:
            if event.startswith(starts):
                self._refuse(reason)
        self._files(event, args)

    def _loading(self, frame: FrameType | None) -> bool:
        """The call is made by a library while it is loaded, not for the model:
        `logging` notes the time at which it started."""
        while frame and not _within(frame.f_code.co_filename, (self.folder,)):
            if frame.f_code.co_filename.startswith(IMPORTING):
                return True
            frame = frame.f_back
        return False

    def _profile(self, frame: FrameType, event: str, argument: object) -> None:
        if event != "c_call":
            return
        met = _time_or_chance(argument)
        if met and not self._loading(frame):
            self._met(*met)

    def _met(self, kind: str, words: str) -> None:
        """Note what was used; with --strict refuse it."""
        self.used.add(kind)
        if not self.strict or (kind == CHANCE and self.seeded):
            return
        hint = {
            CHANCE: "; --seed N allows it",
            CLOCK: ", refused by --strict",
        }.get(kind, ", --strict")
        self._refuse(f"{words} (rule 4{hint})")

    @contextmanager
    def watching(self) -> Generator[None]:
        """Watch; a broken rule that the model caught itself is raised at the end."""
        sys.setprofile(self._profile)
        self.active = True
        try:
            yield
        finally:
            self.active = False
            sys.setprofile(None)
            if self.broken:
                raise self.broken[0]
