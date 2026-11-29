# SPDX-License-Identifier: LGPL-3.0-or-later
"""Package forms of a model: imports, aliases, comments, documentation (N-2.1, slice 8).

Imports of `snakeoil.lib` become imports of the SysML library; `Name = Target` is an alias;
`comment(...)` and `doc(...)` are comments and documentation (REQ-SRD-071 to REQ-SRD-086).
Nothing is evaluated: the reader looks at the syntax only.
"""

import ast
import inspect
from collections.abc import Callable

from snakeoil.lib import LIBRARY_PACKAGES
from snakeoil.model import AliasDecl, CommentDecl, ImportDecl, StructureModel

Report = Callable[[ast.AST, str, str], None]


def doc_lines(text: str | None) -> list[str]:
    """The lines of a docstring as the reader gives them: cleaned, none for blank text."""
    if text is None or not text.strip():
        return []
    return inspect.cleandoc(text).splitlines()


def _call_name(node: ast.expr) -> str:
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        return node.func.id
    return ""


class PackageReader:
    """Reads the package forms of one file; problems go to `report(node, name, message)`."""

    def __init__(self, report: Report) -> None:
        self.report = report
        self.modules: dict[str, str] = {}  # module alias -> SysML package
        self.imported: dict[str, ImportDecl] = {}  # imported name -> its import
        self.names: set[str] = (
            set()
        )  # names of definitions, set by the structure reader
        self.aliases: dict[str, AliasDecl] = {}

    # --- which statements belong here (the structure reader skips them) -----------------

    def claims(self, statement: ast.stmt) -> bool:
        if isinstance(statement, ast.ImportFrom):
            return (statement.module or "").split(".")[:2] == ["snakeoil", "lib"]
        if isinstance(statement, ast.Import):
            return any(a.name.startswith("snakeoil.lib") for a in statement.names)
        if isinstance(statement, ast.Expr):
            return _call_name(statement.value) in {"public_import", "comment", "doc"}
        if isinstance(statement, ast.Assign):
            if len(statement.targets) != 1 or not isinstance(
                statement.targets[0], ast.Name
            ):
                return False
            value = statement.value
            return isinstance(value, ast.Name | ast.Attribute) or (
                _call_name(value) == "comment"
            )
        return False

    # --- imports ------------------------------------------------------------------------

    def read_imports(self, tree: ast.Module, model: StructureModel) -> None:
        for statement in tree.body:
            if isinstance(statement, ast.ImportFrom) and self.claims(statement):
                self.from_import(statement, model)
            elif isinstance(statement, ast.Import) and self.claims(statement):
                self.module_import(statement)

    def package_of(self, node: ast.stmt, module: str) -> str | None:
        package = LIBRARY_PACKAGES.get(module)
        if package is None:
            self.report(
                node, module, f"unknown library module '{module}' of snakeoil.lib"
            )
        return package

    def from_import(self, node: ast.ImportFrom, model: StructureModel) -> None:
        parts = (node.module or "").split(".")
        if len(parts) == 2:  # from snakeoil.lib import isq
            for alias in node.names:
                package = self.package_of(node, alias.name)
                if package is not None:
                    self.modules[alias.asname or alias.name] = package
            return
        package = self.package_of(node, parts[2]) if len(parts) == 3 else None
        if package is None:
            if len(parts) != 3:
                self.report(
                    node, node.module or "", "unsupported import of snakeoil.lib"
                )
            return
        for alias in node.names:
            if alias.asname or alias.name == "*":
                self.report(
                    node, alias.name, "import the name of a library member as it is"
                )
                continue
            declaration = ImportDecl(package, alias.name, node.lineno)
            model.imports.append(declaration)
            self.imported[alias.name] = declaration

    def module_import(self, node: ast.Import) -> None:
        for alias in node.names:
            parts = alias.name.split(".")
            if parts[:2] != ["snakeoil", "lib"]:
                continue
            if len(parts) != 3 or alias.asname is None:
                self.report(
                    node, alias.name, "write `import snakeoil.lib.<module> as <name>`"
                )
                continue
            package = self.package_of(node, parts[2])
            if package is not None:
                self.modules[alias.asname] = package

    # --- names in annotations and alias targets -----------------------------------------

    def qualified(self, node: ast.expr, context: str) -> str | None:
        """`isq.TorqueValue` as `ISQ::TorqueValue`; None after reporting an unknown module alias."""
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
            package = self.modules.get(node.value.id)
            if package is None:
                self.report(
                    node,
                    node.value.id,
                    f"unknown module '{node.value.id}' in '{context}'",
                )
                return None
            return f"{package}::{node.attr}"
        return None

    # --- aliases, comments, documentation (after the definitions are read) --------------

    def read_statements(self, tree: ast.Module, model: StructureModel) -> None:
        for statement in tree.body:
            if isinstance(statement, ast.Expr):
                self.expression(statement, model)
            elif isinstance(statement, ast.Assign) and self.claims(statement):
                self.assignment(statement, model)

    def expression(self, statement: ast.Expr, model: StructureModel) -> None:
        name = _call_name(statement.value)
        call = statement.value
        if not isinstance(call, ast.Call):
            return
        if name == "public_import":
            self.make_public(statement, call)
        elif name == "comment":
            self.comment(statement, call, model, None)
        elif name == "doc":
            self.documentation(statement, call)

    def make_public(self, statement: ast.stmt, call: ast.Call) -> None:
        names = [a.id for a in call.args if isinstance(a, ast.Name)]
        if call.keywords or len(names) != len(call.args) or not names:
            self.report(
                statement, "public_import", "public_import takes the names of imports"
            )
            return
        for name in names:
            if name in self.imported:
                self.imported[name].public = True
            else:
                self.report(
                    statement,
                    name,
                    f"public_import names '{name}', which is no import of snakeoil.lib",
                )

    def text_of(self, statement: ast.stmt, call: ast.Call) -> list[str] | None:
        first = call.args[0] if len(call.args) == 1 else None
        if isinstance(first, ast.Constant) and isinstance(first.value, str):
            return doc_lines(first.value) or [""]
        self.report(
            statement,
            _call_name(call),
            f"{_call_name(call)} takes one string literal as its text",
        )
        return None

    def about_of(self, statement: ast.stmt, call: ast.Call) -> tuple[bool, str | None]:
        """(ok, name given as about=); `about` must be the only keyword."""
        if not call.keywords:
            return True, None
        keyword = call.keywords[0]
        if (
            len(call.keywords) == 1
            and keyword.arg == "about"
            and isinstance(keyword.value, ast.Name)
        ):
            return True, keyword.value.id
        self.report(
            statement, _call_name(call), "write `about=<name>` with a name of the model"
        )
        return False, None

    def comment(
        self,
        statement: ast.stmt,
        call: ast.Call,
        model: StructureModel,
        name: str | None,
    ) -> None:
        text = self.text_of(statement, call)
        ok, about = self.about_of(statement, call)
        if text is None or not ok:
            return
        if about is None:
            model.comments.append(CommentDecl(text, statement.lineno, name))
        elif about in self.aliases:
            self.aliases[about].comments.append(text)
        elif about in self.names:
            model.comments.append(CommentDecl(text, statement.lineno, name, about))
        else:
            self.report(
                statement,
                about,
                f"comment is about '{about}', which is nothing in the model",
            )

    def documentation(self, statement: ast.stmt, call: ast.Call) -> None:
        text = self.text_of(statement, call)
        ok, about = self.about_of(statement, call)
        if text is None or not ok:
            return
        if about is not None and about in self.aliases:
            self.aliases[about].doc = text
        else:
            self.report(
                statement,
                about or "doc",
                'doc(...) is for an alias: write `doc("text", about=<alias>)`',
            )

    def assignment(self, statement: ast.Assign, model: StructureModel) -> None:
        target = statement.targets[0]
        assert isinstance(target, ast.Name)
        value = statement.value
        if isinstance(value, ast.Call):  # Name = comment("...")
            self.comment(statement, value, model, target.id)
            return
        known = self.names | set(self.imported) | set(self.aliases)
        if target.id in known:
            self.report(
                statement, target.id, f"the alias name '{target.id}' is already used"
            )
            return
        if isinstance(value, ast.Name) and value.id in self.imported:
            declaration = self.imported[value.id]
            goal: str | None = f"{declaration.package}::{declaration.name}"
        elif isinstance(value, ast.Name) and value.id in self.names | set(self.aliases):
            goal = value.id
        elif isinstance(value, ast.Attribute):
            goal = self.qualified(value, target.id)
        else:
            shown = value.id if isinstance(value, ast.Name) else ast.unparse(value)
            self.report(
                statement,
                target.id,
                f"alias '{target.id}': '{shown}' is no definition of the model and no library member",
            )
            return
        if goal is None:
            return
        alias = AliasDecl(target.id, goal, statement.lineno)
        self.aliases[target.id] = alias
        model.aliases.append(alias)
