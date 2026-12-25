# SPDX-License-Identifier: MPL-2.0
"""Where a file calls `snakeoil.limits` (REQ-SYN-064, REQ-DGN-030).

Only a statement at the top level that is nothing but such a call sets limits. Its name
has to mean the library's function there: an author can have a function or a variable of
the same name. Everything here reads the syntax tree alone, without recursion.
"""

import ast
from collections.abc import Iterator

from snakeoil.constants import LANGUAGE

# name in the file -> how a call of `limits` through it is written: `so` -> `so.limits`
type Meanings = dict[str, str]


def settings_calls(tree: ast.Module) -> list[ast.Call]:
    """The calls of `snakeoil.limits` that are a top-level statement, in source order."""
    meanings: Meanings = {}
    found = list[ast.Call]()
    for statement in tree.body:
        if isinstance(statement, ast.Import | ast.ImportFrom):
            meanings = _without(meanings, set(_imported_names(statement)))
            meanings |= _library_names(statement)
            continue
        call = _setting(statement, meanings)
        if call:
            found.append(call)
        meanings = _without(meanings, _bound_by(statement))
    return found


def _setting(statement: ast.stmt, meanings: Meanings) -> ast.Call | None:
    """The call, if the statement is nothing but a call of the library's `limits`."""
    match statement:
        case ast.Expr(value=ast.Call() as call):
            text = _dotted(call.func)
            if text and meanings.get(text.partition(".")[0]) == text:
                return call
    return None


def _dotted(node: ast.expr) -> str:
    """`so.limits` as text; "" for anything but a name or `name.name`."""
    match node:
        case ast.Name(id=name):
            return name
        case ast.Attribute(value=ast.Name(id=module), attr=name):
            return f"{module}.{name}"
    return ""


def _of_library(module: str) -> bool:
    return module == LANGUAGE or module.startswith(f"{LANGUAGE}.")


def _imported_names(node: ast.Import | ast.ImportFrom) -> Iterator[str]:
    """The names an import binds to something that is not of the library."""
    for alias in node.names:
        source = node.module or "" if isinstance(node, ast.ImportFrom) else alias.name
        if alias.name != "*" and not _of_library(source):
            yield alias.asname or alias.name.partition(".")[0]


def _library_names(node: ast.Import | ast.ImportFrom) -> Meanings:
    """What an import of `snakeoil` offers `limits` as."""
    if isinstance(node, ast.Import):
        names = [a.asname or a.name for a in node.names if a.name == LANGUAGE]
        return {name: f"{name}.limits" for name in names}
    if node.module != LANGUAGE:
        return {}
    offered = [a for a in node.names if a.name in ("limits", "*")]
    return {name: name for name in (a.asname or "limits" for a in offered)}


def _bound(node: ast.AST) -> Iterator[str]:
    """The names this node itself binds."""
    match node:
        case ast.Name(id=name, ctx=ast.Store() | ast.Del()):
            yield name
        case ast.FunctionDef(name=name) | ast.AsyncFunctionDef(name=name):
            yield name
        case ast.ClassDef(name=name):
            yield name
        case ast.Import() | ast.ImportFrom():
            yield from _imported_names(node)
        case (
            ast.ExceptHandler(name=str(name))
            | ast.MatchAs(name=str(name))
            | ast.MatchStar(name=str(name))
            | ast.MatchMapping(rest=str(name))
        ):
            yield name


def _inside(node: ast.AST) -> list[ast.AST]:
    """The child nodes that belong to the same scope as the node."""
    match node:
        case ast.FunctionDef() | ast.AsyncFunctionDef() | ast.ClassDef():
            return []
        case ast.Lambda():
            return []
        case ast.comprehension(iter=source, ifs=conditions):
            return [source, *conditions]  # the target is local to the comprehension
    return list(ast.iter_child_nodes(node))


def _bound_by(statement: ast.stmt) -> set[str]:
    """The names a top-level statement binds in the module."""
    if isinstance(statement, ast.AnnAssign) and statement.value is None:
        return set()  # an annotation alone binds nothing
    names, waiting = set[str](), list[ast.AST]([statement])
    while waiting:
        node = waiting.pop()
        names.update(_bound(node))
        waiting += _inside(node)
    return names


def _without(meanings: Meanings, names: set[str]) -> Meanings:
    return {name: call for name, call in meanings.items() if name not in names}


def imported_calls(tree: ast.Module) -> frozenset[str]:
    """How `limits` can be written by the imports of the file, wherever they stand.

    No scopes are resolved: it is for a warning only.
    """
    imports = (n for n in ast.walk(tree) if isinstance(n, ast.Import | ast.ImportFrom))
    return frozenset(text for n in imports for text in _library_names(n).values())


def calls_in(node: ast.AST, names: frozenset[str]) -> Iterator[ast.Call]:
    """The calls below the node that are written as one of the names."""
    for inner in ast.walk(node):
        if isinstance(inner, ast.Call) and _dotted(inner.func) in names:
            yield inner
