# SPDX-License-Identifier: LGPL-3.0-or-later
"""The numbers the OMG pilot can read."""

MAX_INTEGER = (
    2**31 - 1
)  # the pilot reads an integer literal as 32 bit, without its sign
PILOT_INTEGERS = f"the integers the pilot reads ({-MAX_INTEGER} to {MAX_INTEGER})"


def outside_pilot_range(value: object) -> bool:
    """True for an integer the pilot cannot read; floats are read as they are."""
    return isinstance(value, int) and abs(value) > MAX_INTEGER
