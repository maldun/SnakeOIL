# SPDX-License-Identifier: MPL-2.0
"""Entry point: python -m snakeoil.overlay [--pdb] MODEL.pyoil"""

import sys

from snakeoil.overlay.build import main

raise SystemExit(main(sys.argv[1:], stderr=sys.stderr))
