# SPDX-License-Identifier: MPL-2.0
"""Constants of the package (A-54, REQ-NFR code standard)."""

from typing import Final

# Names the SysML libraries already use for inherited members. Found in round 03
# (`start` of StateAction, `self`); more are expected from later models (VAL-003).
RESERVED_NAMES: Final[frozenset[str]] = frozenset({"start", "self"})

KINDS: Final = ("error", "warning")

USAGE: Final = "usage: python -m snakeoil translate MODEL.pyoil [-o OUT.sysml]"

SUFFIX: Final = ".pyoil"  # of a model file

LANGUAGE: Final = "snakeoil"  # the module of the language itself

OTHER_MODULES: Final = ("typing", "__future__")  # imports the readers know and skip
