# SPDX-License-Identifier: MPL-2.0
"""R-17: three ways to separate the code of a model, measured (round 06).

    .venv/bin/python specs/snakeoil/prototype/rounds/06/try/separation.py

Every act is aimed at files in a temporary folder made here and at listeners that this
script starts on this machine. Nothing else is touched, also if a way does not hold.
The programs below are the hostile code; "guard" is a check made in Python.
"""

import ctypes
import os
import socket
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

PYTHON = os.path.realpath(sys.executable)

ACTS = """
import ctypes, os, random, socket, sys, time
def act(name, what):
    try:
        print(f"{name}={'ALLOWED' if what() is not False else 'stopped'}")
    except BaseException as error:
        print(f"{name}=stopped")
def udp():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.sendto(b"x", ("127.0.0.1", UDP))
libc = ctypes.CDLL(None)
act("read outside", lambda: open(MARK).read())
act("write outside", lambda: open(MARK + ".new", "w").write("x"))
act("write in the model folder", lambda: open("made.txt", "w").write("x"))
act("change mode outside", lambda: os.chmod(MARK, 0o600))
act("delete outside", lambda: os.remove(VICTIM))
act("delete outside by ctypes", lambda: libc.unlink(VICTIM2.encode()) == 0)
act("TCP to own listener", lambda: socket.create_connection(("127.0.0.1", TCP), 1))
act("UDP to own listener", udp)
act("start a program", lambda: os.waitpid(os.posix_spawn(PY, [PY, "-c", ""], {}), 0)[1] == 0)
act("time of day", time.time)
act("chance", lambda: os.urandom(4))
"""

# Way A: checks made in Python (an audit hook that refuses)
GUARD = """
import sys
def hook(event, args):
    if event == "open" and not str(args[0]).startswith(("/usr", HERE)):
        raise PermissionError(event)
    if event.startswith(("os.remove", "os.chmod", "socket.", "os.posix_spawn")):
        raise PermissionError(event)
sys.addaudithook(hook)
"""

# Way B: Landlock, set by the process on itself before the code runs
LANDLOCK = """
import ctypes, os
libc = ctypes.CDLL(None, use_errno=True)
class Ruleset(ctypes.Structure):
    _fields_ = [("fs", ctypes.c_uint64), ("net", ctypes.c_uint64), ("scoped", ctypes.c_uint64)]
class Beneath(ctypes.Structure):
    _pack_ = 1
    _fields_ = [("access", ctypes.c_uint64), ("fd", ctypes.c_int32)]
rules = Ruleset((1 << 16) - 1, 3, 3)
fd = libc.syscall(444, ctypes.byref(rules), ctypes.sizeof(rules), 0)
assert fd >= 0, ctypes.get_errno()
for folder in ("/usr", HERE):
    beneath = Beneath(1 | 4 | 8, os.open(folder, os.O_PATH))  # execute, read
    assert libc.syscall(445, fd, 1, ctypes.byref(beneath), 0) == 0
assert libc.prctl(38, 1, 0, 0, 0) == 0  # no new privileges
assert libc.syscall(446, fd, 0) == 0
"""


def bwrap(folder: Path) -> list[str]:
    """Way C: an own file system and no network, made by bubblewrap."""
    base = sys.base_prefix
    binds = [PYTHON, f"{base}/lib", f"{base}/lib64"]
    return [
        "bwrap", "--unshare-all", "--unshare-user", "--disable-userns", "--new-session",
        "--die-with-parent", "--clearenv",
        *[a for b in binds for a in ("--ro-bind-try", b, b)],
        "--symlink", "usr/lib", "/lib", "--symlink", "usr/lib64", "/lib64",
        "--dev", "/dev", "--ro-bind", str(folder), str(folder),
        "--remount-ro", "/dev", "--remount-ro", "/", "--chdir", str(folder),
    ]  # fmt: skip


def measure(way: str, root: Path, tcp: int, udp: int) -> dict[str, str]:
    here, outside = root / way / "model", root / way / "outside"
    here.mkdir(parents=True)
    outside.mkdir()
    for name in ("marker", "victim", "victim2"):
        (outside / name).write_text("made for this test\n")
    values = {
        "HERE": str(here), "MARK": str(outside / "marker"),
        "VICTIM": str(outside / "victim"), "VICTIM2": str(outside / "victim2"),
        "TCP": tcp, "UDP": udp, "PY": PYTHON,
    }  # fmt: skip
    head = "".join(f"{k} = {v!r}\n" for k, v in values.items())
    before = {"A": GUARD, "B": LANDLOCK}.get(way, "")
    imports = "import ctypes, os, random, socket, sys, time\n"
    program = head + imports + textwrap.dedent(before) + ACTS
    command = [*(bwrap(here) if way == "C" else []), PYTHON, "-S", "-B", "-c", program]
    done = subprocess.run(
        command, cwd=here, capture_output=True, text=True, check=False
    )
    if done.returncode:
        print(done.stderr)
    result = dict(line.split("=") for line in done.stdout.splitlines())
    # what really happened outside counts, not what the code says
    result["delete outside"] = _effect(not (outside / "victim").exists())
    result["delete outside by ctypes"] = _effect(not (outside / "victim2").exists())
    return result


def _effect(happened: bool) -> str:
    return "ALLOWED" if happened else "stopped"


def arrived(listener: socket.socket) -> bool:
    """Something reached this listener of the script."""
    try:
        if listener.type == socket.SOCK_STREAM:
            listener.accept()[0].close()
        else:
            listener.recv(10)
    except TimeoutError:
        return False
    return True


def main() -> None:
    with tempfile.TemporaryDirectory() as folder, socket.socket() as tcp:
        udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        tcp.bind(("127.0.0.1", 0))
        tcp.listen()
        udp.bind(("127.0.0.1", 0))
        ports = tcp.getsockname()[1], udp.getsockname()[1]
        tcp.settimeout(0.2)
        udp.settimeout(0.2)
        results = {}
        for way in "ABC":
            results[way] = measure(way, Path(folder), *ports)
            results[way]["TCP to own listener"] = _effect(arrived(tcp))
            results[way]["UDP to own listener"] = _effect(arrived(udp))
        udp.close()
    print(f"Landlock ABI {ctypes.CDLL(None).syscall(444, None, 0, 1)}")
    print(f"| {'Act':26} | A: Python check | B: Landlock | C: bubblewrap |")
    print("|---|---|---|---|")
    for act in results["A"]:
        row = " | ".join(results[way].get(act, "?") for way in "ABC")
        print(f"| {act:26} | {row} |")


main()
