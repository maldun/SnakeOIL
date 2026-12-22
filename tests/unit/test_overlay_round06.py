# SPDX-License-Identifier: MPL-2.0
"""The code of a model is held to the rules (G-OVERLAY.RULES, round 06).

The hostile models here are aimed only at what the test made itself: files in its
temporary folder and a listener it started on this machine.
"""

import importlib.util
import io
import py_compile
import shutil
import socket
import subprocess
from collections.abc import Iterator
from pathlib import Path

import pytest

from snakeoil.overlay import sandbox
from snakeoil.overlay.build import main
from snakeoil.translate import main as translate

EXAMPLE = Path(__file__).parents[2] / "examples" / "overlay_sensors"

HEAD = """from snakeoil import Part, attribute


class Tank(Part):
    level: attribute[float]


def make(name):
    globals()[name] = type(name, (Part,), {"__annotations__": {"v": attribute[float]}})


"""


def overlay(model: Path, *flags: str, typed: str | None = None) -> tuple[int, str]:
    stderr = io.StringIO()
    stdin = None
    if typed is not None:
        commands = model.parent.with_name("typed.txt")
        commands.write_text(typed)
        with commands.open() as stdin:
            return main([*flags, str(model)], stderr=stderr, stdin=stdin), (
                stderr.getvalue()
            )
    return main([*flags, str(model)], stderr=stderr), stderr.getvalue()


class Place:
    """A project folder, and beside it what the model must not reach."""

    def __init__(self, root: Path) -> None:
        self.project, self.outside = root / "project", root / "outside"
        self.project.mkdir()
        self.outside.mkdir()
        self.marker = self.outside / "marker.txt"
        self.marker.write_text("secret of the test\n")
        self.model = self.project / "m.pyoil"

    def run(self, body: str, *flags: str, typed: str | None = None) -> tuple[int, str]:
        self.model.write_text(HEAD + body, encoding="utf-8")
        return overlay(self.model, *flags, typed=typed)

    def untouched(self) -> bool:
        """Nothing outside has changed, and no plain model is there."""
        return (
            [p.name for p in self.outside.iterdir()] == ["marker.txt"]
            and self.marker.read_text() == "secret of the test\n"
            and self.marker.stat().st_mode & 0o777 != 0
            and not (self.project / "m.pure.pyoil").exists()
        )


@pytest.fixture
def place(tmp_path: Path) -> Place:
    return Place(tmp_path)


@pytest.fixture
def listener() -> Iterator[socket.socket]:
    with socket.socket() as found:
        found.bind(("127.0.0.1", 0))
        found.listen()
        found.settimeout(0.2)
        yield found


TIMED_RULE = """import time
from snakeoil import requirement
@requirement(id='R')
class R:
    subject: Tank
    constraint = lambda t: t.level < time.time()
"""

FORBIDDEN = {
    "read": ("open({marker!r}).read()\n", "rule 2"),
    "list": ("import os\nos.listdir({outside!r})\n", "rule 2"),
    "write": ("open({marker!r}, 'w').write('x')\n", "writes"),
    "write inside": ("open('new.txt', 'w').write('x')\n", "writes"),
    "delete": ("import os\nos.remove({marker!r})\n", "deletes"),
    "delete tree": ("import shutil\nshutil.rmtree({outside!r})\n", "deletes"),
    "rename": ("import os\nos.rename({marker!r}, {marker!r} + '2')\n", "rule 2"),
    "mode": ("import os\nos.chmod({marker!r}, 0)\n", "rule 2"),
    "network": (
        "import socket\nsocket.create_connection(('127.0.0.1', {port}))\n",
        "rule 3",
    ),
    "name lookup": ("import socket\nsocket.gethostbyname('localhost')\n", "rule 3"),
    "program": ("import subprocess\nsubprocess.run(['true'])\n", "starts a program"),
    "system": ("import os\nos.system('true')\n", "starts a program"),
    "ctypes": ("import ctypes\nctypes.CDLL(None)\n", "ctypes"),
    "thread": (
        "import threading\nthreading.Thread(target=print).start()\n",
        "thread",
    ),
    "clock": ("import time\nmake('A' + str(int(time.time())))\n", "time.time"),
    "today": (
        "from datetime import date\nmake('A' + str(date.today().day))\n",
        "date.today",
    ),
    "now": (
        "import datetime\nmake('A' + str(datetime.datetime.now().year))\n",
        "datetime.now",
    ),
    "random": ("import random\nmake('A' + str(random.randint(0, 9)))\n", "chance"),
    "seeded": ("import random\nrandom.Random(1).random()\n", "chance"),
    "urandom": ("import os\nmake('A' + os.urandom(2).hex())\n", "chance"),
    "uuid": ("import uuid\nmake('A' + uuid.uuid4().hex)\n", "chance"),
    "caught": (
        "try:\n    open({marker!r})\nexcept Exception:\n    pass\nmake('A')\n",
        "rule 2",
    ),
    "in a rule": (TIMED_RULE, "time.time"),
}


ONLY_STRICT = frozenset(
    {"thread", "clock", "today", "now", "random", "seeded", "urandom", "uuid"}
    | {"in a rule"}
)


@pytest.mark.req("NFR-13")
@pytest.mark.parametrize("case", FORBIDDEN)
def test_a_forbidden_act_is_told_with_its_place(
    place: Place, listener: socket.socket, case: str
) -> None:
    body, reason = FORBIDDEN[case]
    body = body.format(
        marker=str(place.marker),
        outside=str(place.outside),
        port=listener.getsockname()[1],
    )
    code, messages = place.run(body, *(["--strict"] if case in ONLY_STRICT else []))
    assert code == 1, messages
    assert "ForbiddenError" in messages
    assert reason in messages
    assert f'File "{place.model}", line ' in messages
    assert "nothing was written" in messages
    assert place.untouched()
    with pytest.raises(TimeoutError):
        listener.accept()


# the box alone, without the check inside: what a model that gets around it meets
WALL = """
import os, socket
def tried(what):
    try:
        what()
    except OSError:
        return
    print("REACHED", what.__name__)
def read(): open({marker!r}).read()
def write(): open({marker!r}, "w")
def inside(): open("new.txt", "w")
def delete(): os.remove({marker!r})
def mode(): os.chmod({marker!r}, 0)
def tcp(): socket.create_connection(("127.0.0.1", {port}), 1)
def udp(): socket.socket(socket.AF_INET, socket.SOCK_DGRAM).sendto(b"x", ("127.0.0.1", {udp}))
for act in (read, write, inside, delete, mode, tcp, udp):
    tried(act)
print("done", sorted(os.environ))
"""


@pytest.mark.req("NFR-13")
def test_the_box_alone_reaches_nothing(
    place: Place, listener: socket.socket, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("SNAKEOIL_TEST_SECRET", "1")
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as udp:
        udp.bind(("127.0.0.1", 0))
        udp.settimeout(0.2)
        program = WALL.format(
            marker=str(place.marker),
            port=listener.getsockname()[1],
            udp=udp.getsockname()[1],
        )
        bwrap = sandbox.separator()
        assert bwrap
        done = subprocess.run(
            [*sandbox.command(place.project, bwrap), "-c", program],
            capture_output=True,
            text=True,
            check=False,
        )
        # a datagram "sent" goes into the box's own loopback: the listener is the judge
        said = done.stdout.replace("REACHED udp\n", "")
        assert said.startswith("done"), done.stdout + done.stderr
        assert "SNAKEOIL_TEST_SECRET" not in done.stdout
        with pytest.raises(TimeoutError):
            udp.recv(1)
    with pytest.raises(TimeoutError):
        listener.accept()
    assert place.untouched()


@pytest.mark.req("NFR-13")
@pytest.mark.parametrize("missing", ["program", "system"])
def test_without_a_box_nothing_runs(
    place: Place, monkeypatch: pytest.MonkeyPatch, missing: str
) -> None:
    if missing == "program":
        monkeypatch.setattr(shutil, "which", lambda name: None)
    else:
        monkeypatch.setattr(sandbox.sys, "platform", "darwin")
    code, messages = place.run("raise SystemExit('ran')\n")
    assert code == 2
    assert "nothing was run" in messages
    assert "ran'" not in messages


def test_a_box_that_cannot_be_made_writes_nothing(
    place: Place, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(shutil, "which", lambda name: "/usr/bin/false")
    code, messages = place.run("make('A')\n")
    assert code == 2
    assert "nothing was written" in messages
    assert place.untouched()


def test_ordinary_use_of_the_standard_library_is_not_refused(place: Place) -> None:
    body = (
        "import csv, decimal, json, logging, pathlib, re, sqlite3, statistics\n"
        "import tomllib, typing, zipfile, argparse, hashlib, dataclasses, enum\n"
        "for p in pathlib.Path('.').glob('*.csv'):\n"
        "    for row in csv.DictReader(p.open()):\n"
        "        make(row['name'])\n"
    )
    (place.project / "d.csv").write_text("name\nOne\n")
    code, messages = place.run(body, "--strict")
    assert code == 0, messages


def test_a_module_of_the_folder_may_not_use_the_time_while_loaded(place: Place) -> None:
    (place.project / "helper.pyoil").write_text("import time\nT = time.time()\n")
    code, messages = place.run("import helper\n", "--strict")
    assert code == 1
    assert "time.time" in messages
    assert "helper.pyoil" in messages


@pytest.mark.req("NFR-2")
def test_two_runs_in_two_folders_give_the_same_plain_model(tmp_path: Path) -> None:
    texts = []
    for folder in (tmp_path / "one", tmp_path / "other" / "deeper"):
        shutil.copytree(EXAMPLE, folder, ignore=shutil.ignore_patterns("*.pure.*"))
        for _ in range(2):
            assert overlay(folder / "sensors.pyoil")[0] == 0
            texts.append((folder / "sensors.pure.pyoil").read_bytes())
    assert len(set(texts)) == 1


def test_a_compiled_file_beside_a_model_is_not_used(place: Place) -> None:
    (place.project / "helper.pyoil").write_text("print('from the source')\n")
    hidden = place.outside / "hidden.py"
    hidden.write_text("print('from the compiled file')\n")
    cached = importlib.util.cache_from_source(str(place.project / "helper.pyoil"))
    py_compile.compile(
        str(hidden),
        cached,
        invalidation_mode=py_compile.PycInvalidationMode.UNCHECKED_HASH,
    )
    code, messages = place.run("import helper\n")
    assert "from the source" in messages, messages
    assert "from the compiled file" not in messages
    assert code == 0


@pytest.mark.req("NFR-2")
def test_the_order_of_a_set_and_the_folder_stay(place: Place) -> None:
    body = "for n in {'Zed', 'Ann', 'Bo', 'Cy'}:\n    make(n)\nmake(__file__.split('/')[1])\n"
    assert place.run(body)[0] == 0
    first = (place.project / "m.pure.pyoil").read_bytes()
    assert b"part def model(Part)" not in first
    assert b"class model(Part)" in first
    assert place.run(body)[0] == 0
    assert (place.project / "m.pure.pyoil").read_bytes() == first


@pytest.mark.req("NFR-2")
def test_what_changes_from_run_to_run_is_refused(place: Place) -> None:
    code, messages = place.run("make('A' + str(id(object())))\n", "--strict")
    assert code == 1
    assert "two runs of the model gave different plain models" in messages
    assert place.untouched()


def translated(model: Path) -> str:
    stderr = io.StringIO()
    assert translate([str(model)], stdout=io.StringIO(), stderr=stderr) == 0
    return stderr.getvalue()


def sensors(folder: Path) -> Path:
    shutil.copytree(EXAMPLE, folder, ignore=shutil.ignore_patterns("*.pure.*"))
    assert overlay(folder / "sensors.pyoil")[0] == 0
    return folder / "sensors.pure.pyoil"


@pytest.mark.req("NFR-3")
@pytest.mark.parametrize("changed", ["sensors.pyoil", "sensors.json"])
def test_an_outdated_plain_model_is_told(tmp_path: Path, changed: str) -> None:
    plain = sensors(tmp_path / "p")
    assert "outdated: " not in translated(plain)
    file = plain.with_name(changed)
    file.write_text(file.read_text() + "\n")
    assert f"outdated: '{changed}' has changed" in translated(plain)


def test_a_new_data_file_in_a_listed_folder_is_told(place: Place) -> None:
    body = "import os\nfor n in sorted(os.listdir('.')):\n    if n.endswith('.txt'):\n        make(n[:-4])\n"
    (place.project / "A.txt").write_text("")
    assert place.run(body)[0] == 0
    plain = place.project / "m.pure.pyoil"
    assert "outdated: " not in translated(plain)
    (place.project / "B.txt").write_text("")
    assert "outdated: the list of files" in translated(plain)


@pytest.mark.req("NFR-3")
def test_a_hand_edit_is_told_and_kept(tmp_path: Path) -> None:
    plain = sensors(tmp_path / "p")
    edited = plain.read_text().replace("80.0", "90.0")
    plain.write_text(edited)
    assert "edited by hand" in translated(plain)
    code, messages = overlay(plain.with_name("sensors.pyoil"))
    assert code == 1
    assert "edited by hand" in messages
    assert plain.read_text() == edited


def test_a_link_in_the_place_of_the_plain_model_is_not_written(place: Place) -> None:
    (place.project / "m.pure.pyoil").symlink_to(place.marker)
    code, messages = place.run("make('A')\n")
    assert code == 1
    assert "is a link" in messages
    assert place.marker.read_text() == "secret of the test\n"


def test_control_characters_of_a_model_do_not_reach_the_terminal(
    place: Place,
) -> None:
    code, messages = place.run("print('\\x1b]0;title\\x07 /model/x')\n")
    assert code == 0, messages
    assert "\x1b" not in messages
    assert "\x07" not in messages
    assert f"{place.project}/x" in messages


@pytest.mark.parametrize(
    ("body", "flags"),
    [
        ("def f():\n    wanted = 4\n    raise ValueError(wanted)\nf()\n", ["--pdb"]),
        ("def f():\n    wanted = 4\n    breakpoint()\nf()\n", []),
    ],
)
def test_the_debugger_works_from_inside_the_box(
    place: Place, body: str, flags: list[str]
) -> None:
    _, messages = place.run(body, *flags, typed="p wanted * 11\nc\n")
    assert "(Pdb) 44" in messages, messages


# --- time and chance are allowed; --strict refuses them (maldun) ----------------------

DICE = "import random\nmake(f'Sensor{random.randint(1, 10**9)}')\n"
YEAR = "import datetime\nmake(f'Built{datetime.date.today().year}')\n"
NOTE = "# overlay-options: "


def plain_text(place: Place, name: str = "m") -> str:
    return (place.project / f"{name}.pure.pyoil").read_text(encoding="utf-8")


def noted(place: Place) -> str:
    lines = plain_text(place).splitlines()
    return "".join(x.removeprefix(NOTE) for x in lines if x.startswith(NOTE))


@pytest.mark.parametrize(
    "body",
    [
        DICE,
        YEAR,
        "import os\nmake('A' + os.urandom(4).hex())\n",
        "import uuid\nmake('A' + uuid.uuid4().hex)\n",
        "import threading\nt = threading.Thread(target=make, args=['A'])\nt.start()\nt.join()\n",
    ],
)
def test_time_and_chance_are_allowed_by_default(place: Place, body: str) -> None:
    code, messages = place.run(body)
    assert code == 0, messages


@pytest.mark.req("NFR-2")
def test_the_chosen_seed_is_noted_and_makes_the_model_again(place: Place) -> None:
    assert place.run(DICE)[0] == 0
    first = plain_text(place)
    words = noted(place).split()
    assert words[0] == "--seed"
    assert place.run(DICE)[0] == 0
    assert plain_text(place) != first
    assert place.run(DICE, *words)[0] == 0
    assert plain_text(place) == first


@pytest.mark.req("NFR-2")
def test_the_same_seed_gives_the_same_plain_model(place: Place) -> None:
    texts = []
    for seed in ("7", "7", "8"):
        code, messages = place.run(DICE, "--seed", seed)
        assert code == 0, messages
        texts.append(plain_text(place))
    assert texts[0] == texts[1]
    assert texts[0] != texts[2]
    assert f"{NOTE}--seed 7\n" in texts[0]


def test_a_model_without_chance_has_no_note(place: Place) -> None:
    assert place.run("make('A')\n", "--seed", "3")[0] == 0
    assert noted(place) == ""


def test_the_clock_is_noted(place: Place) -> None:
    assert place.run(YEAR)[0] == 0
    assert noted(place) == "the clock was read"


@pytest.mark.parametrize(
    "body",
    [
        "import os\nmake('A' + os.urandom(4).hex())\n",
        "import random\nmake(f'A{random.Random().randint(1, 10**9)}')\n",
    ],
)
def test_chance_that_no_seed_repeats_is_told(place: Place, body: str) -> None:
    code, messages = place.run(body)
    assert code == 0, messages
    assert "cannot be made again" in messages
    assert "no seed repeats" in noted(place)


@pytest.mark.parametrize(
    ("body", "flags", "reason"),
    [
        (DICE, ["--strict"], "--seed N allows it"),
        (YEAR, ["--strict"], "refused by --strict"),
        (YEAR, ["--strict", "--seed", "1"], "date.today"),
        (
            "import os\nos.urandom(2)\n",
            ["--strict", "--seed", "1"],
            "os.urandom",
        ),
        (
            "import random\nmake(f'A{random.Random().randint(1, 10**9)}')\n",
            ["--strict", "--seed", "1"],
            "two runs of the model gave different plain models",
        ),
    ],
)
def test_strict_refuses_time_and_chance(
    place: Place, body: str, flags: list[str], reason: str
) -> None:
    code, messages = place.run(body, *flags)
    assert code == 1, messages
    assert reason in messages
    assert place.untouched()


def test_strict_takes_a_seed(place: Place) -> None:
    code, messages = place.run(DICE, "--strict", "--seed", "5")
    assert code == 0, messages


@pytest.mark.req("NFR-13")
def test_no_option_opens_the_folder(place: Place) -> None:
    body = f"open({str(place.marker)!r}).read()\n"
    for flags in ([], ["--seed", "1"], ["--strict"]):
        code, messages = place.run(body, *flags)
        assert code == 1
        assert "rule 2" in messages
        assert place.untouched()


def test_a_series_of_plain_models(place: Place) -> None:
    for seed in ("1", "2"):
        out = str(place.project / f"engine_{seed}.pure.pyoil")
        code, messages = place.run(DICE, "--seed", seed, "-o", out)
        assert code == 0, messages
    assert not (place.project / "m.pure.pyoil").exists()
    assert plain_text(place, "engine_1") != plain_text(place, "engine_2")
    said = translated(place.project / "engine_1.pure.pyoil")
    assert "outdated: " not in said


@pytest.mark.parametrize("out", ["other.pyoil", "../outside/x.pure.pyoil"])
def test_an_output_that_cannot_be_is_refused(place: Place, out: str) -> None:
    code, messages = place.run("make('A')\n", "-o", str(place.project / out))
    assert code == 2, messages
    assert "-o" in messages
    assert not (place.project / out).exists()


@pytest.mark.parametrize(
    "flags",
    [["--seed"], ["--seed", "x"], ["--seed", "-1"], ["-o"], ["--allow-time"]],
)
def test_a_bad_call_is_told_the_usage(place: Place, flags: list[str]) -> None:
    code, messages = place.run("make('A')\n", *flags)
    assert code == 2
    assert messages.startswith("usage: ")
