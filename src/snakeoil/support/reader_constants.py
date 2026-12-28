# SPDX-License-Identifier: MPL-2.0
"""Constants of the package (A-54, REQ-NFR code standard)."""

import ast
import operator
from collections.abc import Callable
from types import MappingProxyType
from typing import Any, Final

SCALARS: Final = ("int", "float", "bool", "str")

# The names of the SysML library ScalarValues for the scalars (REQ-LIB-030).
SCALAR_ALIASES: Final = MappingProxyType(
    {"Integer": "int", "Real": "float", "Boolean": "bool", "String": "str"}
)

# The scalar a scalar specializes, as Integer specializes Real in SysML (REQ-DGN-035).
SCALAR_BASES: Final = MappingProxyType({"int": "float"})

ALLOWED_MODULES: Final = (
    "snakeoil",
    "typing",
    "__future__",
)  # imports that are no warning

# The decorators each kind of class defines (REQ-SRD-109). A kind that is not listed here
# is not checked: it is reported as unsupported, or another reader checks it.
CLASS_DECORATORS: Final = MappingProxyType(
    {
        "part": ("abstract", "private", "public"),
        "attribute": ("private", "public"),
        "portdef": ("private", "public"),
        "context": ("usage",),
        "unit": (),
        "action": (),
        "requirement": (),
        "derivation": (),
    }
)

# `snakeoil.lib.<module>`: the parts of a dotted import of the library.
LIBRARY_IMPORT_PARTS: Final = 3

# The operators of a constant expression as a requirement value (REQ-SYN-063).
CONSTANT_ARITHMETIC: Final[MappingProxyType[type, Callable[[Any, Any], Any]]] = (
    MappingProxyType(
        {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
        }
    )
)
CONSTANT_COMPARISONS: Final[MappingProxyType[type, Callable[[Any, Any], Any]]] = (
    MappingProxyType(
        {
            ast.Eq: operator.eq,
            ast.NotEq: operator.ne,
            ast.Lt: operator.lt,
            ast.LtE: operator.le,
            ast.Gt: operator.gt,
            ast.GtE: operator.ge,
        }
    )
)

# the kinds of values that a formula tells apart (REQ-DGN-047)
NUMBER: Final = "a number"
TEXT: Final = "a text"
TRUTH: Final = "a truth value"
KIND_OF_SCALAR: Final = MappingProxyType(
    {"int": NUMBER, "float": NUMBER, "str": TEXT, "bool": TRUTH}
)
