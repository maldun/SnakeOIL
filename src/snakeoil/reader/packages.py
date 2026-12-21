# SPDX-License-Identifier: MPL-2.0
"""Package forms of a model: imports, aliases, comments, documentation (N-2.1, slice 8).

Imports of `snakeoil.lib` become imports of the SysML library; `Name = Target` is an alias;
`comment(...)` and `doc(...)` are comments and documentation (REQ-SRD-071 to REQ-SRD-086).
Nothing is evaluated: the reader looks at the syntax only.
"""

import ast
from collections.abc import Sequence
from typing import Protocol

from snakeoil.lib import library_members
from snakeoil.model import AliasDecl, CommentDecl, ImportDecl, StructureModel
from snakeoil.support.constants import LIBRARY_PACKAGES
from snakeoil.support.reader_constants import LIBRARY_IMPORT_PARTS
from snakeoil.support.source import doc_lines


class Report(Protocol):
    def __call__(
        self, node: ast.AST, name: str, message: str, kind: str = "error"
    ) -> None: ...


def _call_name(node: ast.expr) -> str:
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        return node.func.id
    return ""


def _claims_assignment(statement: ast.Assign) -> bool:
    """`name = other`, `name = module.other` or `name = comment(...)`."""
    if len(statement.targets) != 1 or not isinstance(statement.targets[0], ast.Name):
        return False
    value = statement.value
    return isinstance(value, ast.Name | ast.Attribute) or _call_name(value) == "comment"


class PackageReader:
    """Reads the package forms of one file; problems go to `report(node, name, message)`."""

    def __init__(self, report: Report) -> None:
        self.report = report
        self.modules: dict[str, str] = {}  # module alias -> library module
        self.imported: dict[str, ImportDecl] = {}  # imported name -> its import
        self.names: set[str] = (
            set()
        )  # names of definitions, set by the structure reader
        self.defined_at: dict[str, int] = {}  # definition name -> line, set by the same
        self.aliases: dict[str, AliasDecl] = {}
        self.alias_lines: dict[
            str, int
        ] = {}  # every alias of the file -> its first line
        self.comment_names: set[str] = set()
        # part usages and contexts whose SysML name is written in lower case: no target
        self.hidden: set[str] = set()
        self.lowered: set[str] = set()

    # --- which statements belong here (the structure reader skips them) -----------------

    def claims(self, statement: ast.stmt) -> bool:
        if isinstance(statement, ast.ImportFrom):
            return (statement.module or "").split(".")[:2] == ["snakeoil", "lib"]
        if isinstance(statement, ast.Import):
            return any(a.name.startswith("snakeoil.lib") for a in statement.names)
        if isinstance(statement, ast.Expr):
            return _call_name(statement.value) in {"public_import", "comment", "doc"}
        return isinstance(statement, ast.Assign) and _claims_assignment(statement)

    def scan_aliases(self, tree: ast.Module) -> None:
        """Note every alias of the file first: an alias is no type name (REQ-SRD-092)."""
        for statement in tree.body:
            if (
                isinstance(statement, ast.Assign)
                and self.claims(statement)
                and not isinstance(statement.value, ast.Call)
            ):
                target = statement.targets[0]
                assert isinstance(target, ast.Name)
                self.alias_lines.setdefault(target.id, statement.lineno)

    def later(self, name: str, line: int) -> int | None:
        """The line of a definition or alias named `name` below `line`, if there is one."""
        found = self.defined_at.get(name)
        if found is None and name not in self.aliases:
            found = self.alias_lines.get(name)
        return found if found is not None and found > line else None

    def report_later(self, statement: ast.stmt, name: str, what: str) -> bool:
        """Report a name defined further down (REQ-SRD-091); True if it was reported."""
        line = self.later(name, statement.lineno)
        if line is None:
            return False
        self.report(
            statement,
            name,
            f"{what} names '{name}', which is defined later (line {line}): define it above",
        )
        return True

    def taken(self, name: str) -> bool:
        return (
            name
            in (
                self.names | set(self.imported) | set(self.aliases) | self.comment_names
            )
            or (name[:1].lower() + name[1:]) in self.lowered
        )

    def report_hidden(self, statement: ast.stmt, name: str, what: str) -> bool:
        """A context or an upper-case usage is written in lower case: no alias or comment target."""
        if name not in self.hidden:
            return False
        self.report(
            statement,
            name,
            f"{what} names '{name}', a part usage that is written in lower case: name a definition",
        )
        return True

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
        module: str = node.module or ""
        parts = module.split(".")
        if len(parts) == 2:  # from snakeoil.lib import isq
            self.library_modules(node)
            return
        package = self.library_package(node, parts)
        if package is None:
            return
        for alias in node.names:
            declaration = self.library_member(node, alias, parts[2], package)
            if declaration is not None:
                model.imports.append(declaration)
                self.imported[alias.name] = declaration

    def library_package(self, node: ast.ImportFrom, parts: Sequence[str]) -> str | None:
        """The package of `from snakeoil.lib.<module> import ...`; None after a report."""
        if len(parts) == LIBRARY_IMPORT_PARTS:
            return self.package_of(node, parts[2])
        self.report(node, node.module or "", "unsupported import of snakeoil.lib")
        return None

    def library_modules(self, node: ast.ImportFrom) -> None:
        """`from snakeoil.lib import isq`: the modules that are named."""
        for alias in node.names:
            if alias.name == "*":
                self.report(node, "*", "unsupported import of snakeoil.lib: *")
            elif self.package_of(node, alias.name) is not None:
                self.modules[alias.asname or alias.name] = alias.name

    def library_member(
        self, node: ast.ImportFrom, alias: ast.alias, module: str, package: str
    ) -> ImportDecl | None:
        """One imported library member; None after reporting a problem."""
        if alias.asname or alias.name == "*":
            self.report(
                node, alias.name, "import the name of a library member as it is"
            )
            return None
        if alias.name not in library_members(module):
            self.report(
                node,
                alias.name,
                f"'{alias.name}' is no member of the library module '{module}'",
            )
            return None
        return ImportDecl(package, alias.name, node.lineno)

    def module_import(self, node: ast.Import) -> None:
        for alias in node.names:
            parts = alias.name.split(".")
            if parts[:2] != ["snakeoil", "lib"]:
                continue
            if len(parts) != LIBRARY_IMPORT_PARTS or alias.asname is None:
                self.report(
                    node, alias.name, "write `import snakeoil.lib.<module> as <name>`"
                )
                continue
            if self.package_of(node, parts[2]) is not None:
                self.modules[alias.asname] = parts[2]

    # --- names in annotations and alias targets -----------------------------------------

    def qualified(self, node: ast.expr, context: str) -> str | None:
        """`isq.TorqueValue` as `ISQ::TorqueValue`; None after reporting a problem."""
        if not (isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name)):
            self.report(
                node,
                context,
                f"'{ast.unparse(node)}' in '{context}' is no library member: write <module>.<name>",
            )
            return None
        module = self.modules.get(node.value.id)
        if module is None:
            self.report(
                node,
                node.value.id,
                f"unknown module '{node.value.id}' in '{context}'",
            )
            return None
        if node.attr not in library_members(module):
            self.report(
                node,
                node.attr,
                f"'{node.attr}' in '{context}' is no member of the library module '{module}'",
            )
            return None
        return f"{LIBRARY_PACKAGES[module]}::{node.attr}"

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
        if about is not None and (
            self.report_later(statement, about, "comment")
            or self.report_hidden(statement, about, "comment")
        ):
            return
        if name is not None:
            self.comment_names.add(name)
        self.place_comment(statement, text, about, name, model)

    def place_comment(
        self,
        statement: ast.stmt,
        text: list[str],
        about: str | None,
        name: str | None,
        model: StructureModel,
    ) -> None:
        """A comment goes to the model, to the alias it is about, or to a problem."""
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
            self.document_alias(statement, about, text)
        elif about is None or not self.report_later(statement, about, "doc"):
            self.report(
                statement,
                about or "doc",
                'doc(...) is for an alias: write `doc("text", about=<alias>)`',
            )

    def document_alias(self, statement: ast.stmt, about: str, text: list[str]) -> None:
        """`doc("text", about=<alias>)`: the later text of an alias is kept."""
        alias = self.aliases[about]
        if alias.doc:
            self.report(
                statement,
                about,
                f"alias '{about}' already has documentation: the later text is kept",
                "warning",
            )
        alias.doc = text

    def named_goal(self, statement: ast.Assign, name: str, target: str) -> str | None:
        """The goal of `name = target`: a text, "" after a report, None if unknown."""
        if self.report_later(
            statement, target, f"alias '{name}'"
        ) or self.report_hidden(statement, target, f"alias '{name}'"):
            return ""
        if target in self.imported:
            declaration = self.imported[target]
            return f"{declaration.package}::{declaration.name}"
        if target in self.names | set(self.aliases):
            return target
        return None

    def alias_goal(
        self, statement: ast.Assign, name: str, value: ast.expr
    ) -> str | None:
        """What the alias `name = value` stands for; None after reporting a problem."""
        if isinstance(value, ast.Name):
            found = self.named_goal(statement, name, value.id)
            if found is not None:
                return found or None
        if isinstance(value, ast.Attribute):
            return self.qualified(value, name)
        shown = value.id if isinstance(value, ast.Name) else ast.unparse(value)
        self.report(
            statement,
            name,
            f"alias '{name}': '{shown}' is no definition of the model and no library member",
        )
        return None

    def assignment(self, statement: ast.Assign, model: StructureModel) -> None:
        target = statement.targets[0]
        assert isinstance(target, ast.Name)
        value = statement.value
        if isinstance(value, ast.Call):  # Name = comment("...")
            if self.taken(target.id):
                self.report(
                    statement,
                    target.id,
                    f"the comment name '{target.id}' is already used",
                )
                return
            self.comment(statement, value, model, target.id)
            return
        if self.taken(target.id):
            self.report(
                statement, target.id, f"the alias name '{target.id}' is already used"
            )
            return
        goal = self.alias_goal(statement, target.id, value)
        if goal is None:
            return
        alias = AliasDecl(target.id, goal, statement.lineno)
        self.aliases[target.id] = alias
        model.aliases.append(alias)
