# SPDX-License-Identifier: MPL-2.0
"""Entry point: python -m snakeoil.refcheck check|fetch|corpus ..."""

import sys

from snakeoil.refcheck.cli import main

raise SystemExit(main(sys.argv[1:]))
