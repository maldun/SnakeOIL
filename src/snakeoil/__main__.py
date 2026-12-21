# SPDX-License-Identifier: MPL-2.0
"""Entry point: python -m snakeoil translate MODEL.pyoil [-o OUT.sysml]."""

import io
import os
import sys

from snakeoil.constants import USAGE
from snakeoil.translate import main

if sys.argv[1:2] == ["translate"]:
    # with a closed standard output there is none; a read-only stand-in makes writing
    # to it fail like any other output, and a translation into a file does not need it
    stdout = sys.stdout or open(os.devnull, encoding="utf-8")  # noqa: SIM115
    # the SysML text is UTF-8 on every machine, whatever the locale says
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    code = main(sys.argv[2:], stdout=stdout, stderr=sys.stderr)
    try:
        stdout.flush()
    except OSError:
        # already reported; without this Python tries again at exit and ends with 120
        os.dup2(os.open(os.devnull, os.O_WRONLY), stdout.fileno())
    raise SystemExit(code)
print(USAGE, file=sys.stderr)
raise SystemExit(2)
