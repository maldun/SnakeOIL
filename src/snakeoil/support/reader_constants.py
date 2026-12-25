# SPDX-License-Identifier: MPL-2.0
"""Constants of the package (A-54, REQ-NFR code standard)."""

from types import MappingProxyType
from typing import Final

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
