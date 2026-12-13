# SPDX-License-Identifier: LGPL-3.0-or-later
"""Entry point: python -m snakeoil translate MODEL.pyio [-o OUT.sysml]."""

import io
import sys

from snakeoil.translate import USAGE, main

if sys.argv[1:2] == ["translate"]:
    # the SysML text is UTF-8 on every machine, whatever the locale says
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main(sys.argv[2:], stdout=sys.stdout, stderr=sys.stderr))
print(USAGE, file=sys.stderr)
raise SystemExit(2)
