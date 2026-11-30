# SPDX-License-Identifier: LGPL-3.0-or-later
"""Library members of SysML that a model imports (REQ-LIB-030).

One module per SysML library package: `isq` is `ISQ`, `scalar_values` is `ScalarValues`. A name
is added when an example needs it; the reader knows the packages from `LIBRARY_PACKAGES` and the
members from the stubs, read as syntax (REQ-SRD-087).
"""

import ast
from functools import cache
from pathlib import Path

LIBRARY_PACKAGES: dict[str, str] = {"isq": "ISQ", "scalar_values": "ScalarValues"}


@cache
def library_members(module: str) -> frozenset[str]:
    """The classes and type aliases the stub of a library module defines."""
    tree = ast.parse((Path(__file__).parent / f"{module}.py").read_text("utf-8"))
    return frozenset(
        s.name.id if isinstance(s, ast.TypeAlias) else s.name
        for s in tree.body
        if isinstance(s, ast.ClassDef)
        or (isinstance(s, ast.TypeAlias) and isinstance(s.name, ast.Name))
    )
