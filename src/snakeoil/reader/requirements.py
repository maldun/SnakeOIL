# SPDX-License-Identifier: MPL-2.0
"""The requirement reader: requirement classes and their constraints (N-2.2).

A requirement is a class decorated with `requirement(id=...)`. Its constraint is
read from the syntax tree into an expression tree (IF-006); nothing is run.
A requirement with a problem is reported once and left out of the model.
"""

import ast

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import (
    Expr,
    PartDef,
    RequirementDef,
    RequirementModel,
    StructureModel,
)
from snakeoil.support.expressions import Expressions, Stop, unsupported
from snakeoil.support.imports import FileImports, ParsedFile
from snakeoil.support.source import decorator_text, source_name, written_name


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


def _requirement_decorators(node: ast.ClassDef) -> list[ast.expr]:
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


def _single_return(function: ast.FunctionDef) -> ast.expr:
    """The value of the one `return` of a constraint function, after an optional docstring."""
    body = list(function.body)
    if (
        body
        and isinstance(body[0], ast.Expr)
        and isinstance(body[0].value, ast.Constant)
    ):
        body = body[1:]
    if len(body) == 1 and isinstance(body[0], ast.Return) and body[0].value is not None:
        return body[0].value
    offender = body[0] if body and not isinstance(body[0], ast.Return) else function
    raise unsupported(offender, "statement in a constraint: only one return is allowed")


class _Reader:
    def __init__(
        self,
        file: str,
        structure: StructureModel,
        diagnostics: Diagnostics,
        imports: FileImports,
    ) -> None:
        self.file = file
        self.parts = imports.parts | {part.name: part for part in structure.parts}
        self.diagnostics = diagnostics
        self.pending: list[Problem] = []  # reported in line order by flush()
        self.ids: dict[str, int] = {}  # id -> line of the first requirement with it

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

    def requirement(
        self, node: ast.ClassDef, requirement_id: str | None
    ) -> RequirementDef | None:
        declared, subject = self.subject(node)
        self.report_missing(node, requirement_id, declared)
        if requirement_id is None or not self.unique(node, requirement_id):
            return None
        if subject is None:
            return None
        try:
            parameter, constraint, always = self.constraint(node, subject)
        except Stop as stop:
            self.report(stop.node, stop.name, stop.message)
            return None
        if constraint is None:
            self.report(
                node,
                node.name,
                f"requirement '{node.name}' has no constraint",
                "warning",
            )
        prose = ast.get_docstring(node, clean=True)
        if prose is not None and not prose.strip():
            prose = None  # only blank lines: no prose (A-07)
        return RequirementDef(
            requirement_id,
            node.name,
            prose,
            subject.name,
            parameter,
            constraint,
            always,
            node.lineno,
        )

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

    def unique(self, node: ast.ClassDef, requirement_id: str) -> bool:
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
        return True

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
            part = self.parts.get(statement.value.id)
            if part is None:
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
        self, node: ast.ClassDef, subject: PartDef
    ) -> tuple[str, Expr | None, bool]:
        members = [s for s in node.body if _is_constraint(s)]
        if len(members) > 1:
            raise Stop(
                members[1],
                node.name,
                f"requirement '{node.name}' has more than one constraint",
            )
        if not members:
            return f"{subject.name}_unconstrained", None, False
        member = members[0]
        if isinstance(member, ast.FunctionDef | ast.AsyncFunctionDef):
            return self.function(self.plain_staticmethod(member, node.name), subject)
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
        return self.lambda_(member.value, subject)

    def function(
        self, function: ast.FunctionDef, subject: PartDef
    ) -> tuple[str, Expr, bool]:
        arguments = function.args
        self.parameter_list(function, arguments)
        argument = arguments.args[0]
        annotation = argument.annotation
        returns = function.returns
        if returns is not None and not (
            isinstance(returns, ast.Name) and returns.id == "bool"
        ):
            raise unsupported(function, "constraint: the return annotation is not bool")
        if not (isinstance(annotation, ast.Name) and annotation.id == subject.name):
            message = f"parameter '{argument.arg}' needs the type annotation '{subject.name}' (the subject part)"
            raise Stop(argument, argument.arg, message)
        value = _single_return(function)
        return self.expression(value, argument.arg, subject)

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
                Expressions(parameter, subject, self.parts).tree(node.args[0]),
                True,
            )
        return parameter, Expressions(parameter, subject, self.parts).tree(node), False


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
    if _assigned_name(statement) == "subject":
        return True
    if isinstance(statement, ast.Assign | ast.AnnAssign):
        return _assigned_name(statement) == "constraint"
    return isinstance(statement, ast.Pass)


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


def read_requirements(
    source: str,
    file: str,
    structure: StructureModel,
    diagnostics: Diagnostics,
    *,
    parsed: ParsedFile | None = None,
) -> RequirementModel:
    """Read the requirement classes of a model; problems go to the diagnostics."""
    try:
        parsed = parsed or ParsedFile(ast.parse(source, filename=file))
    except SyntaxError:
        return RequirementModel()  # the structure reader has reported it
    tree = parsed.tree
    reader = _Reader(file, structure, diagnostics, parsed.imports)
    model = RequirementModel()
    top = {id(node) for node in tree.body}
    classes = sorted(
        (node for node in ast.walk(tree) if isinstance(node, ast.ClassDef)),
        key=lambda node: node.lineno,
    )
    for node in classes:
        is_requirement, requirement_id = _decorator_id(node)
        if not is_requirement:
            continue
        reader.reserve(node, requirement_id)
        requirement = _read_class(reader, node, id(node) in top, requirement_id)
        if requirement is not None:
            model.requirements.append(requirement)
    reader.flush()
    return model
