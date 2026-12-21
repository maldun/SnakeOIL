from snakeoil.support.constants import MAX_INTEGER

# SPDX-License-Identifier: MPL-2.0
"""The numbers the OMG pilot can read."""


def outside_pilot_range(value: object) -> bool:
    """True for an integer the pilot cannot read; floats are read as they are."""
    return isinstance(value, int) and abs(value) > MAX_INTEGER
