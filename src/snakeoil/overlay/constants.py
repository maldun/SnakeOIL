# SPDX-License-Identifier: MPL-2.0
"""Constants of the overlay."""

import builtins
from typing import Final

import snakeoil
from snakeoil.support.constants import HEADER_START

USAGE: Final = (
    "usage: python -P -m snakeoil.overlay [--pdb] [--seed N] [--strict] "
    "[-o OUT.pure.pyoil] MODEL.pyoil"
)
NO_BOX: Final = (
    "the overlay runs the code of a model only in a box that the operating system "
    "makes, and there is none here (it needs Linux and the program bwrap): "
    "nothing was run"
)

HEADER: Final = HEADER_START + "{source}. Do not edit: run it again.\n"

# names a built definition must not take: it would hide what the plain model needs
TAKEN: Final = frozenset(snakeoil.__all__) | frozenset(dir(builtins))

SCALAR_TYPES: Final = (bool, int, float, str)

# calls that leave nothing behind when they run, so building code would lose them
UNSEEN_CALLS: Final = frozenset({"comment", "doc", "public_import"})

# forms that stand in a class and leave nothing behind when a built class runs
CLASS_FORMS: Final = ("bind", "assert_constraint", "Expression")

# marks of the vocabulary that a built class carries, in the order they are written
MARKS: Final = ("abstract", "private", "public", "usage")

LANGUAGE_CALLS: Final = (
    "Expression",
    "assert_constraint",
    "bind",
    "comment",
    "connect",
    "doc",
    "flow",
    "limits",
    "public_import",
    "satisfy",
    "ref",
)

# --- the box in which the code of a model runs (NFR-13) -------------------------------

SEPARATOR: Final = "bwrap"
MODEL_PLACE: Final = "/model"  # the folder of the model, at the same place for all
CODE_PLACE: Final = "/snakeoil-src"
CHILD_MODULE: Final = "snakeoil.overlay.child"
# no network, no other processes, no terminal, nothing of the environment
BOX_OPTIONS: Final = (
    "--unshare-all",
    "--unshare-user",
    "--disable-userns",
    "--new-session",
    "--die-with-parent",
    "--clearenv",
)
BOX_ENVIRONMENT: Final = (
    ("PYTHONPATH", CODE_PLACE),
    ("PYTHONHASHSEED", "0"),  # the order of a set of texts stays (rule 4)
    ("PYTHONUNBUFFERED", "1"),
    ("LANG", "C.UTF-8"),
)
BOX_PYTHON: Final = ("-S", "-s", "-B", "-P")
CHUNK: Final = 4096

# --- what the check inside says (the box does the stopping) ---------------------------

IMPORTING: Final = "<frozen importlib"  # the frames of Python's own import
READ_PLACES: Final = ("/usr", CODE_PLACE, "/dev/null")

# events of Python's audit, by the start of their name, and what they mean
FORBIDDEN_EVENTS: Final = (
    (("socket.",), "uses the network (rule 3)"),
    (
        ("subprocess.", "os.system", "os.exec", "os.posix_spawn", "os.spawn")
        + ("os.fork", "pty.spawn"),
        "starts a program (rule 2)",
    ),
    (("ctypes.",), "uses ctypes, which gets around the rules"),
)
# refused only with --strict: they let time or chance go unseen
STRICT_EVENTS: Final = (
    (("_thread.start",), "starts a thread, which --strict cannot watch (rule 4)"),
    (("sys.setprofile",), "switches off the watch on time and chance (rule 4)"),
)
DELETES: Final = frozenset({"os.remove", "os.rmdir", "shutil.rmtree"})
CHANGES: Final = frozenset(
    {"os.rename", "os.mkdir", "os.chmod", "os.chown", "os.utime", "os.truncate"}
    | {"os.link", "os.symlink", "os.setxattr", "os.removexattr", "shutil.move"}
    | {"shutil.copyfile", "shutil.copytree", "shutil.make_archive"}
)
LISTS: Final = frozenset({"os.listdir", "os.scandir"})

CLOCKS: Final = frozenset(
    {"time", "time_ns", "monotonic", "monotonic_ns", "perf_counter"}
    | {"perf_counter_ns", "process_time", "process_time_ns", "thread_time"}
    | {"thread_time_ns", "clock_gettime", "clock_gettime_ns", "localtime"}
    | {"gmtime", "ctime", "asctime", "strftime", "times"}
)
TODAY: Final = frozenset({"now", "utcnow", "today"})
SYSTEM_CHANCE: Final = frozenset({"urandom", "getrandom"})

# `breakpoint()` in a model; "0" ignores it, in the second run, which only compares
BREAKPOINT: Final = f"{CHILD_MODULE}.at_breakpoint"
NO_BREAKPOINT: Final = "0"

# how the box is to run the model
NORMAL: Final = "run"
DEBUG: Final = "pdb"  # the debugger after a failure
QUIET: Final = "quiet"  # the second run: no debugger, its messages are not shown

# in a plain model whose making read the clock or used chance
OPTIONS_LINE: Final = "# overlay-options: "
# what the run can tell that it used: kinds of time and chance
CHANCE: Final = "chance"  # of `random`, which a seed repeats
CLOCK: Final = "clock"
SYSTEM: Final = "system"  # chance of the machine, which no seed repeats
CLOCK_NOTE: Final = "the clock was read"
UNREPEATABLE_NOTE: Final = "chance that no seed repeats"
UNREPEATABLE: Final = (
    "this plain model cannot be made again: it holds chance that no seed repeats"
)
SEED_RANGE: Final = 10**9
STRICT: Final = "strict"  # words of the call of the child
SEEDED: Final = "seeded"

# --- requirements that the plain model cannot hold (REQ-DGN-041) ----------------------

NO_FUNCTION: Final = (
    "requirement '{name}': the overlay cannot write a requirement function into the "
    "plain model"
)
NO_INNER_CLASS: Final = (
    "requirement '{name}': the overlay cannot write a class inside a class that is "
    "not copied"
)
NO_DECORATOR: Final = (
    "requirement '{name}': this version has no @requirement(id=...) decorator, so "
    "the plain model would leave it out"
)

# --- the watch on `limits` (REQ-SYN-064) ----------------------------------------------

# the numbers for tools of `sys.monitoring`, those Python reserves for no one first
TOOL_NUMBERS: Final = (4, 3, 5, 2, 1, 0)
TOOL_NAME: Final = "snakeoil.overlay"
NO_TOOL: Final = (
    "no monitoring tool of Python is free: calls of 'limits' cannot be watched"
)
NEVER_RAN: Final = "this call of 'limits' never ran and is not in the plain model"
