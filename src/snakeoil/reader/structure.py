# SPDX-License-Identifier: LGPL-3.0-or-later
"""The structure reader: parts, attributes, ports and unit types (N-2.1).

A model is read from its syntax tree only, never executed (REQ-SRD-001).
"""

import ast
import math
from pathlib import Path

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import (
    AttributeDef,
    Member,
    PartDef,
    PartUsage,
    PortDecl,
    SignaturePort,
    StructureModel,
    UnitType,
)
from snakeoil.reader.source import source_name

SCALARS = ("int", "float", "bool", "str")


def _base_names(node: ast.ClassDef) -> list[str]:
    return [base.id for base in node.bases if isinstance(base, ast.Name)]


def _unit_base(node: ast.ClassDef) -> str | None:
    """The scalar a class derives from (`float` for `class Celsius(float)`), if any."""
    names = _base_names(node)
    return names[0] if len(node.bases) == 1 and names and names[0] in SCALARS else None


def _type_name(annotation: ast.expr | None) -> str | None:
    """The name of a type annotation such as `Celsius`; None if it is no name."""
    return annotation.id if isinstance(annotation, ast.Name) else None


def _literal(node: ast.expr | None) -> tuple[bool, int | float | str | bool | None]:
    """A plain literal default: (True, value); no default: (True, None)."""
    if node is None:
        return True, None
    if isinstance(node, ast.Constant) and isinstance(node.value, int | float | str):
        if isinstance(node.value, float) and not math.isfinite(node.value):
            return False, None
        return True, node.value
    if (
        isinstance(node, ast.UnaryOp)
        and isinstance(node.op, ast.USub)
        and isinstance(node.operand, ast.Constant)
        and isinstance(node.operand.value, int | float)
        and not isinstance(node.operand.value, bool)
    ):
        return True, -node.operand.value
    return False, None


class _Reader:
    """Reads one model file; problems go to the diagnostics."""

    def __init__(self, file: str, diagnostics: Diagnostics) -> None:
        self.file = file
        self.diagnostics = diagnostics
        self.known: set[str] = set(SCALARS)

    def problem(self, node: ast.AST, name: str, message: str) -> None:
        line = getattr(node, "lineno", 0)
        column = getattr(node, "col_offset", 0) + 1
        self.diagnostics.report(
            Problem(self.file, line, column, name, "error", message)
        )

    def read(self, tree: ast.Module) -> StructureModel:
        model = StructureModel(module=Path(self.file).stem)
        classes = [n for n in tree.body if isinstance(n, ast.ClassDef)]
        part_names = {
            c.name for c in classes if _base_names(c) == ["Part"] and len(c.bases) == 1
        }
        self.known |= part_names | {c.name for c in classes if _unit_base(c)}
        for node in classes:
            kind = self.classify(node, part_names)
            if kind == "part":
                model.parts.append(self.part(node))
            elif kind == "unit":
                model.unit_types.append(
                    UnitType(node.name, _base_names(node)[0], node.lineno)
                )
                self.check_unit_body(node)
        return model

    def classify(self, node: ast.ClassDef, part_names: set[str]) -> str:
        """part, unit, plain (no base: ignored) or bad (reported as unsupported)."""
        if not node.bases:
            return "plain"
        names = _base_names(node)
        if len(names) != len(node.bases):
            self.problem(
                node,
                node.name,
                f"unsupported base class of '{node.name}': use a plain name",
            )
        elif len(names) > 1:
            self.problem(
                node, node.name, f"unsupported: '{node.name}' has several base classes"
            )
        elif names[0] == "Part":
            return "part"
        elif names[0] in part_names:
            message = f"unsupported: '{node.name}' derives from the part '{names[0]}'"
            self.problem(node, node.name, message)
        elif names[0] in SCALARS:
            return "unit"
        else:
            self.problem(
                node, node.name, f"unsupported base class '{names[0]}' of '{node.name}'"
            )
        return "bad"

    def check_unit_body(self, node: ast.ClassDef) -> None:
        for statement in node.body:
            if not (isinstance(statement, ast.Pass) or _is_docstring(statement)):
                kind = type(statement).__name__
                message = f"unsupported construct in unit type '{node.name}': {kind}"
                self.problem(statement, source_name(statement), message)

    def part(self, node: ast.ClassDef) -> PartDef:
        part = PartDef(node.name, node.lineno, [])
        for statement in node.body:
            member = self.member(statement, node.name)
            if member is not None:
                part.members.append(member)
        return part

    def member(self, statement: ast.stmt, part: str) -> Member | None:
        if isinstance(statement, ast.AnnAssign) and isinstance(
            statement.target, ast.Name
        ):
            return self.annotated(statement, statement.target.id)
        if isinstance(statement, ast.Assign):
            for target in statement.targets:
                if isinstance(target, ast.Name):
                    message = f"member '{target.id}' has no type annotation"
                    self.problem(statement, target.id, message)
            return None
        if isinstance(statement, ast.FunctionDef) and any(
            isinstance(d, ast.Name) and d.id == "port" for d in statement.decorator_list
        ):
            return self.signature_port(statement)
        if isinstance(statement, ast.Pass) or _is_docstring(statement):
            return None
        kind = type(statement).__name__
        message = f"unsupported construct in part '{part}': {kind}"
        self.problem(statement, source_name(statement), message)
        return None

    def type_name(self, annotation: ast.expr | None, context: str) -> str | None:
        """A known type name, or None after reporting the problem."""
        if isinstance(annotation, ast.Name):
            if annotation.id in self.known:
                return annotation.id
            self.problem(annotation, annotation.id, f"undefined type '{annotation.id}'")
            return None
        if annotation is not None:
            self.problem(
                annotation, context, f"unsupported type expression for '{context}'"
            )
        return None

    def annotated(self, statement: ast.AnnAssign, name: str) -> Member | None:
        annotation = statement.annotation
        if isinstance(annotation, ast.Subscript) and isinstance(
            annotation.value, ast.Name
        ):
            kind, inner = annotation.value.id, annotation.slice
            if kind == "attribute":
                return self.attribute(statement, name, self.type_name(inner, name))
            if kind == "Port" and isinstance(inner, ast.Tuple) and len(inner.elts) == 2:
                direction = _type_name(inner.elts[0])
                port_type = self.type_name(inner.elts[1], name)
                if direction not in ("In", "Out"):
                    self.problem(
                        statement, name, f"unsupported port direction for '{name}'"
                    )
                elif port_type:
                    return PortDecl(
                        name, direction.lower(), port_type, statement.lineno
                    )
                return None
            self.problem(statement, name, f"unsupported annotation for '{name}'")
            return None
        type_name = self.type_name(annotation, name)
        if type_name is None:
            return None
        return PartUsage(name, type_name, statement.lineno)

    def attribute(
        self, statement: ast.AnnAssign, name: str, type_name: str | None
    ) -> AttributeDef | None:
        if type_name is None:
            return None
        plain, default = _literal(statement.value)
        if not plain:
            self.problem(statement, name, f"unsupported default value of '{name}'")
            default = None
        return AttributeDef(name, type_name, default, statement.lineno)

    def signature_port(self, function: ast.FunctionDef) -> SignaturePort | None:
        arguments = function.args
        if (
            arguments.vararg
            or arguments.kwarg
            or arguments.kwonlyargs
            or arguments.posonlyargs
            or not arguments.args
            or arguments.args[0].arg != "self"
        ):
            message = f"unsupported parameters of the port '{function.name}': only self and annotated parameters"
            self.problem(function, function.name, message)
            return None
        inputs: list[tuple[str, str]] = []
        for argument in function.args.args[1:]:  # the first parameter is self
            if argument.annotation is None:
                message = f"parameter '{argument.arg}' has no type annotation"
                self.problem(argument, argument.arg, message)
                continue
            inputs.append(
                (argument.arg, self.type_name(argument.annotation, argument.arg) or "")
            )
        output = None
        if function.returns is not None and not (
            isinstance(function.returns, ast.Constant)
            and function.returns.value is None
        ):
            output = self.type_name(function.returns, function.name)
        return SignaturePort(function.name, inputs, output, function.lineno)


def _is_docstring(statement: ast.stmt) -> bool:
    return (
        isinstance(statement, ast.Expr)
        and isinstance(statement.value, ast.Constant)
        and isinstance(statement.value.value, str)
    )


def read_source(source: str, file: str, diagnostics: Diagnostics) -> StructureModel:
    """Read model source text into a structure model.

    A source that is not valid Python gives an error at the first syntax error
    and an empty model; other problems are reported while the rest is still read.
    """
    try:
        tree = ast.parse(source, filename=file)
    except SyntaxError as error:
        problem = Problem(
            file, error.lineno or 0, error.offset or 0, "syntax", "error", error.msg
        )
        diagnostics.report(problem)
        return StructureModel(module=Path(file).stem)
    return _Reader(file, diagnostics).read(tree)


def read_model(path: Path, diagnostics: Diagnostics) -> StructureModel:
    """Read a model file into a structure model."""
    return read_source(path.read_text(encoding="utf-8-sig"), str(path), diagnostics)
