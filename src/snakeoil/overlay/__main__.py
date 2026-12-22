# SPDX-License-Identifier: MPL-2.0
"""Entry point: python -P -m snakeoil.overlay [options] MODEL.pyoil (see `options.py`)

`-P` keeps the current folder off Python's search path. Without it, a file such as
`json.py` in the folder where the command is given runs outside the box.
"""

import sys

from snakeoil.overlay.build import main

raise SystemExit(main(sys.argv[1:], stderr=sys.stderr, stdin=sys.stdin))
