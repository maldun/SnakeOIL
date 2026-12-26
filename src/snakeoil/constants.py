# SPDX-License-Identifier: MPL-2.0
"""Constants of the package (A-54, REQ-NFR code standard)."""

from collections.abc import Mapping
from types import MappingProxyType
from typing import Final

# Names the SysML libraries already use for inherited members. Found in round 03
# (`start` of StateAction, `self`); more are expected from later models (VAL-003).
RESERVED_NAMES: Final[frozenset[str]] = frozenset({"start", "self"})

KINDS: Final = ("error", "warning")

USAGE: Final = (
    "usage: python -m snakeoil translate MODEL.pyoil [-o OUT.sysml] "
    "[--max-parts N] [--recursion-limit N]"
)

# the limits of the translator (A-78)
MAX_PARTS: Final = 10_000  # of a written-out constraint, if nothing else is said
LOWEST_LIMITS: Final[Mapping[str, int]] = MappingProxyType(
    {"max_parts": 1, "recursion": 1000}
)
HIGHEST_LIMIT: Final = 2**31 - 1  # Python takes no larger recursion limit

SUFFIX: Final = ".pyoil"  # of a model file

LANGUAGE: Final = "snakeoil"  # the module of the language itself

OTHER_MODULES: Final = ("typing", "__future__")  # imports the readers know and skip
