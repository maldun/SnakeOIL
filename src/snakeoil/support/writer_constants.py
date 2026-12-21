# SPDX-License-Identifier: MPL-2.0
"""Constants of the package (A-54, REQ-NFR code standard)."""

from types import MappingProxyType
from typing import Final

INDENT: Final = "    "

SCALAR_TYPES: Final = MappingProxyType(
    {"int": "Integer", "float": "Real", "bool": "Boolean", "str": "String"}
)

IMPORT_LINE: Final = f"{INDENT}private import RequirementDerivation::*;"

SYSML_SCALARS: Final = (
    "Integer",
    "Real",
    "Boolean",
    "String",
)  # the library of ScalarValues

CONSTRAINT_DEPTH: Final = 3  # the indent of a constraint inside a requirement
