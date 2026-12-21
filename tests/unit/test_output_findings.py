# SPDX-License-Identifier: MPL-2.0
"""Findings N-1, N-3, N-4 and N-6 of verification-report-g-mvp-3-fixes.md and W-1 to W-4,
W-8 and W-9 of verification-report-g-mvp-3-fixes-2.md."""

import io
import os
import stat
import subprocess
import sys
import threading
from pathlib import Path

import pytest

from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_requirements, read_source
from snakeoil.support.source import module_name
from snakeoil.translate import main

SRC = Path(__file__).resolve().parents[2] / "src"
MODEL = "from snakeoil import Part\n\n\nclass Box(Part):\n    pass\n"
ASCII = {"LC_ALL": "C", "PYTHONUTF8": "0", "PYTHONCOERCECLOCALE": "0"}
LATIN = {"LC_ALL": "en_US.ISO-8859-1", "PYTHONUTF8": "0"}


def _has_latin_1() -> bool:
    probe = "import sys; print(sys.getfilesystemencoding())"
    done = subprocess.run(
        [sys.executable, "-c", probe],
        capture_output=True,
        text=True,
        check=False,
        env={**os.environ, **LATIN},
    )
    return done.stdout.strip() == "iso8859-1"


def _run(
    arguments: list[str], environment: dict[str, str], **options: object
) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        [sys.executable, "-m", "snakeoil", "translate", *arguments],
        stderr=subprocess.PIPE,
        check=False,
        env={**os.environ, **environment, "PYTHONPATH": str(SRC)},
        **options,  # type: ignore[call-overload]
    )


def _model(tmp_path: Path, name: str = "m.pyoil") -> Path:
    path = tmp_path / name
    path.write_text(MODEL, encoding="utf-8")
    return path


def _large_model(tmp_path: Path) -> Path:
    path = tmp_path / "m.pyoil"
    parts = "".join(f"class P{i}(Part):\n    pass\n\n\n" for i in range(100))
    path.write_text("from snakeoil import Part\n\n\n" + parts)
    return path


def _translate_limited(model: Path, output: Path) -> subprocess.CompletedProcess[bytes]:
    """Translate with a limit of 1024 bytes for any file."""
    script = (
        "import resource, signal, sys\n"
        "from snakeoil.translate import main\n"
        "signal.signal(signal.SIGXFSZ, signal.SIG_IGN)\n"
        "resource.setrlimit(resource.RLIMIT_FSIZE, (1024, 1024))\n"
        "sys.exit(main(sys.argv[1:], stdout=sys.stdout, stderr=sys.stderr))\n"
    )
    return subprocess.run(
        [sys.executable, "-c", script, str(model), "-o", str(output)],
        capture_output=True,
        check=False,
        env={**os.environ, "PYTHONPATH": str(SRC)},
    )


@pytest.mark.req("REQ-TRN-001")
@pytest.mark.parametrize(
    "environment",
    [
        ASCII,
        pytest.param(
            LATIN,
            marks=pytest.mark.skipif(not _has_latin_1(), reason="no Latin-1 locale"),
        ),
    ],
    ids=["ascii", "latin-1"],
)
def test_a_file_name_with_umlauts_gives_the_same_package(
    tmp_path: Path, environment: dict[str, str]
) -> None:
    """Example: `grün.pyoil` is `package 'Grün'` in every locale."""
    # Given a model whose file name is UTF-8, and a locale that is not
    path = _model(tmp_path, "grün.pyoil")
    # When it is translated to standard output
    done = _run([str(path)], environment, stdout=subprocess.PIPE)
    # Then the package is named as in a UTF-8 locale
    assert done.returncode == 0, done.stderr
    assert done.stdout.decode("utf-8").startswith("package 'Grün' {")


@pytest.mark.req("REQ-TRN-002")
def test_a_write_that_fails_half_way_leaves_the_output_file(tmp_path: Path) -> None:
    """Example: a file size limit below the size of the output."""
    # Given a large model, an existing output file and a limit of 1024 bytes
    path = _large_model(tmp_path)
    output = tmp_path / "out.sysml"
    output.write_text("old")
    # When the model is translated into the file
    done = _translate_limited(path, output)
    # Then it fails, the file is as before and nothing is left behind
    assert done.returncode == 2, done.stderr
    assert output.read_text() == "old"
    assert sorted(p.name for p in tmp_path.iterdir()) == ["m.pyoil", "out.sysml"]


@pytest.mark.req("REQ-TRN-001")
def test_the_output_keeps_its_mode_and_a_link_stays_a_link(tmp_path: Path) -> None:
    """Example: `-o link.sysml` where the target has mode 640."""
    # Given an output that is a link to a file with its own mode
    target = tmp_path / "target.sysml"
    target.write_text("old")
    target.chmod(0o640)
    link = tmp_path / "link.sysml"
    link.symlink_to(target)
    arguments = [str(_model(tmp_path)), "-o", str(link)]
    # When the model is translated into the link
    code = main(arguments, stdout=io.StringIO(), stderr=io.StringIO())
    # Then the target holds the text, with its mode, and the link is still one
    assert code == 0
    assert link.is_symlink()
    assert target.read_text().startswith("package M {")
    assert stat.S_IMODE(target.stat().st_mode) == 0o640


@pytest.mark.req("REQ-TRN-002")
@pytest.mark.skipif(os.geteuid() == 0, reason="root may write every file")
def test_a_read_only_output_file_is_not_replaced(tmp_path: Path) -> None:
    """Example: `-o out.sysml` with mode 444."""
    # Given an output file without write permission
    output = tmp_path / "out.sysml"
    output.write_text("old")
    output.chmod(0o444)
    arguments = [str(_model(tmp_path)), "-o", str(output)]
    # When the model is translated into it
    code = main(arguments, stdout=io.StringIO(), stderr=io.StringIO())
    # Then the translator fails and the file is as before
    assert code == 2
    assert output.read_text() == "old"


@pytest.mark.req("REQ-TRN-001")
def test_an_output_that_is_no_regular_file_is_written_into(tmp_path: Path) -> None:
    """Example: `-o` on a named pipe writes into the pipe, which stays one."""
    # Given a named pipe as the output, with a reader
    fifo = tmp_path / "pipe"
    os.mkfifo(fifo)
    received: list[str] = []
    reader = threading.Thread(target=lambda: received.append(fifo.read_text()))
    reader.daemon = True
    reader.start()
    # When the model is translated into it
    done = _run([str(_model(tmp_path)), "-o", str(fifo)], {})
    reader.join(timeout=10)
    # Then the reader gets the text and the pipe is still a pipe
    assert done.returncode == 0, done.stderr
    assert received and received[0].startswith("package M {")
    assert fifo.is_fifo()


@pytest.mark.req("REQ-TRN-001")
def test_the_output_file_is_written_into_not_replaced(tmp_path: Path) -> None:
    """Example: a second name of the output sees the new text (W-2)."""
    # Given an output file with a second name: replacing it would leave that one behind,
    # as it would leave behind its group, access lists and attributes
    output = tmp_path / "out.sysml"
    output.write_text("old")
    other = tmp_path / "other.sysml"
    other.hardlink_to(output)
    arguments = [str(_model(tmp_path)), "-o", str(output)]
    # When the model is translated into it
    code = main(arguments, stdout=io.StringIO(), stderr=io.StringIO())
    # Then both names give the new text
    assert code == 0
    assert other.read_text().startswith("package M {")


@pytest.mark.req("REQ-TRN-001")
@pytest.mark.skipif(not Path("/dev/stdout").exists(), reason="no /dev/stdout")
def test_dev_stdout_redirected_to_a_log_keeps_what_follows(tmp_path: Path) -> None:
    """Example: `{ translate -o /dev/stdout; echo AFTER; } >> log` (W-3)."""
    # Given a standard output that appends to a file
    log = tmp_path / "log"
    with log.open("ab") as stream:
        # When the model is translated to /dev/stdout and more is written afterwards
        done = _run([str(_model(tmp_path)), "-o", "/dev/stdout"], {}, stdout=stream)
        stream.write(b"AFTER\n")
    # Then the file holds both
    assert done.returncode == 0, done.stderr
    assert log.read_text().startswith("package M {")
    assert log.read_text().endswith("AFTER\n")


@pytest.mark.req("REQ-TRN-002")
def test_a_link_loop_as_output_is_a_failure_of_the_translator(tmp_path: Path) -> None:
    """Example: `-o a` where a links to b and b to a (W-4)."""
    # Given two links to each other
    first, second = tmp_path / "a", tmp_path / "b"
    first.symlink_to(second)
    second.symlink_to(first)
    errors = io.StringIO()
    arguments = [str(_model(tmp_path)), "-o", str(first)]
    # When the model is translated into one of them
    code = main(arguments, stdout=io.StringIO(), stderr=errors)
    # Then there is a message, exit code 2, and both are still links
    assert code == 2
    assert "cannot write the output" in errors.getvalue()
    assert first.is_symlink() and second.is_symlink()


@pytest.mark.req("REQ-TRN-001")
@pytest.mark.parametrize(
    ("to_file", "code"), [(True, 0), (False, 2)], ids=["to-a-file", "to-stdout"]
)
def test_a_closed_standard_output(tmp_path: Path, to_file: bool, code: int) -> None:
    """Example: `translate m.pyoil -o out.sysml >&-` ended with exit code 1 (W-1)."""
    # Given a shell that closes standard output
    arguments = [str(_model(tmp_path))]
    if to_file:
        arguments += ["-o", str(tmp_path / "out.sysml")]
    command = [sys.executable, "-m", "snakeoil", "translate", *arguments]
    # When the model is translated
    done = subprocess.run(
        ["sh", "-c", 'exec "$0" "$@" >&-', *command],
        stderr=subprocess.PIPE,
        check=False,
        env={**os.environ, "PYTHONPATH": str(SRC)},
    )
    # Then only a translation to standard output fails, without a traceback
    assert done.returncode == code, done.stderr
    assert b"Traceback" not in done.stderr


@pytest.mark.req("REQ-TRN-002")
def test_old_content_that_cannot_be_put_back_is_said(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Example: the disk fails for the new text and again for the old one."""
    # Given an output whose every write cuts the file and fails
    output = tmp_path / "out.sysml"
    output.write_text("old")

    def broken(path: Path, data: bytes) -> int:
        path.write_text("")
        raise OSError("disk broken")

    model = _model(tmp_path)
    monkeypatch.setattr(Path, "write_bytes", broken)
    errors = io.StringIO()
    # When the model is translated into it
    code = main([str(model), "-o", str(output)], stdout=io.StringIO(), stderr=errors)
    # Then the message says that the old content is lost
    assert code == 2
    assert "the old content could not be put back" in errors.getvalue()


@pytest.mark.req("REQ-TRN-002")
def test_a_failed_write_leaves_no_new_file(tmp_path: Path) -> None:
    """Example: a file size limit, and no output file before."""
    # Given a large model and a limit of 1024 bytes, but no output file
    path = _large_model(tmp_path)
    output = tmp_path / "out.sysml"
    # When the model is translated into a new file
    done = _translate_limited(path, output)
    # Then it fails and no part of a file is left
    assert done.returncode == 2, done.stderr
    assert not output.exists()


@pytest.mark.req("REQ-TRN-001")
def test_a_file_name_that_is_not_utf_8_is_kept_as_it_is() -> None:
    """Example: the byte 0xff in a name stays as the locale decoded it."""
    # Given such a name, when the module name is taken from it
    name = module_name("bad\udcff.pyoil")
    # Then it is the stem as given
    assert name == "bad\udcff"


@pytest.mark.req("REQ-TRN-002")
@pytest.mark.skipif(not Path("/dev/full").exists(), reason="no /dev/full")
def test_a_full_standard_output_is_a_failure_of_the_translator(tmp_path: Path) -> None:
    """Example: standard output on /dev/full ended with exit code 120."""
    # Given a standard output that cannot be written
    with open("/dev/full", "wb") as full:
        # When the model is translated to it
        done = _run([str(_model(tmp_path))], {}, stdout=full)
    # Then the exit code is 2, with a message and no traceback
    assert done.returncode == 2, done.stderr
    assert b"cannot write the output" in done.stderr
    assert b"Exception ignored" not in done.stderr


@pytest.mark.req("REQ-DGN-003")
def test_a_number_too_long_to_print_is_named_as_a_number() -> None:
    """Example: a hexadecimal literal of 5000 digits was reported as `Constant`."""
    # Given a constraint with such a literal
    source = (
        "from snakeoil import Part, attribute, requirement\n\n\n"
        "class Lamp(Part):\n    level: attribute[int]\n\n\n"
        '@requirement(id="R")\nclass Low:\n    subject = Lamp\n'
        f"    constraint = lambda lamp: lamp.level < 0x{'F' * 5000}\n"
    )
    diagnostics = Diagnostics()
    # When it is read
    model = read_source(source, "m.pyoil", diagnostics)
    read_requirements(source, "m.pyoil", model, diagnostics)
    # Then the error names it as a number
    names = [p.name for p in diagnostics.problems]
    assert names == ["a very long number"], names


@pytest.mark.req("REQ-SRD-051")
@pytest.mark.parametrize("trigger", ["False", "0", "''", "...", "something"])
def test_only_none_means_no_trigger(trigger: str) -> None:
    """Example: `trigger=False` is an error, not a missing trigger."""
    # Given a trigger that is no lambda and not None
    source = (
        "from snakeoil import Part, State, StateMachine, transition\n\n\n"
        "class Lamp(Part):\n    pass\n\n\n"
        "class Flow(StateMachine):\n    subject = Lamp\n\n"
        "    class Off(State):\n        initial = True\n\n"
        f"    @transition(Off, Off, trigger={trigger})\n    @staticmethod\n"
        "    def go(lamp):\n        return True\n"
    )
    diagnostics = Diagnostics()
    # When it is read
    read_source(source, "m.pyoil", diagnostics)
    # Then there is one error about the trigger
    messages = [p.message for p in diagnostics.problems if p.kind == "error"]
    assert len(messages) == 1 and "trigger must be a lambda" in messages[0]
