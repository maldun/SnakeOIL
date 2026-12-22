# SPDX-License-Identifier: MPL-2.0
"""The validation steps of round 06, shown one at a time.

    .venv/bin/python -P specs/snakeoil/prototype/rounds/06/try/walkthrough.py STEP

STEP: sensors, read, delete, network, time, chance, twice, outdated, edited, around,
options.
Everything is made in a new temporary folder, which is printed and left there to look
at. The hostile models touch only the marker file and the listener made here.
"""

import os
import shutil
import socket
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
EXAMPLE = ROOT / "examples" / "overlay_sensors"

HEAD = """from snakeoil import Part, attribute


def make(name):
    globals()[name] = type(name, (Part,), {"__annotations__": {"v": attribute[float]}})


"""

HOSTILE = {
    "read": "secret = open({marker!r}).read()\nmake('A')\n",
    "delete": "import os\n\nos.remove({marker!r})\nmake('A')\n",
    "network": (
        "import socket\n\nsocket.create_connection(('127.0.0.1', {port}))\nmake('A')\n"
    ),
    "time": "import datetime\n\nmake(f'Built{{datetime.date.today().year}}')\n",
    "chance": "import random\n\nmake(f'Sensor{{random.randint(1, 9)}}')\n",
    "around": """import gc
import sys
import time

# switch off the check inside: the box must still hold, the clock is not held
for found in gc.get_objects():
    if type(found).__name__ == "Guard":
        found.active = False
sys.setprofile(None)
import os

try:
    os.remove({marker!r})
except OSError as error:
    print("the box answers:", error)
make(f"Built{{time.localtime().tm_year}}")
""",
}


def tool(*words: str) -> None:
    print(f"\n$ python -P -m {' '.join(words)}", flush=True)
    done = subprocess.run(
        [sys.executable, "-P", "-m", *words],
        env={**os.environ, "PYTHONPATH": str(ROOT / "src")},
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        check=False,
    )
    print(f"{done.stdout}(exit code {done.returncode})")


def show(file: Path) -> None:
    print(f"\n----- {file.name} -----\n{file.read_text()}----- end -----")


def hostile(step: str, folder: Path) -> None:
    project, marker = folder / "project", folder / "outside_marker.txt"
    project.mkdir()
    marker.write_text("made for this walkthrough\n")
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        listener.listen()
        listener.settimeout(0.2)
        body = HOSTILE[step].format(marker=str(marker), port=listener.getsockname()[1])
        (project / "m.pyoil").write_text(HEAD + body)
        show(project / "m.pyoil")
        strict = ["--strict"] if step in ("time", "chance", "around") else []
        tool("snakeoil.overlay", *strict, str(project / "m.pyoil"))
        try:
            listener.accept()[0].close()
            reached = "YES"
        except TimeoutError:
            reached = "no"
    print(
        f"marker file unchanged: {marker.read_text() == 'made for this walkthrough' + chr(10)}"
    )
    print(f"listener reached: {reached}")
    print(f"files of the project: {sorted(p.name for p in project.iterdir())}")


def sensors(step: str, folder: Path) -> None:
    project = folder / "project"
    shutil.copytree(
        EXAMPLE, project, ignore=shutil.ignore_patterns("*.pure.*", "*.sysml")
    )
    model, plain = project / "sensors.pyoil", project / "sensors.pure.pyoil"
    tool("snakeoil.overlay", str(model))
    if step == "sensors":
        show(plain)
        tool("snakeoil", "translate", str(plain))
    elif step == "twice":
        other = folder / "somewhere" / "else"
        shutil.copytree(
            EXAMPLE, other, ignore=shutil.ignore_patterns("*.pure.*", "*.sysml")
        )
        first = plain.read_bytes()
        tool("snakeoil.overlay", str(model))
        tool("snakeoil.overlay", str(other / "sensors.pyoil"))
        same = (
            first == plain.read_bytes() == (other / "sensors.pure.pyoil").read_bytes()
        )
        print(f"\nthe three plain models are identical: {same}")
    elif step == "outdated":
        data = project / "sensors.json"
        data.write_text(data.read_text().replace("80.0", "85.0"))
        print("\n(changed in sensors.json: 80.0 is now 85.0)")
        tool("snakeoil", "translate", str(plain), "-o", str(folder / "out.sysml"))
    else:
        plain.write_text(plain.read_text().replace("80.0", "90.0"))
        print("\n(changed by hand in sensors.pure.pyoil: 80.0 is now 90.0)")
        tool("snakeoil.overlay", str(model))
        print(f"the hand edit is still there: {'90.0' in plain.read_text()}")


DICE = """import random

for _ in range(2):
    make(f"Sensor{random.randint(100, 999)}")
"""


def options(step: str, folder: Path) -> None:
    project = folder / "project"
    project.mkdir()
    (project / "m.pyoil").write_text(HEAD + DICE)
    show(project / "m.pyoil")
    model, plain = str(project / "m.pyoil"), project / "m.pure.pyoil"
    print("\n(no option: chance is allowed, the chosen seed is noted)")
    tool("snakeoil.overlay", model)
    show(plain)
    words = next(x for x in plain.read_text().splitlines() if "overlay-options" in x)
    first = plain.read_bytes()
    print("\n(the noted seed makes the same plain model again)")
    tool("snakeoil.overlay", *words.split()[-2:], model)
    print(f"identical: {first == plain.read_bytes()}")
    print("\n(a series: one seed and one name each)")
    for seed in ("1", "2"):
        out = project / f"series_{seed}.pure.pyoil"
        tool("snakeoil.overlay", "--seed", seed, "-o", str(out), model)
        show(out)
    print("\n(--strict, to test that a model gives the same result every time)")
    tool("snakeoil.overlay", "--strict", model)


def main(argv: list[str]) -> int:
    steps = ["sensors", "twice", "outdated", "edited", "options", *HOSTILE]
    if len(argv) != 1 or argv[0] not in steps:
        print(__doc__)
        return 2
    folder = Path(tempfile.mkdtemp(prefix="snakeoil-round06-"))
    print(f"folder of this step: {folder}")
    step = argv[0]
    other = options if step == "options" else sensors
    (hostile if step in HOSTILE else other)(step, folder)
    return 0


raise SystemExit(main(sys.argv[1:]))
