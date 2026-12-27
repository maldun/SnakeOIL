# SPDX-License-Identifier: MPL-2.0
"""Derivation forms of a model: requirement and derivation definitions, part usages, contexts.

`class R(Requirement)`, `class D(Derivation)`, `x = T(a=A())` and a class marked `@usage`
with `ref`, `satisfy`, derivation calls and part class members (N-2.1, slice 9, A-29,
REQ-SRD-095 to REQ-SRD-107, REQ-SRD-126).
Nothing is evaluated: the reader looks at the syntax only.
"""

import ast
from contextlib import AbstractContextManager
from typing import Protocol

from snakeoil.model import (
    Binding,
    ContextMember,
    ContextRef,
    DerivationDef,
    DerivationEnd,
    DerivationUse,
    Member,
    Perform,
    RequirementDecl,
    SatisfyDecl,
    StructureModel,
    UsageContext,
    UsageDecl,
)
from snakeoil.support.source import doc_lines, source_name


class Host(Protocol):
    """What the structure reader gives to this reader."""

    def problem(
        self, node: ast.AST, name: str, message: str, kind: str = "error"
    ) -> None: ...

    def nested_or_member(
        self, statement: ast.stmt, owner: ast.ClassDef, before: list[Member]
    ) -> Member | None:
        """A statement of a part class body, read as a member."""

    def marks_of(self, members: list[Member]) -> AbstractContextManager[None]:
        """Collect the `subsets` and `redefines` marks of one list of members."""
        ...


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


def _statement_name(statement: ast.stmt, mine: set[int]) -> str | None:
    """The name a class, function or one of our assignments takes in the file."""
    name = getattr(statement, "name", None)
    if isinstance(statement, ast.Assign) and id(statement) in mine:
        target = statement.targets[0]
        name = target.id if isinstance(target, ast.Name) else None
    return name if isinstance(name, str) else None


def _end_problems(ends: list[DerivationEnd], found_before: bool) -> list[str]:
    """Used-twice ends, and (if nothing else is wrong) the Original and Derived rule."""
    names = [e.name for e in ends]
    problems = [
        f"the end '{n}' is used twice"
        for n in dict.fromkeys(names)
        if names.count(n) > 1
    ]
    if found_before or problems:
        return problems
    kinds = [e.kind for e in ends]
    if kinds.count("original") != 1:
        problems.append("it needs exactly one Original end")
    elif "derived" not in kinds:
        problems.append("it needs at least one Derived end")
    return problems


def _end_problem(
    keyword: ast.keyword,
    given: dict[str, str],
    definition: str,
    names: set[str],
    declared: set[str],
) -> str | None:
    """What is wrong with `end=declaration` in a derivation call, if anything."""
    if keyword.arg in given:
        return f"the end '{keyword.arg}' is bound twice"
    if keyword.arg is None or keyword.arg not in names:
        return f"'{keyword.arg}' is no end of '{definition}'"
    if not (isinstance(keyword.value, ast.Name) and keyword.value.id in declared):
        return (
            f"the end '{keyword.arg}' must name a satisfy declaration of this context"
        )
    return None


class DerivationReader:
    """Reads the derivation forms of one file; problems go to the host."""

    def __init__(
        self,
        host: Host,
        part_names: set[str],
        class_names: set[str],
        alias_names: set[str],
    ) -> None:
        self.host = host
        self.part_names = part_names
        self.class_names = class_names
        self.alias_names = alias_names
        self.requirements: dict[str, RequirementDecl] = {}
        self.derivations: dict[str, DerivationDef] = {}
        self.usages: dict[str, UsageDecl] = {}
        self.requirement_names: set[str] = set()

    def claims(self, statement: ast.stmt) -> bool:
        """`x = T(...)` at module level: a part usage, well formed or not (REQ-SRD-099, 100).

        Calls of plain function names stay what they were: a statement outside the model
        (a warning). A call is claimed if it names a part class, an alias or a class-like
        name (upper case) that is no other class of the module.
        """
        name, call = _call_of(statement)
        if not isinstance(statement, ast.Assign) or name is None or call is None:
            return False
        function = _func_name(call)
        if not function:
            return False
        if function in self.part_names or function in self.alias_names:
            return True
        return function[:1].isupper() and function not in self.class_names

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
            name = _statement_name(statement, mine)
            if name is None:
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
        if any(
            isinstance(st, ast.Expr) and isinstance(st.value, ast.JoinedStr)
            for st in node.body
        ):
            message = f"'{node.name}' derives from Requirement: an f-string is no docstring, use a plain string"
            self.host.problem(node, node.name, message)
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
        problems += _end_problems(ends, bool(problems))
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
        if statement.value is not None:
            problems.append(f"the end '{statement.target.id}' takes no value")
            return None
        required = statement.annotation.slice.id
        if required in self.alias_names:
            problems.append(
                f"the end '{statement.target.id}' is typed by the alias '{required}', "
                "and an alias is no type name: use the name it stands for"
            )
            return None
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
        wrong = self.wrong_type(type_name, call)
        if wrong is not None:
            return wrong
        inner: list[UsageDecl] = []
        seen: set[str] = set()
        for keyword in call.keywords:
            found = self.nested_keyword(keyword, seen)
            if isinstance(found, str):
                return found
            inner.append(found)
        return UsageDecl(name, type_name, call.lineno, inner)

    def nested_keyword(self, keyword: ast.keyword, seen: set[str]) -> UsageDecl | str:
        """One `name=Part()` of a usage call, or the text of what is wrong with it."""
        if keyword.arg is None or not isinstance(keyword.value, ast.Call):
            return "a nested usage is written `name=Part()`"
        if keyword.arg in seen:
            return f"the nested usage name '{keyword.arg}' is used twice"
        seen.add(keyword.arg)
        return self.nested(keyword.arg, keyword.value)

    def wrong_type(self, type_name: str | None, call: ast.Call) -> str | None:
        """What is wrong with the type or the arguments of a usage call, if anything."""
        if type_name in self.alias_names:
            return f"'{type_name}' is an alias, and an alias is no type name: use the name it stands for"
        if type_name not in self.part_names:
            shown = type_name or ast.unparse(call.func)
            return f"'{shown}' is no part class"
        if call.args:
            return "arguments must be keywords: `name=Part()`"
        return None

    # --- contexts ------------------------------------------------------------------------

    def context(self, node: ast.ClassDef, doc: list[str]) -> UsageContext:
        """A class marked `@usage`: derivation forms and part class members (REQ-SRD-101)."""
        members: list[ContextMember] = []
        parts: list[Member] = []
        names: set[str] = set()
        with self.host.marks_of(parts):
            for statement in node.body:
                if _is_filler(statement):
                    continue
                if self.is_derivation_form(statement):
                    found = self.member(statement, members, names)
                else:
                    found = self.part_member(statement, node, parts, names)
                if found is not None:
                    members.append(found)
        return UsageContext(node.name, node.lineno, members, doc)

    def is_derivation_form(self, statement: ast.stmt) -> bool:
        """`ref`, `satisfy` or a derivation call; also a bare call of an unknown name."""
        target, call = _call_of(statement)
        function = _func_name(call) if call is not None else ""
        if function in self.derivations:
            return True
        if target is None:
            own = ("assert_constraint", "bind", "connect", "perform")
            return bool(function) and function not in own
        return function in ("ref", "satisfy")

    def part_member(
        self,
        statement: ast.stmt,
        owner: ast.ClassDef,
        parts: list[Member],
        names: set[str],
    ) -> Member | None:
        """A member as in a part class, with its name free in the context (REQ-SRD-126)."""
        found = self.host.nested_or_member(statement, owner, parts)
        if found is None:
            return None
        # a perform and a binding have no name of their own, nor has every relation
        if not isinstance(found, Perform | Binding) and found.name is not None:
            if found.name in names:
                message = f"the name '{found.name}' is used twice in this context"
                self.host.problem(statement, found.name, message)
                return None
            names.add(found.name)
        parts.append(found)
        return found

    def member(
        self, statement: ast.stmt, members: list[ContextMember], names: set[str]
    ) -> ContextMember | None:
        """A derivation form; `is_derivation_form` has seen the call."""
        target, call = _call_of(statement)
        assert call is not None
        function = _func_name(call)
        found: ContextMember | None
        if function == "ref" and target is not None:
            found = self.reference(statement, target, call)
        elif function == "satisfy" and target is not None:
            found = self.satisfaction(statement, target, call)
        elif function in self.derivations:
            found = self.derive(statement, target, call, members)
        else:
            self.host.problem(
                statement,
                function,
                f"'{function}' is no derivation definition of the model",
            )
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

    def bound_ends(
        self, call: ast.Call, definition: DerivationDef, declared: set[str]
    ) -> tuple[dict[str, str], str | None]:
        """The ends the keywords of a call bind, and the last problem found (if any)."""
        given: dict[str, str] = {}
        problem: str | None = None
        if call.args:
            problem = "ends are keywords: `end=declaration`"
        names = {e.name for e in definition.ends}
        for keyword in call.keywords:
            wrong = _end_problem(keyword, given, definition.name, names, declared)
            if wrong is None:
                assert keyword.arg is not None and isinstance(keyword.value, ast.Name)
                given[keyword.arg] = keyword.value.id
            else:
                problem = wrong
        return given, problem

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
        given, problem = self.bound_ends(call, definition, declared)
        missing = [e.name for e in definition.ends if e.name not in given]
        if problem is None and missing:
            problem = f"the ends {', '.join(missing)} are not bound"
        if problem is not None:
            self.host.problem(statement, label, f"derivation '{label}': {problem}")
            return None
        bindings = list(given.items())  # the order of the keywords of the call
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
