# SPDX-License-Identifier: MPL-2.0
"""Names through a module: `so.Part` and `e.Engine` become `Part` and `Engine` (FR-23).

The syntax tree is changed before the readers see it, so a model written with module
names is read exactly like one with the names imported singly. Places in the source
stay as they are.
"""

import ast
from collections.abc import Callable, Iterable

Resolve = Callable[[ast.Attribute, str], None]
"""Checks the name `node.attr` of the module and notes its use; raises if it is wrong."""


def _parameters(arguments: ast.arguments) -> set[str]:
    plain = [*arguments.posonlyargs, *arguments.args, *arguments.kwonlyargs]
    extra = [a for a in (arguments.vararg, arguments.kwarg) if a is not None]
    return {a.arg for a in [*plain, *extra]}


class ModuleNames(ast.NodeTransformer):
    """Replaces `<module>.<name>` by `<name>`, except where the module name is hidden."""

    def __init__(self, modules: dict[str, str], resolve: Resolve) -> None:
        self.modules = modules  # name in this file -> module
        self.resolve = resolve
        self.hidden: frozenset[str] = frozenset()

    def visit_Attribute(self, node: ast.Attribute) -> ast.AST:
        base = node.value
        if (
            isinstance(base, ast.Name)
            and base.id in self.modules
            and base.id not in self.hidden
        ):
            self.resolve(node, self.modules[base.id])
            return ast.copy_location(ast.Name(node.attr, node.ctx), node)
        return self.generic_visit(node)

    def inner(self, nodes: Iterable[ast.AST], names: set[str]) -> list[ast.AST]:
        """Visit the nodes of a body in which `names` hide module names."""
        outer, self.hidden = self.hidden, self.hidden | names
        done = [self.visit(n) for n in nodes]
        self.hidden = outer
        return done

    def visit_ClassDef(self, node: ast.ClassDef) -> ast.AST:
        nested = {n.name for n in node.body if isinstance(n, ast.ClassDef)}
        body = self.inner(node.body, nested)
        node.body = []
        self.generic_visit(node)
        node.body = [n for n in body if isinstance(n, ast.stmt)]
        return node

    def visit_FunctionDef(self, node: ast.FunctionDef) -> ast.AST:
        body = self.inner(node.body, _parameters(node.args))
        node.body = []
        self.generic_visit(node)
        node.body = [n for n in body if isinstance(n, ast.stmt)]
        return node

    def visit_Lambda(self, node: ast.Lambda) -> ast.AST:
        (body,) = self.inner([node.body], _parameters(node.args))
        assert isinstance(body, ast.expr)
        self.visit(node.args)
        node.body = body
        return node
