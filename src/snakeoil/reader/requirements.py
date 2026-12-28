# SPDX-License-Identifier: MPL-2.0
"""The requirement reader: requirement classes and their constraints (N-2.2).

A requirement is a class decorated with `requirement(id=...)`. Its constraint is
read from the syntax tree into an expression tree (IF-006); nothing is run.
A requirement with a problem is reported once and left out of the model.
"""

import ast

from snakeoil.constants import MAX_PARTS
from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import (
    Const,
    Expr,
    PartDef,
    RequirementDef,
    RequirementModel,
    RequirementValue,
    StructureModel,
)
from snakeoil.reader.demand import (
    Body,
    BodyReader,
    constant_value,
    is_false,
    parts,
    too_large,
)
from snakeoil.support.expressions import Expressions, Stop, unsupported
from snakeoil.support.imports import FileImports, ParsedFile, not_imported
from snakeoil.support.inheritance import Hierarchy
from snakeoil.support.source import (
    decorator_text,
    requirement_classes,
    source_name,
    written_name,
)


def _form(decorator: ast.expr) -> str | None:
    """'known' for `requirement` and `snakeoil.requirement`, 'unknown' for any other
    dotted name that ends in `requirement`, else None (REQ-RQR-029)."""
    target = decorator.func if isinstance(decorator, ast.Call) else decorator
    if isinstance(target, ast.Name):
        return "known" if target.id == "requirement" else None
    if isinstance(target, ast.Attribute) and target.attr == "requirement":
        return "known" if _is_snakeoil(target.value) else "unknown"
    return None


def _is_snakeoil(base: ast.expr) -> bool:
    return isinstance(base, ast.Name) and base.id == "snakeoil"


def _requirement_decorators(
    node: ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef,
) -> list[ast.expr]:
    """The decorators that are written as a requirement decorator, in any form."""
    return [d for d in node.decorator_list if _form(d) is not None]


def _decorator_id(node: ast.ClassDef) -> tuple[bool, str | None]:
    """(has a requirement decorator, the id of the first one or None)."""
    found = _requirement_decorators(node)
    if not found:
        return False, None
    first = found[0]
    return True, _written_id(first) if isinstance(first, ast.Call) else None


def _written_id(call: ast.Call) -> str | None:
    """The string of `id=...` in a decorator call; None if it is no string."""
    for keyword in call.keywords:
        value = keyword.value
        if keyword.arg == "id" and isinstance(value, ast.Constant):
            return value.value if isinstance(value.value, str) else None
    return None


def _assigned_name(statement: ast.stmt) -> str | None:
    """The name a simple assignment or annotated assignment sets, else None."""
    if isinstance(statement, ast.Assign) and len(statement.targets) == 1:
        target = statement.targets[0]
    elif isinstance(statement, ast.AnnAssign):
        target = statement.target
    else:
        return None
    return target.id if isinstance(target, ast.Name) else None


def _is_constraint(statement: ast.stmt) -> bool:
    """A method or an assignment named `constraint` in a requirement body."""
    if isinstance(statement, ast.FunctionDef | ast.AsyncFunctionDef):
        return statement.name == "constraint"
    if isinstance(statement, ast.Assign):
        target = statement.targets[0]
        return (
            len(statement.targets) == 1
            and isinstance(target, ast.Name)
            and target.id == "constraint"
        )
    return (
        isinstance(statement, ast.AnnAssign)
        and isinstance(statement.target, ast.Name)
        and statement.target.id == "constraint"
    )


def _taken_by_imports(imports: FileImports) -> dict[str, str]:
    """The names and modules in the import lines of the file -> the import, as told."""
    told = [
        (n.module, n.name, f"the import of {n.module}::{n.name} (line {n.line})")
        for n in imports.names
    ]
    modules = {module: text for module, _, text in reversed(told)}
    return modules | {name: text for _, name, text in told}


class _Reader:
    def __init__(
        self,
        file: str,
        structure: StructureModel,
        diagnostics: Diagnostics,
        imports: FileImports,
        max_parts: int,
    ) -> None:
        self.file, self.max_parts = file, max_parts
        self.parts = imports.parts | {part.name: part for part in structure.parts}
        self.named = imports.named_parts(structure.parts)
        self.taken = _taken_by_imports(imports)
        self.hierarchy = Hierarchy(
            self.parts,
            imports.general_parts,
            imports.member_parts,
            imports.part_modules,
        )
        self.diagnostics = diagnostics
        self.pending: list[Problem] = []  # reported in line order by flush()
        self.ids: dict[str, int] = {}  # id -> line of the first requirement with it
        self.classes: set[str] = set()  # requirement classes and their versions
        self.lines: dict[str, int] = {}  # requirement class or version -> first line
        self.read: dict[str, RequirementDef] = {}  # read ones, the first of each name

    def report(
        self, node: ast.AST, name: str, message: str, kind: str = "error"
    ) -> None:
        line = getattr(node, "lineno", 0)
        column = getattr(node, "col_offset", 0) + 1
        self.pending.append(Problem(self.file, line, column, name, kind, message))

    def flush(self) -> None:
        """Hand the problems to the diagnostics in the order of their lines (REQ-RQR-028)."""
        for problem in sorted(self.pending, key=lambda p: (p.line, p.column)):
            self.diagnostics.report(problem)
        self.pending.clear()

    def lost(self, node: ast.ClassDef) -> None:
        """What a requirement class holds but is never read (REQ-RQR-030 to 033)."""
        self.lost_header(node)
        for index, statement in enumerate(node.body):
            if _is_string(statement):
                if index:
                    message = "this string is not the first statement of the class and is ignored"
                    self.report(statement, "string", message, "warning")
            elif not _is_read(statement):
                message = f"unsupported statement in the requirement '{node.name}': '{source_name(statement)}'"
                self.report(statement, node.name, message)

    def lost_header(self, node: ast.ClassDef) -> None:
        for d in node.decorator_list:
            self.lost_decorator(d, node.name)
        for d in node.decorator_list:
            self.lost_arguments(d, node.name)
        if node.keywords:
            shown = ", ".join(source_name(k) for k in node.keywords)
            message = f"unsupported class keyword of '{node.name}': {shown}"
            self.report(node, node.name, message)

    def lost_decorator(self, d: ast.expr, owner: str) -> None:
        """A decorator that is no requirement mark and no mark of the structure reader."""
        # the visibility and abstract marks are reported by the structure reader
        if _form(d) is None and written_name(d) not in (
            "abstract",
            "private",
            "public",
        ):
            self.extra_decorator(d, owner)

    def extra_decorator(self, d: ast.expr, owner: str) -> None:
        message = f"the decorator '@{decorator_text(d)}' is not defined for the requirement '{owner}'"
        self.report(d, owner, message)

    def lost_arguments(self, d: ast.expr, owner: str) -> None:
        """Arguments of `@requirement(...)` other than `id=`."""
        if _form(d) == "known" and isinstance(d, ast.Call):
            extra = [ast.unparse(a) for a in d.args] + [
                ast.unparse(k) for k in d.keywords if k.arg != "id"
            ]
            if extra:
                message = (
                    f"unsupported argument of the requirement decorator of "
                    f"'{owner}': {', '.join(extra)}"
                )
                self.report(d, owner, message)

    def lost_function(self, node: ast.FunctionDef | ast.AsyncFunctionDef) -> None:
        """A requirement function has its mark only, with `id` (REQ-RQR-031, 034)."""
        mark = _requirement_decorators(node)[0]
        for d in node.decorator_list:
            if d is not mark:
                self.extra_decorator(d, node.name)
        self.lost_arguments(mark, node.name)

    def requirement(
        self, node: ast.ClassDef, requirement_id: str | None
    ) -> RequirementDef | None:
        base = self.base_of(node)
        if base is not None:
            return self.version(node, requirement_id, base)
        declared, subject = self.declared_subject(node)
        self.report_missing(node, requirement_id, declared)
        if requirement_id is None or not self.unique(node, requirement_id):
            return None
        if subject is None:
            return None
        try:
            values = self.values(node, {})
            parameter, body = self.constraint(node, subject, {v.name for v in values})
            _not_the_parameter(node, values, parameter)
        except Stop as stop:
            self.report(stop.node, stop.name, stop.message)
            return None
        if body is None:
            body = Body()
            message = f"requirement '{node.name}' has no constraint"
            self.report(node, node.name, message, "warning")
        self.warn_body(node, body)
        return RequirementDef(
            requirement_id,
            node.name,
            _prose(node),
            subject.name,
            parameter,
            body.constraint,
            body.always,
            node.lineno,
            conditions=body.conditions,
            values=values,
        )

    def declared_subject(self, node: ast.ClassDef) -> tuple[bool, PartDef | None]:
        """The subject by `subject = Part`, else by the parameter's annotation."""
        declared, subject = self.subject(node)
        if not declared:
            parameters = self.constraint_parameters(node)
            if self.some_lack_import(parameters):
                return True, None
            annotated = self.part_of(parameters)
            if annotated is not None:
                return True, annotated
        return declared, subject

    def has_error(
        self, node: ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef
    ) -> bool:
        """An error was reported between the first decorator and the last line.

        Then its warnings wait for the repair (A-77, decision 4; V-20). The errors of
        the structure reader count too: it runs before and reports to the same place.
        """
        first = min([node.lineno, *(d.lineno for d in node.decorator_list)])
        last = node.end_lineno or node.lineno
        return any(
            p.kind == "error" and p.file == self.file and first <= p.line <= last
            for p in [*self.diagnostics.problems, *self.pending]
        )

    def warn_body(
        self, node: ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef, body: Body
    ) -> None:
        """The warnings of a constraint that was read (REQ-RQR-050, 063)."""
        if self.has_error(node):
            return
        for line in body.false_lines:
            self.warn_false(node.name, line)
        for local, statement in body.unused:
            message = f"the local name '{local}' is not used: is an assert missing?"
            self.report(statement, local, message, "warning")

    def warn_false(self, name: str, line: int) -> None:
        message = f"requirement '{name}' fails where the result is the written False"
        self.pending.append(Problem(self.file, line, 1, name, "warning", message))

    def derives_requirement(self, node: ast.ClassDef) -> bool:
        """A base of the class is a requirement or a version of one (REQ-RQR-051)."""
        return any(isinstance(b, ast.Name) and b.id in self.classes for b in node.bases)

    def base_of(self, node: ast.ClassDef) -> RequirementDef | str | None:
        """The requirement this class is a version of (its name if it was not read)."""
        for base in node.bases:
            if isinstance(base, ast.Name) and base.id in self.classes:
                return self.read.get(base.id, base.id)
        return None

    def version(
        self, node: ast.ClassDef, requirement_id: str | None, base: RequirementDef | str
    ) -> RequirementDef | None:
        if requirement_id is None:
            self.report(node, node.name, f"requirement '{node.name}' has no id")
            return None
        if not self.unique(node, requirement_id):
            return None
        if not self.one_base(node, base if isinstance(base, str) else base.name):
            return None
        if isinstance(base, str):
            self.base_not_read(node, base)
            return None
        if not self.same_subject(node, base) or self.own_constraint(node):
            return None
        try:
            values = self.values(node, self.inherited(base))
            _not_the_parameter(node, values, base.parameter)
        except Stop as stop:
            self.report(stop.node, stop.name, stop.message)
            return None
        self.warn_new_values(node, values, self.inherited(base))
        return RequirementDef(
            requirement_id,
            node.name,
            _prose(node),
            base.subject,
            base.parameter,
            None,
            False,
            node.lineno,
            values=values,
            base=base.name,
        )

    def one_base(self, node: ast.ClassDef, base: str) -> bool:
        """A version has no base besides its requirement (REQ-RQR-062)."""
        further = list(node.bases)
        del further[[source_name(b) for b in further].index(base)]
        if further:
            shown = ", ".join(f"'{source_name(b)}'" for b in further)
            message = (
                f"'{node.name}' is a version of '{base}' and has a further base "
                f"{shown}: a version has one base"
            )
            self.report(node, node.name, message)
        return not further

    def same_subject(self, node: ast.ClassDef, base: RequirementDef) -> bool:
        """A subject written in a version is that of its base (REQ-RQR-048)."""
        declared, subject = self.subject(node)
        if not declared:
            return True
        if subject is None:
            return False
        if subject.name != base.subject:
            statement = next(s for s in node.body if _assigned_name(s) == "subject")
            message = (
                f"'{node.name}' names the subject '{subject.name}', its base "
                f"'{base.name}' is a requirement on '{base.subject}'"
            )
            self.report(statement, node.name, message)
        return subject.name == base.subject

    def own_constraint(self, node: ast.ClassDef) -> bool:
        """A version with a constraint of its own is reported."""
        for statement in node.body:
            if _is_constraint(statement):
                message = f"'{node.name}' is a version and cannot have a constraint of its own"
                self.report(statement, node.name, message)
                return True
        return False

    def warn_new_values(
        self,
        node: ast.ClassDef,
        values: list[RequirementValue],
        inherited: dict[str, object],
    ) -> None:
        """A version has no constraint that could use a new value (REQ-RQR-061)."""
        if self.has_error(node):
            return
        for value in values:
            if value.name not in inherited:
                message = (
                    f"no constraint uses the value '{value.name}': "
                    "no base of this version has it"
                )
                problem = Problem(
                    self.file, value.line, 1, value.name, "warning", message
                )
                self.pending.append(problem)

    def base_not_read(self, node: ast.ClassDef, base: str) -> None:
        """No requirement class of the base's name above the version (REQ-RQR-039);
        else the one above reports its problem."""
        if self.lines[base] < node.lineno:
            return
        if base == node.name:
            message = (
                f"'{node.name}' is a version of itself: "
                f"there is no requirement '{base}' above it"
            )
        else:
            message = (
                f"'{node.name}' is a version of '{base}', which is written below it: "
                f"write '{base}' first"
            )
        self.report(node, node.name, message)

    def inherited(self, base: RequirementDef) -> dict[str, object]:
        """The values of a requirement and its bases, the nearest one first."""
        found: dict[str, object] = {}
        current: RequirementDef | None = base
        while current is not None:
            for value in current.values:
                found.setdefault(value.name, value.value.value)
            current = self.read.get(current.base) if current.base else None
        return found

    def values(
        self, node: ast.ClassDef, inherited: dict[str, object]
    ) -> list[RequirementValue]:
        found: list[RequirementValue] = []
        for statement in node.body:
            name = _assigned_name(statement)
            if name is None or name in ("subject", "constraint"):
                continue
            if any(value.name == name for value in found):
                message = (
                    f"the value '{name}' is given twice, "
                    f"the second time at line {statement.lineno}"
                )
                raise Stop(statement, name, message)
            constant = _read_value(node, statement, name, inherited.get(name))
            found.append(RequirementValue(name, constant, statement.lineno))
        return found

    def constraint_parameters(self, node: ast.ClassDef) -> list[ast.arg]:
        """The parameter of the constraint method, if there is one."""
        for member in node.body:
            if isinstance(member, ast.FunctionDef) and member.name == "constraint":
                return member.args.args[-1:]
        return []

    def part_of(self, arguments: list[ast.arg]) -> PartDef | None:
        """The part the first annotated parameter names, if any."""
        for argument in arguments:
            if isinstance(argument.annotation, ast.Name):
                return self.named.get(argument.annotation.id)
        return None

    def some_lack_import(self, arguments: list[ast.arg]) -> bool:
        """An annotation names a part that is not imported; reported here."""
        names = [a.annotation for a in arguments if isinstance(a.annotation, ast.Name)]
        return any(self.lacks_import(name) for name in names)

    def lacks_import(self, name: ast.Name) -> bool:
        """The name is a part of another file that is not imported; reported here."""
        lacking = name.id in self.parts and name.id not in self.named
        if lacking:
            self.report(name, name.id, not_imported(name.id))
        return lacking

    def report_missing(
        self, node: ast.ClassDef, requirement_id: str | None, declared: bool
    ) -> None:
        """A requirement without an id or a subject."""
        if requirement_id is None:
            self.report(node, node.name, f"requirement '{node.name}' has no id")
        if not declared:
            self.report(
                node,
                node.name,
                f"requirement '{node.name}' has no subject: write subject = Part",
            )

    def reserve(self, node: ast.ClassDef, requirement_id: str | None) -> None:
        """Every class with a requirement decorator reserves its id (REQ-RQR-017)."""
        if requirement_id:
            self.ids.setdefault(requirement_id, node.lineno)

    def unique(
        self,
        node: ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef,
        requirement_id: str,
    ) -> bool:
        """An id is not empty and not used by an earlier requirement (REQ-RQR-017)."""
        if requirement_id == "":
            self.report(node, node.name, f"requirement '{node.name}' has an empty id")
            return False
        first = self.ids.setdefault(requirement_id, node.lineno)
        if first != node.lineno:
            self.report(
                node,
                node.name,
                f"requirement id '{requirement_id}' is already used at line {first}",
            )
            return False
        return self.free(node, requirement_id, f"the id '{requirement_id}'")

    def free(self, node: ast.AST, name: str, shown: str) -> bool:
        """The name or id hides no import: the pilot would look into the requirement.

        Finding F-2 of the Verify of G-IMPORT.PAIR.
        """
        if name not in self.taken:
            return True
        self.report(node, name, f"{shown} is already taken by {self.taken[name]}")
        return False

    def subject(self, node: ast.ClassDef) -> tuple[bool, PartDef | None]:
        """(a subject is declared, its part); an unknown part is reported here."""
        statements = [s for s in node.body if _assigned_name(s) == "subject"]
        if not statements:
            return False, None
        if len(statements) > 1:
            self.report(
                statements[1],
                node.name,
                f"requirement '{node.name}' declares its subject more than once",
            )
            return True, None
        statement = statements[0]
        if (
            isinstance(statement, ast.Assign)
            and len(statement.targets) == 1
            and isinstance(statement.value, ast.Name)
        ):
            part = self.named.get(statement.value.id)
            if part is None and not self.lacks_import(statement.value):
                name = statement.value.id
                self.report(statement, name, f"undefined type '{name}'")
            return True, part
        self.report(
            node,
            node.name,
            f"requirement '{node.name}' has a subject that is not written"
            " as subject = Part",
        )
        return True, None

    def plain_staticmethod(
        self, member: ast.FunctionDef | ast.AsyncFunctionDef, owner: str
    ) -> ast.FunctionDef:
        """The constraint method, if it is a plain `@staticmethod`; else a Stop."""
        plain = isinstance(member, ast.FunctionDef) and [
            d.id for d in member.decorator_list if isinstance(d, ast.Name)
        ] == ["staticmethod"]
        if not plain or len(member.decorator_list) != 1:
            raise Stop(
                member,
                owner,
                f"the constraint of '{owner}' must be a plain staticmethod:"
                " not async and no other decorator",
            )
        assert isinstance(member, ast.FunctionDef)
        return member

    def constraint(
        self, node: ast.ClassDef, subject: PartDef, values: set[str]
    ) -> tuple[str, Body | None]:
        members = [s for s in node.body if _is_constraint(s)]
        if len(members) > 1:
            raise Stop(
                members[1],
                node.name,
                f"requirement '{node.name}' has more than one constraint",
            )
        if not members:
            return f"{subject.name}_unconstrained", None
        member = members[0]
        if isinstance(member, ast.FunctionDef | ast.AsyncFunctionDef):
            if _takes_self(member):
                return self.function(
                    member, subject, values, has_self=True, owner=node.name
                )
            plain = self.plain_staticmethod(member, node.name)
            return self.function(
                plain, subject, values, has_self=False, owner=node.name
            )
        if isinstance(member, ast.AnnAssign):
            raise Stop(
                member,
                node.name,
                f"unsupported constraint of the requirement '{node.name}': "
                "write constraint = ... without an annotation",
            )
        assert isinstance(member, ast.Assign)
        if not isinstance(member.value, ast.Lambda):
            raise unsupported(
                member.value, "constraint: a function or a lambda is needed"
            )
        return self.lambda_constraint(member, member.value, node.name, subject)

    def lambda_constraint(
        self, member: ast.Assign, value: ast.Lambda, owner: str, subject: PartDef
    ) -> tuple[str, Body]:
        parameter, tree, always = self.lambda_(value, subject)
        if parts(tree) > self.max_parts:
            raise too_large(member, owner, self.max_parts)
        body = Body(constraint=tree, always=always)
        if is_false(tree):
            body.false_lines.append(value.body.lineno)
        return parameter, body

    def function(
        self,
        function: ast.FunctionDef | ast.AsyncFunctionDef,
        subject: PartDef,
        values: set[str],
        *,
        has_self: bool,
        owner: str,
    ) -> tuple[str, Body]:
        if not isinstance(function, ast.FunctionDef):
            raise unsupported(function, "constraint: not async")
        own = function.args.args[0].arg if has_self else None
        argument = self.subject_parameter(function, subject, has_self=has_self)
        expressions = Expressions(argument.arg, subject, self.hierarchy)
        expressions.self_name, expressions.values = own, values
        taken = {argument.arg, own or argument.arg}
        reader = BodyReader(function, expressions, taken, owner, self.max_parts)
        return argument.arg, reader.read()

    def subject_parameter(
        self, function: ast.FunctionDef, subject: PartDef, *, has_self: bool
    ) -> ast.arg:
        """The checked parameter of a constraint function that stands for the subject."""
        arguments = function.args
        rest = ast.arguments(
            posonlyargs=arguments.posonlyargs,
            args=arguments.args[1:] if has_self else arguments.args,
            vararg=arguments.vararg,
            kwonlyargs=arguments.kwonlyargs,
            kw_defaults=arguments.kw_defaults,
            kwarg=arguments.kwarg,
            defaults=arguments.defaults,
        )
        self.parameter_list(function, rest)
        argument = rest.args[0]
        annotation = argument.annotation
        returns = function.returns
        if returns is not None and not (
            isinstance(returns, ast.Name) and returns.id == "bool"
        ):
            raise unsupported(function, "constraint: the return annotation is not bool")
        if not (isinstance(annotation, ast.Name) and annotation.id == subject.name):
            message = f"parameter '{argument.arg}' needs the type annotation '{subject.name}' (the subject part)"
            if isinstance(annotation, ast.Name):
                message += f", not '{annotation.id}'"
            raise Stop(argument, argument.arg, message)
        return argument

    def requirement_function(
        self, node: ast.FunctionDef | ast.AsyncFunctionDef, requirement_id: str | None
    ) -> RequirementDef | None:
        """A top-level function decorated with `requirement` (REQ-SYN-043)."""
        if requirement_id is None:
            self.report(node, node.name, f"requirement '{node.name}' has no id")
            return None
        if not self.unique(node, requirement_id):
            return None
        if not self.free(node, node.name, f"'{node.name}'"):
            return None
        if node.type_params:
            message = (
                f"unsupported: '{node.name}' has type parameters, which are not read"
            )
            self.report(node, node.name, message)
            return None
        arguments = node.args
        if self.some_lack_import(arguments.args):
            return None
        subject = self.part_of(arguments.args)
        if len(arguments.args) != 1 or subject is None:
            message = f"the requirement function '{node.name}' needs exactly one parameter annotated with a part"
            self.report(node, node.name, message)
            return None
        try:
            parameter, body = self.function(
                node, subject, set(), has_self=False, owner=node.name
            )
        except Stop as stop:
            self.report(stop.node, stop.name, stop.message)
            return None
        self.warn_body(node, body)
        return RequirementDef(
            requirement_id,
            node.name,
            _prose(node),
            subject.name,
            parameter,
            body.constraint,
            body.always,
            node.lineno,
            conditions=body.conditions,
        )

    @staticmethod
    def parameter_list(node: ast.AST, arguments: ast.arguments) -> None:
        """A constraint takes the subject as one plain parameter without a default."""
        if (
            len(arguments.posonlyargs) + len(arguments.args) != 1
            or arguments.vararg
            or arguments.kwarg
            or arguments.kwonlyargs
        ):
            raise unsupported(node, "constraint: exactly one parameter is needed")
        if arguments.posonlyargs:
            message = (
                "constraint: the subject must be a plain parameter, not positional-only"
            )
            raise unsupported(node, message)
        if arguments.defaults:
            raise unsupported(node, "constraint: a parameter with a default")

    def lambda_(self, lam: ast.Lambda, subject: PartDef) -> tuple[str, Expr, bool]:
        arguments = lam.args
        self.parameter_list(lam, arguments)
        return self.expression(lam.body, arguments.args[0].arg, subject)

    def expression(
        self, node: ast.expr, parameter: str, subject: PartDef
    ) -> tuple[str, Expr, bool]:
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "always"
            and len(node.args) == 1
            and not node.keywords
        ):
            return (
                parameter,
                Expressions(parameter, subject, self.hierarchy).tree(node.args[0]),
                True,
            )
        return (
            parameter,
            Expressions(parameter, subject, self.hierarchy).tree(node),
            False,
        )


def _read_value(
    node: ast.ClassDef, statement: ast.stmt, name: str, inherited: object
) -> Const:
    """The constant of one value statement; `inherited` is the base's value or None."""
    if not isinstance(statement, ast.Assign | ast.AnnAssign) or statement.value is None:
        raise Stop(statement, name, f"the value '{name}' has no value")
    if isinstance(statement.value, ast.Lambda):
        message = f"unsupported statement in the requirement '{node.name}': '{source_name(statement)}'"
        raise Stop(statement, node.name, message)
    constant = constant_value(statement.value, name)
    if _wants_float(statement, inherited) and type(constant.value) is int:
        constant.value = float(constant.value)
    if inherited is not None and type(constant.value) is not type(inherited):
        message = (
            f"the value '{name}' is a {type(constant.value).__name__}, "
            f"in the base it is a {type(inherited).__name__}"
        )
        raise Stop(statement, name, message)
    return constant


def _not_the_parameter(
    node: ast.ClassDef, values: list[RequirementValue], parameter: str
) -> None:
    """No value has the name of the constraint parameter (REQ-RQR-058)."""
    for value in values:
        if value.name == parameter:
            statement = next(s for s in node.body if _assigned_name(s) == parameter)
            message = f"the value '{parameter}' has the name of the parameter"
            raise Stop(statement, parameter, message)


def _is_string(statement: ast.stmt) -> bool:
    return (
        isinstance(statement, ast.Expr)
        and isinstance(statement.value, ast.Constant)
        and isinstance(statement.value.value, str)
    )


def _is_read(statement: ast.stmt) -> bool:
    """The subject, the constraint, `pass` or `...`; a nested requirement class has its
    own error."""
    if isinstance(statement, ast.FunctionDef | ast.AsyncFunctionDef):
        return statement.name == "constraint"
    if isinstance(statement, ast.ClassDef):
        return bool(_requirement_decorators(statement))
    if isinstance(statement, ast.Expr):
        value = statement.value
        return isinstance(value, ast.Constant) and value.value is Ellipsis
    if _assigned_name(statement) is not None:
        return True
    return isinstance(statement, ast.Pass)


def _prose(node: ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef) -> str | None:
    prose = ast.get_docstring(node, clean=True)
    return prose if prose and prose.strip() else None  # only blank lines: no prose


def _takes_self(function: ast.FunctionDef | ast.AsyncFunctionDef) -> bool:
    arguments = function.args.args
    return (
        not function.decorator_list
        and len(arguments) > 1
        and arguments[0].arg == "self"
    )


def _wants_float(statement: ast.stmt, inherited: object) -> bool:
    annotated = isinstance(statement, ast.AnnAssign) and (
        isinstance(statement.annotation, ast.Name)
        and statement.annotation.id == "float"
    )
    return annotated or isinstance(inherited, float)


def _read_class(
    reader: "_Reader", node: ast.ClassDef, at_top: bool, requirement_id: str | None
) -> RequirementDef | None:
    """The requirement of one decorated class, or None after reporting a problem."""
    problem = _decorator_problem(node, at_top)
    if problem is not None:
        reader.report(node, node.name, problem)
        return None
    if any(isinstance(b, ast.Name) and b.id == "StateMachine" for b in node.bases):
        return None  # the structure reader reports the decorator of a machine
    reader.lost(node)
    return reader.requirement(node, requirement_id)


def _decorator_problem(node: ast.ClassDef, at_top: bool) -> str | None:
    """What is wrong with the place or the decorators of a requirement class."""
    if not at_top:
        return f"requirement class '{node.name}' must be at the top level of the file"
    found = _requirement_decorators(node)
    if len(found) > 1:
        return f"class '{node.name}' has more than one requirement decorator"
    if _form(found[0]) == "unknown":
        return (
            f"class '{node.name}' has an unknown form of the requirement decorator: "
            "write @requirement or @snakeoil.requirement"
        )
    return None


def _read_function(
    reader: "_Reader", node: ast.FunctionDef | ast.AsyncFunctionDef
) -> RequirementDef | None:
    """A requirement function; an unknown form of the mark is reported (REQ-DGN-020)."""
    found = _requirement_decorators(node)
    if not found:
        return None
    first = found[0]
    if any(_form(d) == "unknown" for d in found):
        message = (
            f"function '{node.name}' has an unknown form of the requirement decorator: "
            "write @requirement or @snakeoil.requirement"
        )
        reader.report(node, node.name, message)
        return None
    reader.lost_function(node)
    written = _written_id(first) if isinstance(first, ast.Call) else None
    return reader.requirement_function(node, written)


def _read_node(
    reader: "_Reader",
    node: ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef,
    at_top: bool,
) -> RequirementDef | None:
    """A requirement class, a version or a requirement function."""
    if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef):
        return _read_function(reader, node)
    is_requirement, requirement_id = _decorator_id(node)
    if not is_requirement:
        if reader.derives_requirement(node):
            message = f"'{node.name}' is a version of a requirement and needs its own requirement decorator"
            reader.report(node, node.name, message)
        return None
    reader.reserve(node, requirement_id)
    return _read_class(reader, node, at_top, requirement_id)


def read_requirements(
    source: str,
    file: str,
    structure: StructureModel,
    diagnostics: Diagnostics,
    *,
    parsed: ParsedFile | None = None,
    max_parts: int = MAX_PARTS,
) -> RequirementModel:
    """Read the requirement classes of a model; problems go to the diagnostics.

    A constraint of more than `max_parts` parts is an error (REQ-RQR-064).
    """
    try:
        parsed = parsed or ParsedFile(ast.parse(source, filename=file))
    except SyntaxError:
        return RequirementModel()  # the structure reader has reported it
    tree = parsed.tree
    reader = _Reader(file, structure, diagnostics, parsed.imports, max_parts)
    model = RequirementModel()
    top = {id(node) for node in tree.body}
    classes = [node for node in tree.body if isinstance(node, ast.ClassDef)]
    reader.classes = requirement_classes(classes)
    # only these can be the base of a version; a definition of another kind has no
    # problem of its own to report for it (V-17)
    reader.lines = {
        node.name: node.lineno
        for node in reversed(classes)
        if _decorator_id(node)[0] or reader.derives_requirement(node)
    }
    nodes = sorted(
        (
            node
            for node in ast.walk(tree)
            if isinstance(node, ast.ClassDef)
            or (
                isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
                and id(node) in top
            )
        ),
        key=lambda node: node.lineno,
    )
    for node in nodes:
        requirement = _read_node(reader, node, id(node) in top)
        if requirement is not None:
            # the first of a name is the base that the name stands for, so that no
            # chain of bases comes back to itself (V-13)
            reader.read.setdefault(requirement.name, requirement)
            model.requirements.append(requirement)
    reader.flush()
    return model
