# SPDX-License-Identifier: MPL-2.0
"""Constants of the overlay."""

import builtins
from typing import Final

import snakeoil

USAGE: Final = "usage: python -m snakeoil.overlay [--pdb] MODEL.pyoil"

HEADER: Final = (
    "# Made by the SnakeOIL overlay from {source}. Do not edit: run it again.\n"
)
HEADER_START: Final = "# Made by the SnakeOIL overlay from "

# names a built definition must not take: it would hide what the plain model needs
TAKEN: Final = frozenset(snakeoil.__all__) | frozenset(dir(builtins))

SCALAR_TYPES: Final = (bool, int, float, str)

# calls that leave nothing behind when they run, so building code would lose them
UNSEEN_CALLS: Final = frozenset({"comment", "doc", "public_import"})

# marks of the vocabulary that a built class carries, in the order they are written
MARKS: Final = ("abstract", "private", "public", "usage")

LANGUAGE_CALLS: Final = (
    "comment",
    "connect",
    "doc",
    "flow",
    "public_import",
    "satisfy",
    "ref",
)
