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


def requirement[C: type](*, id: str) -> Callable[[C], C]:
    """Mark a class as a requirement of the model.

    `id` becomes the short name in the SysML text. The reader looks for the
    marker `__snakeoil_requirement__`; the class itself is returned unchanged.
    """

    def decorate(cls: C) -> C:
        cls.__snakeoil_requirement__ = id  # type: ignore[attr-defined]
        return cls

    return decorate


def implies(a: bool, b: bool) -> bool:
    """Implication: false only if a is true and b is false (REQ-LIB-010)."""
    return (not a) or b


def always(p: bool) -> bool:
    """The property that p holds in every state (REQ-LIB-011); returns p."""
    return p


__all__ = [
    "In",
    "Out",
    "Part",
    "Port",
    "always",
    "attribute",
    "implies",
    "port",
    "requirement",
]
