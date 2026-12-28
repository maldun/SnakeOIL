# SPDX-License-Identifier: MPL-2.0
"""Which value types fit which, as in SysML (REQ-DGN-035).

A type fits itself and the types it specializes. The table maps a type name to the one
it specializes; a type of the model that specializes nothing maps to itself.
"""

from collections.abc import Mapping

from snakeoil.support.reader_constants import SCALAR_ALIASES, SCALAR_BASES


def _name(written: str, bases: Mapping[str, str]) -> str:
    """The bare name; a library scalar is the Python type it stands for."""
    bare = written.rsplit("::", 1)[-1]
    return bare if bare in bases else SCALAR_ALIASES.get(bare, bare)


def fits(source: str, target: str, bases: Mapping[str, str]) -> bool:
    """Whether a value of the source type is one of the target type.

    Example: `int` fits `float`, `float` does not fit `int`.

    Args:
        source: the type of the value, as the structure model names it.
        target: the type it is to fit.
        bases: the types of the model and the type each specializes.
    """
    wanted = _name(target, bases)
    current = _name(source, bases)
    seen: set[str] = set()
    while current not in seen:
        if current == wanted:
            return True
        seen.add(current)
        base = bases.get(current, SCALAR_BASES.get(current, current))
        current = _name(base, bases)
    return False
