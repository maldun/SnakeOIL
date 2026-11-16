# SPDX-License-Identifier: LGPL-3.0-or-later
"""The structure reader: parts, attributes, ports and unit types (N-2.1).

A model is read from its syntax tree only, never executed (REQ-SRD-001).
"""

import ast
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

SCALARS = ("int", "float", "bool", "str")


def _base_names(node: ast.ClassDef) -> list[str]:
    return [base.id for base in node.bases if isinstance(base, ast.Name)]


def _type_name(annotation: ast.expr | None) -> str | None:
    """The name of a type annotation such as `Celsius`; None if it is no name."""
    return annotation.id if isinstance(annotation, ast.Name) else None


def _literal(node: ast.expr | None) -> tuple[bool, int | float | str | bool | None]:
    """A plain literal default: (True, value); no default: (True, None)."""
    if node is None:
        return True, None
    if isinstance(node, ast.Constant) and isinstance(node.value, int | float | str):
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

    def problem(self, node: ast.AST, name: str, message: str) -> None:
        line = getattr(node, "lineno", 0)
        column = getattr(node, "col_offset", 0) + 1
        self.diagnostics.report(
            Problem(self.file, line, column, name, "error", message)
        )

    def read(self, tree: ast.Module) -> StructureModel:
        model = StructureModel(module=Path(self.file).stem)
        classes = [n for n in tree.body if isinstance(n, ast.ClassDef)]
        part_names = {c.name for c in classes if "Part" in _base_names(c)}
        for node in classes:
            bases = _base_names(node)
            if "Part" in bases:
                model.parts.append(self.part(node, part_names))
            elif len(bases) == 1 and bases[0] in SCALARS:
                model.unit_types.append(UnitType(node.name, bases[0], node.lineno))
        return model

    def part(self, node: ast.ClassDef, part_names: set[str]) -> PartDef:
        part = PartDef(node.name, node.lineno, [])
        for statement in node.body:
            member = self.member(statement, part_names)
            if member is not None:
                part.members.append(member)
        return part

    def member(self, statement: ast.stmt, part_names: set[str]) -> Member | None:
        if isinstance(statement, ast.AnnAssign) and isinstance(
            statement.target, ast.Name
        ):
            return self.annotated(statement, statement.target.id, part_names)
        if isinstance(statement, ast.FunctionDef) and any(
            isinstance(d, ast.Name) and d.id == "port" for d in statement.decorator_list
        ):
            return self.signature_port(statement)
        return None

    def annotated(
        self, statement: ast.AnnAssign, name: str, part_names: set[str]
    ) -> Member | None:
        annotation = statement.annotation
        if isinstance(annotation, ast.Subscript) and isinstance(
            annotation.value, ast.Name
        ):
            kind, inner = annotation.value.id, annotation.slice
            if kind == "attribute":
                return self.attribute(statement, name, _type_name(inner))
            if kind == "Port" and isinstance(inner, ast.Tuple) and len(inner.elts) == 2:
                direction = _type_name(inner.elts[0])
                port_type = _type_name(inner.elts[1])
                if direction in ("In", "Out") and port_type:
                    return PortDecl(
                        name, direction.lower(), port_type, statement.lineno
                    )
            return None
        type_name = _type_name(annotation)
        if type_name in part_names and type_name is not None:
            return PartUsage(name, type_name, statement.lineno)
        return None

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

    def signature_port(self, function: ast.FunctionDef) -> SignaturePort:
        arguments = function.args.args[1:]  # the first parameter is self
        inputs = [(a.arg, _type_name(a.annotation) or "") for a in arguments]
        output = _type_name(function.returns)
        return SignaturePort(function.name, inputs, output, function.lineno)


def read_source(source: str, file: str, diagnostics: Diagnostics) -> StructureModel:
    """Read model source text into a structure model."""
    return _Reader(file, diagnostics).read(ast.parse(source, filename=file))


def read_model(path: Path, diagnostics: Diagnostics) -> StructureModel:
    """Read a model file into a structure model."""
    return read_source(path.read_text(), str(path), diagnostics)
