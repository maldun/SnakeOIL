# SPDX-License-Identifier: MPL-2.0
"""The connecting forms of the structure reader (N-2.1, G-CONNECT.VALUE).

So far: the value a member has so that its name exists in Python.
"""

import ast


def is_own_value(value: ast.expr | None, type_name: str) -> bool:
    """`T()` on a member of type T: a call of its own class without arguments.

    Such a value says nothing about the model (REQ-SYN-070, 071); any other value is
    left to the caller, which reports it (REQ-DGN-040).
    """
    return (
        isinstance(value, ast.Call)
        and isinstance(value.func, ast.Name)
        and value.func.id == type_name
        and not value.args
        and not value.keywords
    )
