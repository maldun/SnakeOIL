# SPDX-License-Identifier: MPL-2.0
"""The box in which the code of a model runs (NFR-13): the operating system separates.

The box has an own file system with what Python needs and the folder of the model, both
read-only, no network, no terminal and nothing of the environment. Without a box the
model does not run. What the code does reaches this process only as text: what it
prints, which is shown without control characters, and the result, which is checked.
"""

import codecs
import json
import os
import select
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path
from typing import TextIO

import snakeoil
from snakeoil.overlay.constants import (
    BOX_ENVIRONMENT,
    BOX_OPTIONS,
    BOX_PYTHON,
    BREAKPOINT,
    CHILD_MODULE,
    CHUNK,
    CODE_PLACE,
    MODEL_PLACE,
    NO_BREAKPOINT,
    QUIET,
    SEEDED,
    SEPARATOR,
    STRICT,
)
from snakeoil.overlay.options import Options


def command(folder: Path, bwrap: str, breakpoints: str = NO_BREAKPOINT) -> list[str]:
    """The command that makes the box and starts the Python of the box in it."""
    python = os.path.realpath(sys.executable)
    binds = [python, "/usr/lib", "/usr/lib64"]
    if sys.base_prefix != "/usr":
        binds.append(sys.base_prefix)
    code = str(Path(snakeoil.__file__).parent)
    words = [bwrap, *BOX_OPTIONS]
    for place in binds:
        words += ["--ro-bind-try", place, place]
    words += ["--symlink", "usr/lib", "/lib", "--symlink", "usr/lib64", "/lib64"]
    words += ["--dev", "/dev", "--ro-bind", code, f"{CODE_PLACE}/snakeoil"]
    words += ["--ro-bind", str(folder), MODEL_PLACE]
    words += ["--remount-ro", "/dev", "--remount-ro", "/", "--chdir", MODEL_PLACE]
    for name, value in (*BOX_ENVIRONMENT, ("PYTHONBREAKPOINT", breakpoints)):
        words += ["--setenv", name, value]
    return [*words, python, *BOX_PYTHON]


def separator() -> str | None:
    """The program that makes the box; None where there is none to rely on."""
    return shutil.which(SEPARATOR) if sys.platform == "linux" else None


class _Shown:
    """Passes on what the box prints: no control characters, the real folder."""

    def __init__(self, out: TextIO, folder: Path) -> None:
        self.out, self.folder = out, f"{folder}{os.sep}"
        self.decoder = codecs.getincrementaldecoder("utf-8")("replace")
        self.held = ""

    def add(self, data: bytes) -> None:
        text = self.held + "".join(
            c if c in "\n\t" or unicodedata.category(c)[0] != "C" else "?"
            for c in self.decoder.decode(data, final=not data)
        )
        text = text.replace(f"{MODEL_PLACE}{os.sep}", self.folder)
        start = text.rfind("/")
        cut = start >= 0 and data and f"{MODEL_PLACE}{os.sep}".startswith(text[start:])
        self.held = text[start:] if cut else ""
        self.out.write(text[: len(text) - len(self.held)])
        self.out.flush()


class _Relay:
    """Moves what goes into and comes out of the box until it has ended."""

    def __init__(
        self,
        process: subprocess.Popen[bytes],
        result: int,
        shown: _Shown,
        stdin: int | None,
    ) -> None:
        assert process.stdout
        self.process, self.shown, self.stdin = process, shown, stdin
        self.result = bytearray()
        self.readers = [process.stdout.fileno(), result]
        self.output = self.readers[0]
        self.typed = b""

    def run(self) -> bytes:
        while self.readers:
            self.step()
        return bytes(self.result)

    def step(self) -> None:
        listen = [*self.readers]
        if self.stdin is not None and not self.typed:
            listen.append(self.stdin)
        assert self.process.stdin
        feed = [self.process.stdin.fileno()] if self.typed else []
        ready, writable, _ = select.select(listen, feed, [])
        for number in ready:
            self.receive(number)
        if writable:
            self.send()

    def receive(self, number: int) -> None:
        data = os.read(number, CHUNK)
        if number == self.stdin:
            self.typed = data
            if not data:
                self.end_input()
            return
        if number == self.output:
            self.shown.add(data)
        else:
            self.result += data
        if not data:
            self.readers.remove(number)

    def send(self) -> None:
        assert self.process.stdin
        try:
            sent = os.write(self.process.stdin.fileno(), self.typed[: select.PIPE_BUF])
            self.typed = self.typed[sent:]
        except OSError:
            self.typed = b""
            self.end_input()

    def end_input(self) -> None:
        self.stdin = None
        if self.process.stdin:
            self.process.stdin.close()


def _rules(options: Options) -> str:
    words = [STRICT] if options.strict else []
    if options.seed is not None:
        words.append(SEEDED)
    return ",".join(words)


def run(
    bwrap: str, options: Options, mode: str, seed: int, out: TextIO, stdin: int | None
) -> dict[str, object] | None:
    """Run the model in a box; what it gave back, or None if it gave nothing usable."""
    read_end, write_end = os.pipe()
    path = options.model
    model = f"{MODEL_PLACE}/{path.name}"
    breakpoints = NO_BREAKPOINT if mode == QUIET else BREAKPOINT
    words = command(path.parent, bwrap, breakpoints)
    words += ["-m", CHILD_MODULE, str(write_end), mode, str(seed), _rules(options)]
    words.append(model)
    try:
        with subprocess.Popen(  # noqa: S603 - bwrap, our arguments, no shell (maldun)
            words,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            pass_fds=(write_end,),
        ) as process:
            os.close(write_end)
            write_end = -1
            relay = _Relay(process, read_end, _Shown(out, path.parent), stdin)
            if stdin is None:
                relay.end_input()
            try:
                data = relay.run()
            finally:
                process.kill()
        result = json.loads(data)
    except ValueError:
        return None
    finally:
        os.close(read_end)
        if write_end >= 0:
            os.close(write_end)
    return result if isinstance(result, dict) else None
