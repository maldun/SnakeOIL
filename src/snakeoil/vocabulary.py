# SPDX-License-Identifier: LGPL-3.0-or-later
"""The names a model imports (IF-001, REQ-LIB-001 to REQ-LIB-005).

Models are valid Python: these names exist so editors and type checkers
understand a model. The translator never runs a model; it reads its syntax
tree, so nothing here has to do real work.
"""

from collections.abc import Callable

# The lower-case name is part of the language: `attribute[int]` (REQ-LIB-002).
type attribute[V] = V  # noqa: PYI042
"""Annotation of an attribute of a part: `max_safe: attribute[float]`."""


class Part:
    """Base class of the parts of a model: `class Heater(Part)`."""


class In:
    """Direction marker: the port receives."""


class Out:
    """Direction marker: the port sends."""


class Port[D, T]:
    """Annotation of a declarative port: `power_on: Port[In, bool]`."""


def port[F: Callable[..., object]](function: F) -> F:
    """Mark a method as a signature port.

    The parameters of the method are the inputs of the port, its return type is
    the output. The reader looks for the marker `__snakeoil_port__`.
    """
    function.__snakeoil_port__ = True  # type: ignore[attr-defined]
    return function


__all__ = ["In", "Out", "Part", "Port", "attribute", "port"]
