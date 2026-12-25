# SPDX-License-Identifier: MPL-2.0
"""Which calls in a file are calls of `snakeoil.limits` (REQ-DGN-030).

A name like `limits` or `so` can mean something else at the place of a call: a function
of the author, a parameter, a local name. The names are resolved as Python does it,
from the syntax tree alone.
"""

import ast
from collections.abc import Iterator

from snakeoil.constants import LANGUAGE

# name in the file -> how a call of `limits` through it is written: `so` -> `so.limits`
type Meanings = dict[str, str]

_FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)
_COMPREHENSIONS = (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)


def library_calls(tree: ast.Module) -> list[ast.Call]:
    """The calls of `snakeoil.limits`, in source order."""
    # a function runs later: it sees what the whole file leaves a name with
    last = _Walk({}).module(tree)
    walk = _Walk(last)
    walk.module(tree)
    return sorted(walk.found, key=lambda call: (call.lineno, call.col_offset))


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


def _scope_names(body: list[ast.stmt]) -> set[str]:
    """The names bound anywhere in a function or class body."""
    names, waiting = set[str](), list[ast.AST](body)
    while waiting:
        node = waiting.pop()
        names.update(_bound(node))
        waiting += _inside(node)
    return names


def _declared(body: list[ast.stmt], kind: type[ast.Global | ast.Nonlocal]) -> set[str]:
    nodes = (node for statement in body for node in ast.walk(statement))
    return {name for node in nodes if isinstance(node, kind) for name in node.names}


def _without(meanings: Meanings, names: set[str]) -> Meanings:
    return {name: call for name, call in meanings.items() if name not in names}


def _in_order(node: ast.AST) -> list[ast.AST]:
    """The children, the value first: it is evaluated before the target is bound."""
    if isinstance(node, ast.AnnAssign) and node.value is None:
        return [node.annotation]  # binds nothing
    children = list(ast.iter_child_nodes(node))
    first = getattr(node, "value", None) or getattr(node, "iter", None)
    return sorted(children, key=lambda child: child is not first)


class _Walk:
    """One pass over a file; `last` is what the top level leaves each name with."""

    def __init__(self, last: Meanings) -> None:
        self.last = last
        self.found: list[ast.Call] = []

    def module(self, tree: ast.Module) -> Meanings:
        """What the names mean after the last statement; collects the calls."""
        now: Meanings = {}
        for statement in tree.body:
            if isinstance(statement, ast.Import | ast.ImportFrom):
                now = _without(now, set(_imported_names(statement)))
                now |= _library_names(statement)
            else:
                self.visit(statement, now, self.last)
        return now

    def visit(self, node: ast.AST, here: Meanings, around: Meanings) -> None:
        """`here` holds at this place, `around` in a function defined at this place."""
        if isinstance(node, _FUNCTIONS):
            self.function(node, here, around)
        elif isinstance(node, ast.ClassDef):
            self.class_(node, here, around)
        elif isinstance(node, _COMPREHENSIONS):
            self.comprehension(node, here, around)
        else:
            self.call(node, here)
            for child in _in_order(node):
                self.visit(child, here, around)
        for name in _bound(node):
            here.pop(name, None)

    def call(self, node: ast.AST, here: Meanings) -> None:
        if isinstance(node, ast.Call):
            text = _dotted(node.func)
            if text and here.get(text.partition(".")[0]) == text:
                self.found.append(node)

    def function(
        self,
        node: ast.FunctionDef | ast.AsyncFunctionDef | ast.Lambda,
        here: Meanings,
        around: Meanings,
    ) -> None:
        body: list[ast.stmt] = (
            [ast.Expr(node.body)] if isinstance(node, ast.Lambda) else node.body
        )
        for child in ast.iter_child_nodes(node):  # decorators, defaults, annotations
            if child is not node.body and child not in body:
                self.visit(child, here, around)
        arguments = (a for a in ast.walk(node.args) if isinstance(a, ast.arg))
        local = {a.arg for a in arguments} | _scope_names(body)
        outer = _declared(body, ast.Global)
        inner = _without(around, local - outer - _declared(body, ast.Nonlocal))
        inner |= {name: call for name, call in self.last.items() if name in outer}
        for statement in body:
            self.visit(statement, inner, inner.copy())

    def class_(self, node: ast.ClassDef, here: Meanings, around: Meanings) -> None:
        for child in ast.iter_child_nodes(node):  # decorators, bases, keywords
            if child not in node.body:
                self.visit(child, here, around)
        inner = _without(here, _scope_names(node.body))
        for statement in node.body:
            self.visit(statement, inner, around)

    def comprehension(self, node: ast.expr, here: Meanings, around: Meanings) -> None:
        targets = {
            name.id
            for part in ast.walk(node)
            if isinstance(part, ast.comprehension)
            for name in ast.walk(part.target)
            if isinstance(name, ast.Name)
        }
        inner = _without(here, targets)
        for child in ast.iter_child_nodes(node):
            self.visit(child, inner, around)
