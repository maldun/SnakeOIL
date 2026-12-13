# SPDX-License-Identifier: LGPL-3.0-or-later
"""The requirement reader: requirement classes and their constraints (N-2.2).

A requirement is a class decorated with `requirement(id=...)`. Its constraint is
read from the syntax tree into an expression tree (IF-006); nothing is run.
A requirement with a problem is reported once and left out of the model.
"""

import ast
import math

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import (
    AttributeDef,
    BinOp,
    BoolOp,
    Compare,
    Const,
    Expr,
    Implies,
    Neg,
    Not,
    PartDef,
    PartUsage,
    Path,
    Perform,
    RequirementDef,
    RequirementModel,
    StructureModel,
)
from snakeoil.reader.numbers import PILOT_INTEGERS, outside_pilot_range
from snakeoil.reader.source import decorator_text, source_name, written_name

COMPARE_OPS = {
    ast.Lt: "<",
    ast.LtE: "<=",
    ast.Eq: "==",
    ast.NotEq: "!=",
    ast.GtE: ">=",
    ast.Gt: ">",
}
ARITHMETIC_OPS = {ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.Div: "/"}


class _Stop(Exception):
    """A problem in one requirement: reported once, the requirement is dropped."""

    def __init__(self, node: ast.AST, name: str, message: str) -> None:
        super().__init__(message)
        self.node, self.name, self.message = node, name, message


def _unsupported(node: ast.AST, what: str) -> _Stop:
    return _Stop(node, source_name(node), f"unsupported {what}")


def _form(decorator: ast.expr) -> str | None:
    """'known' for `requirement` and `snakeoil.requirement`, 'unknown' for any other
    dotted name that ends in `requirement`, else None (REQ-RQR-029)."""
    target = decorator.func if isinstance(decorator, ast.Call) else decorator
    if isinstance(target, ast.Name):
        return "known" if target.id == "requirement" else None
    if isinstance(target, ast.Attribute) and target.attr == "requirement":
        base = target.value
        return (
            "known"
            if isinstance(base, ast.Name) and base.id == "snakeoil"
            else "unknown"
        )
    return None


def _requirement_decorators(node: ast.ClassDef) -> list[ast.expr]:
    """The decorators that are written as a requirement decorator, in any form."""
    return [d for d in node.decorator_list if _form(d) is not None]


def _decorator_id(node: ast.ClassDef) -> tuple[bool, str | None]:
    """(has a requirement decorator, the id of the first one or None)."""
    found = _requirement_decorators(node)
    if not found:
        return False, None
    first = found[0]
    if isinstance(first, ast.Call):
        for keyword in first.keywords:
            value = keyword.value
            if keyword.arg == "id" and isinstance(value, ast.Constant):
                return True, value.value if isinstance(value.value, str) else None
    return True, None


def _assigned_name(statement: ast.stmt) -> str | None:
    """The name a simple assignment or annotated assignment sets, else None."""
    if isinstance(statement, ast.Assign) and len(statement.targets) == 1:
        target = statement.targets[0]
    elif isinstance(statement, ast.AnnAssign):
        target = statement.target
    else:
        return None
    return target.id if isinstance(target, ast.Name) else None


class _Reader:
    def __init__(
        self, file: str, structure: StructureModel, diagnostics: Diagnostics
    ) -> None:
        self.file = file
        self.parts = {part.name: part for part in structure.parts}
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
            # the visibility and abstract marks are reported by the structure reader
            if _form(d) is None and written_name(d) not in (
                "abstract",
                "private",
                "public",
            ):
                message = f"the decorator '@{decorator_text(d)}' is not defined for the requirement '{node.name}'"
                self.report(d, node.name, message)
        for d in node.decorator_list:
            if _form(d) == "known" and isinstance(d, ast.Call):
                extra = [ast.unparse(a) for a in d.args] + [
                    ast.unparse(k) for k in d.keywords if k.arg != "id"
                ]
                if extra:
                    message = (
                        f"unsupported argument of the requirement decorator of "
                        f"'{node.name}': {', '.join(extra)}"
                    )
                    self.report(d, node.name, message)
        if node.keywords:
            shown = ", ".join(source_name(k) for k in node.keywords)
            message = f"unsupported class keyword of '{node.name}': {shown}"
            self.report(node, node.name, message)

    def requirement(
        self, node: ast.ClassDef, requirement_id: str | None
    ) -> RequirementDef | None:
        declared, subject = self.subject(node)
        if requirement_id is None:
            self.report(node, node.name, f"requirement '{node.name}' has no id")
        if not declared:
            self.report(
                node,
                node.name,
                f"requirement '{node.name}' has no subject: write subject = Part",
            )
        if requirement_id is not None and not self.unique(node, requirement_id):
            return None
        if requirement_id is None or subject is None:
            return None
        try:
            parameter, constraint, always = self.constraint(node, subject)
        except _Stop as stop:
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

    def constraint(
        self, node: ast.ClassDef, subject: PartDef
    ) -> tuple[str, Expr | None, bool]:
        members = [
            statement
            for statement in node.body
            if (
                isinstance(statement, ast.FunctionDef | ast.AsyncFunctionDef)
                and statement.name == "constraint"
            )
            or (
                isinstance(statement, ast.Assign)
                and len(statement.targets) == 1
                and isinstance(statement.targets[0], ast.Name)
                and statement.targets[0].id == "constraint"
            )
            or (
                isinstance(statement, ast.AnnAssign)
                and isinstance(statement.target, ast.Name)
                and statement.target.id == "constraint"
            )
        ]
        if len(members) > 1:
            raise _Stop(
                members[1],
                node.name,
                f"requirement '{node.name}' has more than one constraint",
            )
        if not members:
            unconstrained = (
                f"{subject.name[:1].lower()}{subject.name[1:]}_unconstrained"
            )
            return unconstrained, None, False
        member = members[0]
        if isinstance(member, ast.FunctionDef | ast.AsyncFunctionDef):
            plain = isinstance(member, ast.FunctionDef) and [
                d.id for d in member.decorator_list if isinstance(d, ast.Name)
            ] == ["staticmethod"]
            if not plain or len(member.decorator_list) != 1:
                raise _Stop(
                    member,
                    node.name,
                    f"the constraint of '{node.name}' must be a plain staticmethod:"
                    " not async and no other decorator",
                )
            assert isinstance(member, ast.FunctionDef)
            return self.function(member, subject)
        if isinstance(member, ast.AnnAssign):
            raise _Stop(
                member,
                node.name,
                f"unsupported constraint of the requirement '{node.name}': "
                "write constraint = ... without an annotation",
            )
        assert isinstance(member, ast.Assign)
        if not isinstance(member.value, ast.Lambda):
            raise _unsupported(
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
            raise _unsupported(
                function, "constraint: the return annotation is not bool"
            )
        if not (isinstance(annotation, ast.Name) and annotation.id == subject.name):
            message = f"parameter '{argument.arg}' needs the type annotation '{subject.name}' (the subject part)"
            raise _Stop(argument, argument.arg, message)
        body = list(function.body)
        if (
            body
            and isinstance(body[0], ast.Expr)
            and isinstance(body[0].value, ast.Constant)
        ):
            body = body[1:]
        if (
            len(body) != 1
            or not isinstance(body[0], ast.Return)
            or body[0].value is None
        ):
            offender = (
                body[0] if body and not isinstance(body[0], ast.Return) else function
            )
            raise _unsupported(
                offender, "statement in a constraint: only one return is allowed"
            )
        return self.expression(body[0].value, argument.arg, subject)

    @staticmethod
    def parameter_list(node: ast.AST, arguments: ast.arguments) -> None:
        """A constraint takes the subject as one plain parameter without a default."""
        if (
            len(arguments.posonlyargs) + len(arguments.args) != 1
            or arguments.vararg
            or arguments.kwarg
            or arguments.kwonlyargs
        ):
            raise _unsupported(node, "constraint: exactly one parameter is needed")
        if arguments.posonlyargs:
            message = (
                "constraint: the subject must be a plain parameter, not positional-only"
            )
            raise _unsupported(node, message)
        if arguments.defaults:
            raise _unsupported(node, "constraint: a parameter with a default")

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
                _Expressions(parameter, subject, self.parts).tree(node.args[0]),
                True,
            )
        return parameter, _Expressions(parameter, subject, self.parts).tree(node), False


class _Expressions:
    """Translation of one constraint expression."""

    def __init__(
        self, parameter: str, subject: PartDef, parts: dict[str, PartDef]
    ) -> None:
        self.parameter, self.subject, self.parts = parameter, subject, parts

    def tree(self, node: ast.expr) -> Expr:
        if isinstance(node, ast.Compare):
            return self.compare(node)
        if isinstance(node, ast.BoolOp):
            op = "and" if isinstance(node.op, ast.And) else "or"
            return BoolOp(op, [self.tree(v) for v in node.values])
        if isinstance(node, ast.UnaryOp):
            return self.unary(node)
        if isinstance(node, ast.BinOp):
            symbol = ARITHMETIC_OPS.get(type(node.op))
            if symbol is None:
                raise _unsupported(node, f"operator {type(node.op).__name__}")
            return BinOp(symbol, self.tree(node.left), self.tree(node.right))
        if isinstance(node, ast.Constant):
            return self.constant(node)
        if isinstance(node, ast.Attribute):
            return self.path(node)
        if isinstance(node, ast.Call):
            return self.call(node)
        raise _unsupported(node, f"construct {type(node).__name__} in a constraint")

    def compare(self, node: ast.Compare) -> Expr:
        operands = [self.tree(node.left), *[self.tree(c) for c in node.comparators]]
        comparisons: list[Expr] = []
        for index, operator in enumerate(node.ops):
            symbol = COMPARE_OPS.get(type(operator))
            if symbol is None:
                raise _unsupported(node, f"comparison {type(operator).__name__}")
            comparisons.append(Compare(symbol, operands[index], operands[index + 1]))
        return comparisons[0] if len(comparisons) == 1 else BoolOp("and", comparisons)

    def unary(self, node: ast.UnaryOp) -> Expr:
        if isinstance(node.op, ast.Not):
            return Not(self.tree(node.operand))
        if isinstance(node.op, ast.USub):
            operand = node.operand
            number = operand.value if isinstance(operand, ast.Constant) else None
            if isinstance(number, bool):
                raise _unsupported(node, "negation of a bool: use not")
            if isinstance(number, int | float) and not isinstance(number, bool):
                negated = ast.Constant(value=-number)
                return self.constant(ast.copy_location(negated, node))
            return Neg(self.tree(operand))
        raise _unsupported(node, f"operator {type(node.op).__name__}")

    def constant(self, node: ast.Constant) -> Const:
        value = node.value
        if outside_pilot_range(value):
            raise _unsupported(node, f"number outside {PILOT_INTEGERS}")
        if isinstance(value, bool | int | str) or (
            isinstance(value, float) and math.isfinite(value)
        ):
            return Const(value)
        raise _unsupported(node, "literal")

    def call(self, node: ast.Call) -> Expr:
        if (
            isinstance(node.func, ast.Name)
            and node.func.id == "implies"
            and len(node.args) == 2
            and not node.keywords
        ):
            return Implies(self.tree(node.args[0]), self.tree(node.args[1]))
        if isinstance(node.func, ast.Name) and node.func.id == "always":
            raise _unsupported(node, "use of always: only around the whole constraint")
        raise _unsupported(node, "call in a constraint: only implies and always")

    def path(self, node: ast.Attribute) -> Path:
        names: list[str] = []
        current: ast.expr = node
        while isinstance(current, ast.Attribute):
            names.append(current.attr)
            current = current.value
        if not (isinstance(current, ast.Name) and current.id == self.parameter):
            raise _unsupported(node, "path: it must start at the parameter")
        names.reverse()
        part = self.subject
        for index, name in enumerate(names):
            member = next(
                (
                    m
                    for m in part.members
                    if not isinstance(m, Perform) and m.name == name
                ),
                None,
            )
            last = index == len(names) - 1
            if member is None:
                raise _Stop(
                    node, name, f"unknown member '{name}' of part '{part.name}'"
                )
            if isinstance(member, AttributeDef) and last:
                break
            if isinstance(member, PartUsage) and not last:
                part = self.parts[member.type]
                continue
            kind = "part" if isinstance(member, PartUsage) else "port"
            raise _Stop(
                node,
                name,
                f"unsupported member '{name}' ({kind}) in a path: only attributes of parts",
            )
        return Path(names)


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


def read_requirements(
    source: str, file: str, structure: StructureModel, diagnostics: Diagnostics
) -> RequirementModel:
    """Read the requirement classes of a model; problems go to the diagnostics."""
    try:
        tree = ast.parse(source, filename=file)
    except SyntaxError:
        return RequirementModel()  # the structure reader has reported it
    reader = _Reader(file, structure, diagnostics)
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
        if id(node) not in top:
            reader.report(
                node,
                node.name,
                f"requirement class '{node.name}' must be at the top level of the file",
            )
        elif len(found := _requirement_decorators(node)) > 1:
            reader.report(
                node,
                node.name,
                f"class '{node.name}' has more than one requirement decorator",
            )
        elif _form(found[0]) == "unknown":
            reader.report(
                node,
                node.name,
                f"class '{node.name}' has an unknown form of the requirement decorator: "
                "write @requirement or @snakeoil.requirement",
            )
        elif any(
            isinstance(b, ast.Name) and b.id == "StateMachine" for b in node.bases
        ):
            continue  # the structure reader reports the decorator of a machine
        else:
            reader.lost(node)
            requirement = reader.requirement(node, requirement_id)
            if requirement is not None:
                model.requirements.append(requirement)
    reader.flush()
    return model
