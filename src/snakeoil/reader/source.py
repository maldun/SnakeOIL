# SPDX-License-Identifier: LGPL-3.0-or-later
"""Names for problems found in the syntax tree: what the author wrote, not the tree's class."""

import ast

LIMIT = 40


def source_name(node: ast.AST) -> str:
    """The name of a class, function or target, else the source text, cut at LIMIT."""
    name = getattr(node, "name", None)
    if isinstance(name, str):
        return name
    if isinstance(node, ast.Expr):
        node = node.value
    try:
        text = " ".join(ast.unparse(node).split())
    except (ValueError, RecursionError):  # pragma: no cover
        return type(node).__name__
    return text if len(text) <= LIMIT else text[: LIMIT - 3] + "..."


def decorator_text(node: ast.expr) -> str:
    """A decorator as written, without its arguments: `final`, `snakeoil.private`."""
    return source_name(node.func if isinstance(node, ast.Call) else node)


def written_name(node: ast.expr) -> str | None:
    """The name of a decorator written as a plain name; None for `a.b` and the like.

    Only the plain form is defined, except where a requirement says more (REQ-SRD-109).
    """
    target = node.func if isinstance(node, ast.Call) else node
    return target.id if isinstance(target, ast.Name) else None
