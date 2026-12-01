# SPDX-License-Identifier: LGPL-3.0-or-later
"""Derivation forms of a model: requirement and derivation definitions, part usages, contexts.

`class R(Requirement)`, `class D(Derivation)`, `x = T(a=A())` and a class marked `@usage`
with `ref`, `satisfy` and derivation calls (N-2.1, slice 9, REQ-SRD-095 to REQ-SRD-107).
Nothing is evaluated: the reader looks at the syntax only.
"""

import ast
from typing import Protocol

from snakeoil.model import (
    ContextMember,
    ContextRef,
    DerivationDef,
    DerivationEnd,
    DerivationUse,
    RequirementDecl,
    SatisfyDecl,
    StructureModel,
    UsageContext,
    UsageDecl,
)
from snakeoil.reader.packages import doc_lines
from snakeoil.reader.source import source_name


class Host(Protocol):
    """What the structure reader gives to this reader."""

    def problem(
        self, node: ast.AST, name: str, message: str, kind: str = "error"
    ) -> None: ...


def _is_filler(statement: ast.stmt) -> bool:
    """A docstring, `...` or `pass`: no member."""
    if isinstance(statement, ast.Pass):
        return True
    return (
        isinstance(statement, ast.Expr)
        and isinstance(statement.value, ast.Constant)
        and (
            statement.value.value is Ellipsis or isinstance(statement.value.value, str)
        )
    )


def _call_of(statement: ast.stmt) -> tuple[str | None, ast.Call | None]:
    """(target name or None, the call) of `x = F(...)` or a bare `F(...)`; else (None, None)."""
    if isinstance(statement, ast.Expr) and isinstance(statement.value, ast.Call):
        return None, statement.value
    if (
        isinstance(statement, ast.Assign)
        and len(statement.targets) == 1
        and isinstance(statement.targets[0], ast.Name)
        and isinstance(statement.value, ast.Call)
    ):
        return statement.targets[0].id, statement.value
    return None, None


def _func_name(call: ast.Call) -> str:
    return call.func.id if isinstance(call.func, ast.Name) else ""


def is_usage_call(statement: ast.stmt) -> bool:
    """`x = F(...)` at module level: a part usage, well formed or not."""
    name, call = _call_of(statement)
    return (
        name is not None
        and call is not None
        and isinstance(statement, ast.Assign)
        and bool(_func_name(call))
    )


class DerivationReader:
    """Reads the derivation forms of one file; problems go to the host."""

    def __init__(self, host: Host, part_names: set[str]) -> None:
        self.host = host
        self.part_names = part_names
        self.requirements: dict[str, RequirementDecl] = {}
        self.derivations: dict[str, DerivationDef] = {}
        self.usages: dict[str, UsageDecl] = {}
        self.requirement_names: set[str] = set()

    # --- names ---------------------------------------------------------------------------

    def check_names(
        self,
        tree: ast.Module,
        mine: set[int],
        first: dict[str, int],
    ) -> set[int]:
        """The ids of the statements whose name is taken by an earlier element (REQ-SRD-107).

        `first` starts with the imports (name to line); every class and usage statement in
        source order either takes its name or, if it is one of ours (`mine`), is reported.
        """
        taken: set[int] = set()
        for statement in tree.body:
            name = getattr(statement, "name", None)
            if isinstance(statement, ast.Assign) and id(statement) in mine:
                target = statement.targets[0]
                name = target.id if isinstance(target, ast.Name) else None
            if not isinstance(name, str):
                continue
            if name not in first:
                first[name] = statement.lineno
            elif id(statement) in mine:
                message = f"the name '{name}' is already taken (line {first[name]}): use another name"
                self.host.problem(statement, name, message)
                taken.add(id(statement))
        return taken

    # --- definitions ---------------------------------------------------------------------

    def requirement(self, node: ast.ClassDef, doc: list[str]) -> None:
        """A class derived from Requirement with no member but a docstring (REQ-SRD-095, 096)."""
        if all(_is_filler(s) for s in node.body):
            self.requirements[node.name] = RequirementDecl(node.name, node.lineno, doc)
            return
        message = (
            f"'{node.name}' derives from Requirement and has a member: a requirement with a "
            "constraint is written with the requirement mark @requirement(id=...)"
        )
        self.host.problem(node, node.name, message)

    def derivation(self, node: ast.ClassDef, doc: list[str]) -> None:
        """A class derived from Derivation: one original, at least one derived end (REQ-SRD-097, 098)."""
        ends: list[DerivationEnd] = []
        problems: list[str] = []
        for statement in node.body:
            if _is_filler(statement):
                continue
            end = self.end(statement, problems)
            if end is not None:
                ends.append(end)
        kinds = [e.kind for e in ends]
        if kinds.count("original") != 1:
            problems.append("it needs exactly one Original end")
        if "derived" not in kinds:
            problems.append("it needs at least one Derived end")
        if problems:
            message = f"derivation '{node.name}': " + "; ".join(problems)
            self.host.problem(node, node.name, message)
            return
        self.derivations[node.name] = DerivationDef(node.name, ends, node.lineno, doc)

    def end(self, statement: ast.stmt, problems: list[str]) -> DerivationEnd | None:
        """`name: Original[R]` or `name: Derived[R]` with R a requirement definition."""
        if not (
            isinstance(statement, ast.AnnAssign)
            and isinstance(statement.target, ast.Name)
            and isinstance(statement.annotation, ast.Subscript)
            and isinstance(statement.annotation.value, ast.Name)
            and statement.annotation.value.id in ("Original", "Derived")
            and isinstance(statement.annotation.slice, ast.Name)
        ):
            problems.append(
                f"'{source_name(statement)}' is no end: write `name: Original[R]` or `name: Derived[R]`"
            )
            return None
        required = statement.annotation.slice.id
        if required not in self.requirement_names:
            problems.append(
                f"the end '{statement.target.id}' is typed by '{required}', which is no requirement definition"
            )
            return None
        kind = "original" if statement.annotation.value.id == "Original" else "derived"
        return DerivationEnd(statement.target.id, kind, required, statement.lineno)

    # --- usages --------------------------------------------------------------------------

    def usage(self, statement: ast.Assign) -> UsageDecl | None:
        """`x = T(a=A())`: a part usage with nested usages (REQ-SRD-099, 100)."""
        target = statement.targets[0]
        assert isinstance(target, ast.Name) and isinstance(statement.value, ast.Call)
        found = self.nested(target.id, statement.value)
        if isinstance(found, str):
            message = f"the part usage '{target.id}': {found}"
            self.host.problem(statement, target.id, message)
            return None
        return found

    def nested(self, name: str, call: ast.Call) -> UsageDecl | str:
        """The usage of a call, or the text of what is wrong with it."""
        type_name = _func_name(call)
        if type_name not in self.part_names:
            shown = type_name or ast.unparse(call.func)
            return f"'{shown}' is no part class"
        if call.args:
            return "arguments must be keywords: `name=Part()`"
        inner: list[UsageDecl] = []
        for keyword in call.keywords:
            if keyword.arg is None or not isinstance(keyword.value, ast.Call):
                return "a nested usage is written `name=Part()`"
            found = self.nested(keyword.arg, keyword.value)
            if isinstance(found, str):
                return found
            inner.append(found)
        return UsageDecl(name, type_name, call.lineno, inner)

    # --- contexts ------------------------------------------------------------------------

    def context(self, node: ast.ClassDef, doc: list[str]) -> UsageContext:
        """A class marked `@usage`: references, satisfy declarations, derivation calls."""
        members: list[ContextMember] = []
        names: set[str] = set()
        for statement in node.body:
            if _is_filler(statement):
                continue
            member = self.member(statement, members, names)
            if member is not None:
                members.append(member)
        return UsageContext(node.name, node.lineno, members, doc)

    def member(
        self, statement: ast.stmt, members: list[ContextMember], names: set[str]
    ) -> ContextMember | None:
        target, call = _call_of(statement)
        function = _func_name(call) if call is not None else ""
        if call is None or not function:
            self.unreadable(statement)
            return None
        found: ContextMember | None
        if function == "ref" and target is not None:
            found = self.reference(statement, target, call)
        elif function == "satisfy" and target is not None:
            found = self.satisfaction(statement, target, call)
        elif function in self.derivations:
            found = self.derive(statement, target, call, members)
        elif target is None:
            self.host.problem(
                statement,
                function,
                f"'{function}' is no derivation definition of the model",
            )
            return None
        else:
            self.unreadable(statement)
            return None
        return self.unique(statement, found, names)

    def unique(
        self, statement: ast.stmt, found: ContextMember | None, names: set[str]
    ) -> ContextMember | None:
        """A member name may be used once in a context (REQ-SRD-103)."""
        name = getattr(found, "name", None)
        if found is None or name is None:
            return found
        if name in names:
            message = f"the name '{name}' is used twice in this context"
            self.host.problem(statement, name, message)
            return None
        names.add(name)
        return found

    def unreadable(self, statement: ast.stmt) -> None:
        """A statement of a context the reader does not know (REQ-SRD-106)."""
        message = "this statement is not part of the model and is ignored"
        self.host.problem(statement, source_name(statement), message, "warning")

    def reference(
        self, statement: ast.stmt, target: str, call: ast.Call
    ) -> ContextRef | None:
        """`x = ref(x)` with x a module-level usage (REQ-SRD-102, 103)."""
        argument = call.args[0] if len(call.args) == 1 and not call.keywords else None
        if not isinstance(argument, ast.Name) or argument.id != target:
            message = f"write `{target} = ref({target})`: a reference names a module-level usage"
            self.host.problem(statement, target, message)
        elif target not in self.usages:
            message = f"the reference '{target}' names no module-level part usage"
            self.host.problem(statement, target, message)
        else:
            return ContextRef(target, statement.lineno)
        return None

    def satisfaction(
        self, statement: ast.stmt, target: str, call: ast.Call
    ) -> SatisfyDecl | None:
        """`r = satisfy(R, by="a.b")` (REQ-SRD-102, 103)."""
        argument = call.args[0] if len(call.args) == 1 else None
        by = call.keywords[0] if len(call.keywords) == 1 else None
        if not (
            isinstance(argument, ast.Name)
            and by is not None
            and by.arg == "by"
            and isinstance(by.value, ast.Constant)
            and isinstance(by.value.value, str)
        ):
            message = f'write `{target} = satisfy(Requirement, by="usage.path")`'
            self.host.problem(statement, target, message)
            return None
        path = by.value.value.split(".")
        problem = self.path_problem(path)
        if argument.id not in self.requirements:
            problem = f"'{argument.id}' is no requirement definition"
        if problem is not None:
            self.host.problem(statement, target, f"satisfy '{target}': {problem}")
            return None
        return SatisfyDecl(target, argument.id, path, statement.lineno)

    def path_problem(self, path: list[str]) -> str | None:
        """None if the path leads over a module-level usage and nested usages."""
        current = self.usages.get(path[0])
        if current is None:
            return (
                f"the path starts with '{path[0]}', which is no module-level part usage"
            )
        for segment in path[1:]:
            current = next((u for u in current.usages if u.name == segment), None)
            if current is None:
                return f"'{segment}' of the path '{'.'.join(path)}' is no nested part usage"
        return None

    def derive(
        self,
        statement: ast.stmt,
        target: str | None,
        call: ast.Call,
        members: list[ContextMember],
    ) -> DerivationUse | None:
        """`D(a=x, b=y)` or `d = D(...)`: every end bound to a satisfy declaration (REQ-SRD-104, 105)."""
        definition = self.derivations[_func_name(call)]
        label = target or definition.name
        declared = {m.name for m in members if isinstance(m, SatisfyDecl)}
        given: dict[str, str] = {}
        problem: str | None = None
        if call.args:
            problem = "ends are keywords: `end=declaration`"
        for keyword in call.keywords:
            if keyword.arg is None or keyword.arg not in {
                e.name for e in definition.ends
            }:
                problem = f"'{keyword.arg}' is no end of '{definition.name}'"
            elif not (
                isinstance(keyword.value, ast.Name) and keyword.value.id in declared
            ):
                problem = f"the end '{keyword.arg}' must name a satisfy declaration of this context"
            else:
                given[keyword.arg] = keyword.value.id
        missing = [e.name for e in definition.ends if e.name not in given]
        if problem is None and missing:
            problem = f"the ends {', '.join(missing)} are not bound"
        if problem is not None:
            self.host.problem(statement, label, f"derivation '{label}': {problem}")
            return None
        bindings = [(e.name, given[e.name]) for e in definition.ends]
        return DerivationUse(definition.name, bindings, statement.lineno, target)

    # --- the whole file ------------------------------------------------------------------

    def read(
        self,
        model: StructureModel,
        classes: dict[str, list[ast.ClassDef]],
        usages: list[ast.Assign],
    ) -> None:
        """Requirements first, then derivations, usages and contexts (they refer to each other)."""
        self.requirement_names = {c.name for c in classes["requirement"]}
        for node in classes["requirement"]:
            self.requirement(node, documentation_of(node))
        for node in classes["derivation"]:
            self.derivation(node, documentation_of(node))
        for statement in usages:
            found = self.usage(statement)
            if found is not None:
                self.usages[found.name] = found
                model.usages.append(found)
        model.requirement_defs.extend(self.requirements.values())
        model.derivation_defs.extend(self.derivations.values())
        for node in classes["context"]:
            model.contexts.append(self.context(node, documentation_of(node)))


def documentation_of(node: ast.ClassDef) -> list[str]:
    """The docstring of a class as lines."""
    return doc_lines(ast.get_docstring(node, clean=False))
