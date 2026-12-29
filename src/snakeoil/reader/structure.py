# SPDX-License-Identifier: MPL-2.0
"""The structure reader: parts, attributes, ports and unit types (N-2.1).

A model is read from its syntax tree only, never executed (REQ-SRD-001).
"""

import ast
import math
import re
from collections.abc import Callable, Generator, Mapping
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol, TypeGuard

from snakeoil.constants import MAX_PARTS
from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import (
    ActionUsage,
    AssertConstraint,
    AttributeDef,
    AttributeType,
    Const,
    ImportDecl,
    Interface,
    Member,
    NestedPart,
    PartDef,
    PartUsage,
    PortDecl,
    PortDefinition,
    PortUsage,
    SignaturePort,
    StateMachineDef,
    StructureModel,
    UnitType,
)
from snakeoil.reader.actions import (
    ActionReader,
    has_action_base,
    only_action_base,
)
from snakeoil.reader.connections import (
    EndResolver,
    Formula,
    ReplacementCheck,
    Report,
    ValueTypes,
    bind_call,
    bound_value,
    formula_call,
    formula_value,
    is_own_value,
    is_relation_decorator,
    relation,
)
from snakeoil.reader.derivations import DerivationReader
from snakeoil.reader.packages import PackageReader
from snakeoil.support.constants import MAX_INTEGER, PILOT_INTEGERS
from snakeoil.support.imports import (
    FileImports,
    ParsedFile,
    not_imported,
    type_names,
)
from snakeoil.support.inheritance import DeclaredAgain, Hierarchy
from snakeoil.support.names import quote
from snakeoil.support.numbers import outside_pilot_range
from snakeoil.support.reader_constants import ALLOWED_MODULES, CLASS_DECORATORS, SCALARS
from snakeoil.support.source import (
    decorator_text,
    doc_lines,
    has_machine_base,
    is_requirement_decorator,
    keyword_note,
    module_name,
    requirement_classes,
    source_name,
    written_name,
)


def _base_names(node: ast.ClassDef) -> list[str]:
    return [base.id for base in node.bases if isinstance(base, ast.Name)]


def _unit_base(node: ast.ClassDef) -> str | None:
    """The scalar a class derives from (`float` for `class Celsius(float)`), if any."""
    names = _base_names(node)
    return names[0] if len(node.bases) == 1 and names and names[0] in SCALARS else None


def _only_base(node: ast.ClassDef, base: str) -> bool:
    return _base_names(node) == [base] and len(node.bases) == 1


def _subscripted(annotation: ast.expr | None) -> str | None:
    """The name before the brackets of `Port[...]`; None for any other annotation."""
    if isinstance(annotation, ast.Subscript) and isinstance(annotation.value, ast.Name):
        return annotation.value.id
    return None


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


class MachineReader(Protocol):
    """What the structure reader needs of the state reader (N-2.3): one class to one machine."""

    def machine(self, node: ast.ClassDef) -> StateMachineDef | None: ...


MachineFactory = Callable[["_Reader", Hierarchy, Mapping[str, PartDef]], MachineReader]
"""Makes the state reader of one file; N-2 wires it in (`reader/__init__.py`)."""


class FormulaReading(Protocol):
    """What the structure reader needs of the formula reader (N-2, A-88)."""

    def read(self, part: PartDef, formula: Formula) -> None: ...


FormulaFactory = Callable[[Hierarchy, ValueTypes, Report, int], FormulaReading]
"""Makes the formula reader of one file; N-2 wires it in (`reader/__init__.py`)."""


class _Reader:
    """Reads one model file; problems go to the diagnostics."""

    def __init__(
        self,
        file: str,
        diagnostics: Diagnostics,
        machines: MachineFactory,
        imports: FileImports,
        formulas: FormulaFactory,
        max_parts: int,
    ) -> None:
        self.file = file
        self.imports = imports
        self.machines = machines
        self.formula_factory, self.max_parts = formulas, max_parts
        self.formulas: list[Formula] = []
        self.diagnostics = diagnostics
        self.known: set[str] = set(SCALARS)
        self.port_defs: set[str] = set()
        self.part_names: set[str] = set()
        self.run_subjects: set[str] = set()  # what an example run can take
        self.actions = ActionReader(self, set())
        self.usage_statements: list[ast.Assign] = []
        self.marks: list[_Mark] = []
        self.pending: list[_Pending] = []
        self.packages = PackageReader(self.problem)
        self.known_parts = dict(imports.parts)
        self.many_usages: set[int] = set()
        self.statements: dict[int, ast.stmt] = {}  # of each member, by its id
        self.valueless: set[int] = set()  # part and port members without a value
        self.types = ValueTypes(dict(imports.unit_bases), {}, imports.feature_types)
        self.hierarchy = Hierarchy(
            self.known_parts,
            imports.general_parts,
            imports.member_parts,
            imports.part_modules,
        )
        self.ends = EndResolver(
            self.hierarchy,
            self.many_usages,
            self.valueless,
            self.types,
            self.problem,
        )

    def problem(
        self, node: ast.AST, name: str, message: str, kind: str = "error"
    ) -> None:
        line = getattr(node, "lineno", 0)
        column = getattr(node, "col_offset", 0) + 1
        self.diagnostics.report(Problem(self.file, line, column, name, kind, message))

    def type_parameters(self, tree: ast.Module) -> None:
        """Type parameters of a class or of a method of a class are never read: an error.

        Functions outside a class are not part of the model, nor is anything inside a
        function (REQ-SRD-027, REQ-SRD-127).
        """
        functions = (ast.FunctionDef, ast.AsyncFunctionDef)
        pending: list[ast.AST] = [tree]
        while pending:
            node = pending.pop(0)
            pending.extend(
                c for c in ast.iter_child_nodes(node) if not isinstance(c, functions)
            )
            if not isinstance(node, ast.ClassDef):
                continue
            methods = [
                n
                for n in node.body
                if isinstance(n, ast.FunctionDef | ast.AsyncFunctionDef)
            ]
            for item in [node, *methods]:
                if item.type_params:
                    message = f"unsupported: '{item.name}' has type parameters, which are not read"
                    self.problem(item, item.name, message)

    def read(self, tree: ast.Module) -> StructureModel:
        model = StructureModel(module=module_name(self.file))
        classes = [n for n in tree.body if isinstance(n, ast.ClassDef)]
        model.doc = doc_lines(ast.get_docstring(tree, clean=False))
        self.late_strings(tree.body)
        self.type_parameters(tree)
        self.packages.read_imports(tree, model)
        self.read_file_imports(model)
        self.packages.scan_aliases(tree)
        self.actions.action_names = {c.name for c in classes if only_action_base(c)}
        part_names = _part_names(
            [c for c in classes if not _is_context(c)], self.imports.of(PartDef)
        )
        self.actions.part_names = part_names
        self.part_names = part_names
        machine_names = {c.name for c in classes if has_machine_base(c)}
        self.run_subjects = (
            _part_names(classes, self.imports.of(PartDef)) | machine_names
        )
        self.derivations = DerivationReader(
            self, part_names, {c.name for c in classes}, set(self.packages.alias_lines)
        )
        self.requirement_classes = requirement_classes(classes)
        self.read_top_level(tree, model)
        attribute_names = {c.name for c in classes if _only_base(c, "Attribute")}
        self.port_defs = {
            c.name for c in classes if _only_base(c, "PortDef")
        } | self.imports.of(PortDefinition)
        self.known |= (
            part_names | attribute_names | {c.name for c in classes if _unit_base(c)}
        ) | set(self.packages.imported)
        units = {c.name: base for c in classes if (base := _unit_base(c))}
        self.types.declare(
            type_names(
                model.module,
                [
                    *attribute_names,
                    *self.port_defs - self.imports.of(PortDefinition),
                    *units,
                ],
                self.imports.names,
            ),
            attribute_names,
            units,
        )
        self.prepare_actions(classes, model)
        machines: list[ast.ClassDef] = []
        derived = self.derived_classes()
        for node in classes:
            kind = self.kind_of(node, part_names)
            if kind == "action":
                continue
            if kind in derived:
                derived[kind].append(node)
            if kind == "machine":
                machines.append(node)
            self.read_definition(kind, node, model)
        self.report_conflicts(classes, model)
        self.read_derivations(tree, model, derived)
        self.read_formulas(model)  # after the contexts: they collect formulas too
        self.resolve_marks(model)  # after the contexts: they have part members too
        self.record_replaced(model)  # after the marks: a wrong one is taken back
        self.check_replaced(model)  # after the formulas: they cannot be replaced
        self.packages.names = (
            part_names
            | attribute_names
            | self.port_defs
            | {u.name for u in model.unit_types}
            | {d.name for d in model.requirement_defs}
            | {d.name for d in model.derivation_defs}
            | {u.name for u in model.usages}
            | {c.name for c in model.contexts}
        )
        self.packages.defined_at = {
            c.name: c.lineno for c in classes if c.name in self.packages.names
        } | {u.name: u.line for u in model.usages}
        self.packages.read_statements(tree, model)
        self.read_machines(machines, model)
        return model

    def read_formulas(self, model: StructureModel) -> None:
        """Read the formulas of the parts; all of their members are known now."""
        reader = self.formula_factory(
            self.hierarchy, self.types, self.problem, self.max_parts
        )
        parts = {part.name: part for part in model.parts}
        for formula in self.formulas:
            if formula.owner in parts:
                reader.read(parts[formula.owner], formula)
            else:  # a usage context
                message = "a relation or a formula stands in a part class"
                self.problem(formula.node, formula.owner, message)

    def formula_inside(self, function: ast.FunctionDef) -> bool:
        """Report a relation or a formula in the body of a method (REQ-DGN-049)."""
        call = formula_call(function)
        if call is not None:
            message = "a relation or a formula stands in a part class, not in a method"
            self.problem(call, function.name, message)
        return call is not None

    def formulas_in_actions(self, machine: ast.ClassDef) -> None:
        """An entry or exit action is kept as text, so a call in it would pass."""
        for node in ast.walk(machine):
            if isinstance(node, ast.FunctionDef) and _is_action_method(node):
                self.formula_inside(node)

    def report_conflicts(
        self, classes: list[ast.ClassDef], model: StructureModel
    ) -> None:
        """Warn where SysML keeps two members and Python takes one of them.

        A class below one with such a warning gets none for the same name.

        Requirements: REQ-DGN-045.
        """
        nodes = {node.lineno: node for node in classes}
        for part in model.parts:
            found = self.hierarchy.conflicts(part)
            if not found:
                continue
            known = {
                name
                for general in self.hierarchy.generals_of(part)
                for name in self.hierarchy.conflicts(general)
            }
            for name in sorted(found.keys() - known):
                self.report_conflict(nodes[part.line], name, found[name])

    def report_conflict(
        self, node: ast.ClassDef, name: str, owners: list[PartDef]
    ) -> None:
        shown = " and ".join(f"'{owner.name}'" for owner in owners)
        message = (
            f"'{node.name}' inherits '{name}' from {shown}: Python takes the one of "
            f"'{owners[0].name}', SysML keeps both; declare '{name}' in '{node.name}'"
        )
        self.problem(node, node.name, message, "warning")

    def read_file_imports(self, model: StructureModel) -> None:
        """Names of other model files are imports like those of the library (FR-14)."""
        for imported in self.imports.names:
            declaration = ImportDecl(
                quote(imported.module), imported.name, imported.line
            )
            model.imports.append(declaration)
            self.packages.imported[imported.name] = declaration
            if isinstance(imported.definition, PortDefinition):
                features = {f.name for f in imported.definition.features}
                self.actions.port_features[imported.name] = features

    def read_top_level(self, tree: ast.Module, model: StructureModel) -> None:
        """Check every statement of the module; collect the action usages."""
        for statement in tree.body:
            usage = self.check_top_level(statement)
            if usage is not None:
                model.action_usages.append(usage)

    @staticmethod
    def derived_classes() -> dict[str, list[ast.ClassDef]]:
        return {"requirement": [], "derivation": [], "context": []}

    def read_derivations(
        self,
        tree: ast.Module,
        model: StructureModel,
        derived: dict[str, list[ast.ClassDef]],
    ) -> None:
        """Requirement and derivation definitions, part usages, contexts (slice 9)."""
        mine = {id(n) for nodes in derived.values() for n in nodes}
        mine |= {id(s) for s in self.usage_statements}
        first = {i.name: i.line for i in self.packages.imported.values()}
        taken = self.derivations.check_names(tree, mine, first)
        kept = {k: [n for n in v if id(n) not in taken] for k, v in derived.items()}
        usages = [s for s in self.usage_statements if id(s) not in taken]
        self.derivations.read(model, kept, usages)
        classes = [n for n in tree.body if isinstance(n, ast.ClassDef)]
        self.check_import_clashes([c for c in classes if id(c) not in mine])
        usage_names = {c.name for c in model.contexts} | {u.name for u in model.usages}
        self.packages.usage_names = usage_names
        self.packages.hidden = {c.name for c in model.contexts} | {
            u.name for u in model.usages if u.name[:1].isupper()
        }

    def check_import_clashes(self, classes: list[ast.ClassDef]) -> None:
        """A definition with the name of an import is an error (the checkers reject it too)."""
        for node in classes:
            declaration = self.packages.imported.get(node.name)
            if declaration is not None:
                message = (
                    f"'{node.name}' is already taken by the import of "
                    f"{declaration.package}::{declaration.name} (line {declaration.line})"
                )
                self.problem(node, node.name, message)

    def late_strings(self, body: list[ast.stmt]) -> None:
        """Warn about strings that are no docstring, in source order (REQ-SRD-089)."""
        for index, statement in enumerate(body):
            if isinstance(statement, ast.ClassDef) and not any(
                is_requirement_decorator(d) for d in statement.decorator_list
            ):
                self.late_strings(statement.body)
            elif index > 0 and _is_docstring(statement):
                message = "this string is not the first statement of the module or of a class, so it is no documentation and is ignored"
                self.problem(statement, "string", message, "warning")

    def read_machines(self, nodes: list[ast.ClassDef], model: StructureModel) -> None:
        """Read the state machines after the parts: their guards read the subject's features."""
        parts = self.imports.parts | {p.name: p for p in model.parts}
        imports = self.imports
        hierarchy = Hierarchy(
            parts, imports.general_parts, imports.member_parts, imports.part_modules
        )
        reader = self.machines(self, hierarchy, imports.named_parts(model.parts))
        for node in nodes:
            self.formulas_in_actions(node)
            machine = reader.machine(node)
            if machine is not None:
                model.state_machines.append(machine)

    def prepare_actions(
        self, classes: list[ast.ClassDef], model: StructureModel
    ) -> None:
        """Read the action classes first: performs in parts refer to them."""
        for node in classes:
            if _only_base(node, "PortDef"):
                self.actions.port_features[node.name] = {
                    s.target.id
                    for s in node.body
                    if isinstance(s, ast.AnnAssign) and isinstance(s.target, ast.Name)
                }
        for usage in model.action_usages:
            self.actions.usages[usage.name] = usage.type
        for node in classes:
            if only_action_base(node):
                model.action_defs.append(self.actions.definition(node))

    def check_top_level(self, statement: ast.stmt) -> ActionUsage | None:
        """Only imports, the docstring, classes and action usages are model.

        Returns the action usage of an assignment `x = X()`; the rest is ignored.
        """
        if self.packages.claims(statement):
            return None
        if self.out_of_place(statement):
            return None
        if isinstance(statement, ast.Assign):
            usage = self.actions.usage(statement)
            if usage is not None or self.actions.is_usage_statement(statement):
                return usage
        if (
            isinstance(statement, ast.Assign)
            and self.derivations.claims(statement)
            and not _connect_call(statement.value)
        ):
            self.usage_statements.append(statement)
            return None
        self.check_other(statement)
        return None

    def out_of_place(self, statement: ast.stmt) -> bool:
        """Report a form of a part class that stands outside one."""
        if bind_call(statement) is not None:
            self.ends.malformed(statement)  # REQ-DGN-039
            return True
        return self.misplaced(statement)

    def misplaced(self, statement: ast.stmt) -> bool:
        """Report a relation or a formula outside a part class (REQ-DGN-049)."""
        if isinstance(statement, ast.ClassDef) or _is_requirement(statement):
            return False  # a requirement's own reader reports a call inside it
        found = formula_call(statement) is not None or _is_marked_relation(statement)
        if found:
            message = "a relation or a formula stands in a part class"
            self.problem(statement, source_name(statement), message)
        return found

    def check_other(self, statement: ast.stmt) -> None:
        if isinstance(statement, ast.Import | ast.ImportFrom):
            self.check_import(statement)
            return
        if isinstance(statement, ast.FunctionDef | ast.AsyncFunctionDef):
            self.check_function(statement)
            return
        if isinstance(statement, ast.ClassDef) or _is_docstring(statement):
            return  # late strings: see late_strings
        if isinstance(statement, ast.Assign) and _connect_call(statement.value):
            target = statement.targets[0]
            name = target.id if isinstance(target, ast.Name) else "connect"
            message = f"connect(...) must be inside a part class, '{name}' is not read"
            self.problem(statement, name, message)
            return
        message = "this statement is not part of the model and is ignored"
        self.problem(statement, source_name(statement), message, "warning")

    def check_function(self, function: ast.FunctionDef | ast.AsyncFunctionDef) -> None:
        """An example run is an error (REQ-SRD-127); a helper stays silent.

        A helper may hold a requirement class, which its reader reports (TC-RQR-022).
        """
        if any(is_requirement_decorator(d) for d in function.decorator_list):
            return  # the requirement reader's
        taken = [n for n in _parameter_types(function) if n in self.run_subjects]
        if taken:
            message = (
                f"'{function.name}' takes '{taken[0]}' of the model: "
                "example runs are not supported yet"
            )
            self.problem(function, function.name, message)
            return
        if any(_is_unsafe(d) for d in function.decorator_list):
            message = f"unsafe code remains: '{function.name}' is not checked"
        else:
            message = f"'{function.name}' has no mark and is left out"
        self.problem(function, function.name, message, "warning")

    def check_import(self, statement: ast.Import | ast.ImportFrom) -> None:
        """Imports of other modules are not part of the model (REQ-SRD-093)."""
        if isinstance(statement, ast.ImportFrom):
            if statement.level:
                module = "." * statement.level + (statement.module or "")
                foreign = [module]
            else:
                foreign = [statement.module or ""]
                foreign = [m for m in foreign if not _allowed_module(m)]
        else:
            foreign = [a.name for a in statement.names if not _allowed_module(a.name)]
        if foreign:
            shown = ", ".join(foreign)
            message = f"the import of '{shown}' is not part of the model and is ignored"
            self.problem(statement, shown, message, "warning")

    def alias_as_type(self, node: ast.AST, name: str) -> bool:
        """Report an alias used as a type (REQ-SRD-092); True if it was one."""
        if name not in self.packages.alias_lines:
            return False
        message = f"'{name}' is an alias, and an alias is no type name: use the name it stands for"
        self.problem(node, name, message)
        return True

    def classify(self, node: ast.ClassDef, part_names: set[str]) -> str:
        """part, unit, plain (the requirement reader's) or bad (reported as unsupported)."""
        if not node.bases:
            return self.classify_without_base(node)
        derived = self.classify_derivation(node)
        if derived is not None:
            return derived
        if has_action_base(node) or has_machine_base(node):
            return self.classify_action(node)
        names = _base_names(node)
        if len(set(names)) != len(names):
            return self.classify_repeated(node, part_names)
        if len(names) != len(node.bases):
            self.problem(
                node,
                node.name,
                f"unsupported base class of '{node.name}': use a plain name",
            )
            return "bad"
        return self.classify_plain_bases(node, names, part_names)

    def classify_plain_bases(
        self, node: ast.ClassDef, names: list[str], part_names: set[str]
    ) -> str:
        """A class whose bases are all plain names: part, or other, or a problem."""
        if set(names) & self.requirement_classes:
            return "plain"  # a version: the requirement reader's
        if node.name in part_names:
            return "part"
        if "Part" in names or any(n in part_names for n in names):
            message = f"unsupported: '{node.name}' has a base that is no part class"
            self.problem(node, node.name, message)
            return "bad"
        return self.classify_other(node, names)

    def classify_repeated(self, node: ast.ClassDef, part_names: set[str]) -> str:
        """A class that names a base class twice: one error, then part or bad."""
        message = f"'{node.name}' names a base class more than once"
        self.problem(node, node.name, message)
        if node.name not in part_names or any(
            is_requirement_decorator(d) for d in node.decorator_list
        ):
            return "bad"
        return "part"  # still read, so a use of it is no second error

    def classify_without_base(self, node: ast.ClassDef) -> str:
        """Only a requirement class needs no base; any other is an error (REQ-SRD-108)."""
        if any(is_requirement_decorator(d) for d in node.decorator_list):
            return "plain"
        message = f"'{node.name}' has no base class: it needs a base class such as Part"
        self.problem(node, node.name, message)
        return "bad"

    def classify_derivation(self, node: ast.ClassDef) -> str | None:
        """context, requirement or derivation (slice 9); None for any other class."""
        marks = [d for d in node.decorator_list if written_name(d) == "usage"]
        if marks:
            if isinstance(marks[0], ast.Call) or not _only_base(node, "Part"):
                message = f"unsupported: '@usage' is for a class derived from Part alone and takes no arguments ('{node.name}')"
                self.problem(node, node.name, message)
                return "bad"
            return "context"
        if _only_base(node, "Requirement"):
            marked = any(is_requirement_decorator(d) for d in node.decorator_list)
            return "plain" if marked else "requirement"
        return "derivation" if _only_base(node, "Derivation") else None

    def classify_other(self, node: ast.ClassDef, names: list[str]) -> str:
        """A class without a part base: attribute, port definition, unit type or unsupported."""
        kinds = {"Attribute": "attribute", "PortDef": "portdef"}
        if len(names) > 1:
            message = f"unsupported: '{node.name}' has several base classes"
        elif names[0] in kinds:
            return kinds[names[0]]
        elif names[0] in SCALARS:
            return "unit"
        elif self.alias_as_type(node, names[0]):
            return "bad"
        else:
            message = f"unsupported base class '{names[0]}' of '{node.name}'"
        self.problem(node, node.name, message)
        return "bad"

    def classify_action(self, node: ast.ClassDef) -> str:
        if has_machine_base(node):
            return "machine"  # the state reader checks the header
        if only_action_base(node):
            return "action"
        message = f"unsupported: '{node.name}' must derive from Action only{keyword_note(node)}"
        self.problem(node, node.name, message)
        return "bad"

    def check_unit_body(self, node: ast.ClassDef) -> None:
        for statement in node.body:
            if not (isinstance(statement, ast.Pass) or _is_docstring(statement)):
                kind = type(statement).__name__
                message = f"unsupported construct in unit type '{node.name}': {kind}"
                self.problem(statement, source_name(statement), message)

    def attribute_definition(self, node: ast.ClassDef) -> AttributeType:
        """An attribute definition with its members `name: attribute[T]` (REQ-SRD-059)."""
        definition = AttributeType(
            node.name, node.lineno, [], self.documentation(node), self.visibility(node)
        )
        for statement in node.body:
            if _is_filler(statement):
                continue
            member = self.attribute_feature(statement, node.name)
            if member is not None:
                definition.members.append(member)
        return definition

    def attribute_feature(self, statement: ast.stmt, owner: str) -> AttributeDef | None:
        """A statement of an attribute definition: `name: attribute[T]`, else a problem."""
        if not (
            isinstance(statement, ast.AnnAssign)
            and isinstance(statement.target, ast.Name)
            and _subscripted(statement.annotation) == "attribute"
            and isinstance(statement.annotation, ast.Subscript)
        ):
            self.unsupported_member(statement, f"attribute definition '{owner}'")
            return None
        name = statement.target.id
        return self.attribute(
            statement, name, self.attribute_type(statement.annotation.slice, name)
        )

    def unsupported_member(self, statement: ast.stmt, owner: str) -> None:
        if isinstance(statement, ast.AnnAssign) and isinstance(
            statement.target, ast.Name
        ):
            name = statement.target.id
        else:
            name = source_name(statement)
        self.problem(statement, name, f"unsupported member in {owner}: '{name}'")

    def port_definition(self, node: ast.ClassDef) -> PortDefinition:
        definition = PortDefinition(
            node.name,
            [],
            node.lineno,
            self.documentation(node),
            self.visibility(node),
        )
        for statement in node.body:
            if _is_filler(statement):
                continue
            member = self.port_feature(statement, node.name)
            if isinstance(member, PortDecl):
                definition.features.append(member)
        return definition

    def port_feature(self, statement: ast.stmt, owner: str) -> Member | None:
        """A statement of a port definition: a `Port[...]` member, else a problem."""
        if not (
            isinstance(statement, ast.AnnAssign)
            and isinstance(statement.target, ast.Name)
            and _subscripted(statement.annotation) == "Port"
        ):
            self.unsupported_member(statement, f"port definition '{owner}'")
            return None
        member = self.annotated(statement, statement.target.id)
        # a value is reported by subscripted()
        return None if statement.value is not None else member

    def kind_of(self, node: ast.ClassDef, part_names: set[str]) -> str:
        """`classify`, and the problems of the class's decorators and keywords."""
        kind = self.classify(node, part_names)
        defined = CLASS_DECORATORS.get(kind)
        if any(is_requirement_decorator(d) for d in node.decorator_list):
            defined = None  # the requirement reader checks such a class
        if defined is not None:
            self.check_keywords(node)
        for d in node.decorator_list:
            self.check_class_decorator(d, node, kind, defined)
        marks = [written_name(d) for d in node.decorator_list]
        if "private" in marks and "public" in marks:
            message = f"'{node.name}' is marked both @private and @public: use one"
            self.problem(node, node.name, message)
        return kind

    def check_class_decorator(
        self,
        d: ast.expr,
        node: ast.ClassDef,
        kind: str,
        defined: tuple[str, ...] | None,
    ) -> None:
        """One decorator of a class: the marks `abstract`, `private`, `public`, or a lost one."""
        mark = written_name(d)
        if mark == "abstract" and kind != "part":
            message = f"'@abstract' is only for part classes, '{node.name}' is none"
            self.problem(d, node.name, message)
        elif mark in ("private", "public") and (
            isinstance(d, ast.Call) or kind not in ("part", "attribute", "portdef")
        ):
            message = f"'@{mark}' is only for part, attribute and port definition classes and takes no arguments ('{node.name}')"
            self.problem(d, node.name, message)
        elif defined is not None:
            self.check_decorator(d, node.name, defined)

    def check_decorator(
        self, decorator: ast.expr, owner: str, defined: tuple[str, ...]
    ) -> None:
        """A decorator its place does not define would be lost: error (REQ-SRD-109, 111)."""
        if written_name(decorator) not in defined:
            shown = decorator_text(decorator)
            message = f"the decorator '@{shown}' is not defined for '{owner}'"
            self.problem(decorator, owner, message)

    def check_keywords(self, node: ast.ClassDef) -> None:
        """A class keyword would be lost: one error (REQ-SRD-110)."""
        if node.keywords:
            shown = ", ".join(source_name(k) for k in node.keywords)
            message = f"unsupported class keyword of '{node.name}': {shown}"
            self.problem(node, node.name, message)

    def part(self, node: ast.ClassDef) -> PartDef:
        for d in node.decorator_list:
            if _decorator_name(d) == "abstract" and isinstance(d, ast.Call):
                message = f"'@abstract' takes no arguments (class '{node.name}')"
                self.problem(d, node.name, message)
        abstract = any(_decorator_name(d) == "abstract" for d in node.decorator_list)
        general = [n for n in _base_names(node) if n != "Part"]
        return PartDef(
            node.name,
            node.lineno,
            self.members(node, True),
            abstract,
            general,
            self.documentation(node),
            self.visibility(node),
        )

    @staticmethod
    def documentation(node: ast.ClassDef) -> list[str]:
        """The docstring of a definition class as lines (REQ-SRD-080, 081)."""
        return doc_lines(ast.get_docstring(node, clean=False))

    @staticmethod
    def visibility(node: ast.ClassDef) -> str | None:
        """`@private` or `@public` on a definition class (REQ-SRD-076)."""
        marks = {_decorator_name(d) for d in node.decorator_list} & {
            "private",
            "public",
        }
        return marks.pop() if len(marks) == 1 else None

    def members(self, node: ast.ClassDef, top: bool = False) -> list[Member]:
        """The members of a part class in source order, nested parts included."""
        members: list[Member] = []
        with self.marks_of(members, node.name if top else None):
            for statement in node.body:
                member = self.nested_or_member(statement, node, members)
                if member is not None:
                    members.append(member)
                    self.statements[id(member)] = statement
        return members

    @contextmanager
    def marks_of(
        self, members: list[Member], owner: str | None = None
    ) -> Generator[None]:
        """Keep the marks read inside for the check against these members."""
        outer, self.marks = self.marks, []
        yield
        self.pending += [_Pending(owner, members, mark) for mark in self.marks]
        self.marks = outer

    def nested_or_member(
        self, statement: ast.stmt, owner: ast.ClassDef, before: list[Member]
    ) -> Member | None:
        if isinstance(statement, ast.ClassDef):
            return self.nested_part(statement)
        found = relation(statement)
        if found is not None:
            return self.asserted(statement, found, owner.name)
        if isinstance(statement, ast.Assign) and _connect_call(statement.value):
            return self.interface(statement, before)
        bind = bind_call(statement)
        if bind is not None:
            return self.ends.statement(statement, bind, before)
        if isinstance(statement, ast.Expr) and _call_named(statement.value, "perform"):
            return self.actions.perform(statement, self.part_ports(owner))
        return self.declared(statement, owner.name, before)

    def asserted(
        self,
        statement: ast.stmt,
        found: tuple[str | None, ast.Call],
        owner: str,
    ) -> AssertConstraint:
        """A relation as a member; its formula is read when all parts are known."""
        name, call = found
        member = AssertConstraint(name, Const(True), statement.lineno)
        self.formulas.append(Formula(owner, call, member))
        return member

    def relation_method(
        self, function: ast.FunctionDef, owner: str
    ) -> AssertConstraint:
        """A method under `@assert_constraint`: a relation with its name."""
        for d in function.decorator_list:
            self.check_decorator(d, function.name, ("assert_constraint",))
        doc = doc_lines(ast.get_docstring(function, clean=False))
        member = AssertConstraint(function.name, Const(True), function.lineno, doc)
        self.formulas.append(Formula(owner, function, member))
        return member

    def declared(
        self, statement: ast.stmt, part: str, before: list[Member]
    ) -> Member | None:
        """A declared member; its value may be that of a part member before it."""
        formula = formula_value(statement)
        if formula is not None:
            plain_formula, call = formula
            member = self.member(plain_formula, part)
            if isinstance(member, AttributeDef):
                self.formulas.append(Formula(part, call, member))
            return member
        bound = bound_value(statement)
        if bound is None:
            return self.member(statement, part)
        plain, value = bound
        return self.ends.bind_value(self.member(plain, part), value, before)

    def part_ports(self, owner: ast.ClassDef) -> dict[str, str]:
        """The ports of a part class: name -> port definition, in the class body."""
        ports: dict[str, str] = {}
        for statement in owner.body:
            if isinstance(statement, ast.AnnAssign) and isinstance(
                statement.target, ast.Name
            ):
                annotation = _unconjugated(statement.annotation)
                if isinstance(annotation, ast.Name) and annotation.id in self.port_defs:
                    ports[statement.target.id] = annotation.id
        return ports

    def nested_part(self, node: ast.ClassDef) -> NestedPart | None:
        if any(is_requirement_decorator(d) for d in node.decorator_list):
            return None  # the requirement reader reports it: not at the top level
        if node.keywords or not _only_base(node, "Part"):
            self.problem(
                node,
                node.name,
                f"unsupported: nested class '{node.name}' must derive from Part only"
                f"{keyword_note(node)}",
            )
            return None
        self.nested_marks(node)
        members = self.nested_members(node)
        return NestedPart(node.name, node.lineno, members, self.documentation(node))

    def nested_marks(self, node: ast.ClassDef) -> None:
        """A nested part class takes no mark."""
        for d in node.decorator_list:
            mark = _decorator_name(d)
            if mark in ("private", "public"):
                message = f"'@{mark}' is not for the nested part class '{node.name}': it is a part usage, no definition"
                self.problem(d, node.name, message)
            else:
                self.check_decorator(d, node.name, ())

    def nested_members(self, node: ast.ClassDef) -> list[Member]:
        """The members of a nested part class; a formula in it is an error."""
        count = len(self.formulas)
        members = self.members(node)
        for formula in self.formulas[count:]:
            message = "a relation or a formula is not read in a nested part class"
            self.problem(formula.node, node.name, message)
        del self.formulas[count:]
        return members

    def read_definition(
        self, kind: str, node: ast.ClassDef, model: StructureModel
    ) -> None:
        """A class that is a part, unit type, attribute or port definition."""
        if kind == "part":
            part = self.part(node)
            model.parts.append(part)
            self.known_parts[part.name] = part
        elif kind == "unit":
            unit = UnitType(
                node.name, _base_names(node)[0], node.lineno, self.documentation(node)
            )
            model.unit_types.append(unit)
            self.check_unit_body(node)
        elif kind == "attribute":
            model.attribute_types.append(self.attribute_definition(node))
        elif kind == "portdef":
            model.port_defs.append(self.port_definition(node))

    def connect_header(self, statement: ast.Assign) -> tuple[ast.Call, str] | None:
        """The call and the name of `name = connect(...)`; None after reporting a problem."""
        call = statement.value
        target = statement.targets[0]
        if not (
            isinstance(call, ast.Call)
            and len(statement.targets) == 1
            and isinstance(target, ast.Name)
        ):
            self.problem(
                statement, "connect", "assign connect(...) to exactly one name"
            )
            return None
        if not isinstance(call.func, ast.Name):
            self.problem(
                statement,
                target.id,
                f"write connect(...) with the imported name, in '{target.id}'",
            )
            return None
        return call, target.id

    def interface(
        self, statement: ast.Assign, before: list[Member]
    ) -> Interface | None:
        header = self.connect_header(statement)
        if header is None:
            return None
        call, name = header
        performs = self.connect_performs(statement, call, name)
        if performs is None:
            return None
        perform = None
        if performs:
            perform = self.actions.interface_perform(statement, performs[0])
            if perform is None:
                return None
        ends = self.ends.connected(statement, name, call, before)
        if ends is None:
            return None
        return Interface(name, ends, statement.lineno, perform)

    def connect_performs(
        self, statement: ast.Assign, call: ast.Call, name: str
    ) -> list[ast.keyword] | None:
        """The `perform=` keywords of a connect call (none or one); else a problem."""
        performs = [k for k in call.keywords if k.arg == "perform"]
        if len(call.args) != 2 or len(performs) != len(call.keywords):
            self.problem(statement, name, f"connect of '{name}' needs two ports")
            return None
        if len(performs) > 1:
            self.problem(
                statement, name, f"connect of '{name}' has several perform keywords"
            )
            return None
        return performs

    def member(self, statement: ast.stmt, part: str) -> Member | None:
        if isinstance(statement, ast.AnnAssign) and isinstance(
            statement.target, ast.Name
        ):
            return self.annotated(statement, statement.target.id)
        if isinstance(statement, ast.Assign):
            self.unannotated(statement, part)
            return None
        if isinstance(statement, ast.FunctionDef):
            return self.method(statement, part)
        if not _is_filler(statement):
            kind = type(statement).__name__
            message = f"unsupported construct in part '{part}': {kind}"
            self.problem(statement, source_name(statement), message)
        return None

    def unannotated(self, statement: ast.Assign, part: str) -> None:
        """An assignment in a part body: always a problem."""
        for target in statement.targets:
            if isinstance(target, ast.Name):
                message = f"member '{target.id}' has no type annotation"
                self.problem(statement, target.id, message)
            else:
                shown = ast.unparse(target)
                message = f"unsupported assignment target in part '{part}': '{shown}'"
                self.problem(statement, shown, message)

    def method(self, statement: ast.FunctionDef, part: str) -> Member | None:
        """A method of a part body: read when it is a `@port`."""
        if _is_relation_method(statement):
            return self.relation_method(statement, part)
        if self.formula_inside(statement):
            return None
        decorators = statement.decorator_list
        if any(isinstance(d, ast.Name) and d.id == "port" for d in decorators):
            for d in decorators:
                self.check_decorator(d, statement.name, ("port",))
            return self.signature_port(statement)
        if any(decorator_text(d) == "snakeoil.port" for d in decorators):
            message = f"the method '{statement.name}' is not read: write @port, not @snakeoil.port"
            self.problem(statement, statement.name, message)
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
            if self.alias_as_type(annotation, annotation.id):
                return None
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
            return self.subscripted(statement, name, annotation.value.id, annotation)
        if isinstance(annotation, ast.Name) and annotation.id in self.port_defs:
            return self.port_usage(statement, name, annotation.id, False)
        type_name = self.type_name(annotation, name)
        if type_name is None:
            return None
        if type_name not in self.part_names:
            message = f"member '{name}' has the type '{type_name}', which is no part: write attribute[{type_name}]"
            self.problem(statement, name, message)
            return None
        usage = PartUsage(name, type_name, statement.lineno)
        if statement.value is None:
            self.valueless.add(id(usage))
        if is_own_value(statement.value, type_name):
            return usage
        return self.marked(statement, usage)

    def port_usage(
        self, statement: ast.AnnAssign, name: str, definition: str, conjugated: bool
    ) -> PortUsage:
        """A port member typed by a port definition; its one value is `P()`."""
        if not is_own_value(statement.value, definition):
            self.no_value(statement, name)
        usage = PortUsage(name, definition, conjugated, statement.lineno)
        if statement.value is None:
            self.valueless.add(id(usage))
        return usage

    def marked(
        self, statement: ast.AnnAssign, usage: PartUsage | None
    ) -> PartUsage | None:
        """Read the value `subsets("name")` or `redefines(Class.member)` of a part usage."""
        if usage is None or statement.value is None:
            return usage
        func, arg = _mark_call(statement.value)
        if (
            func == "subsets"
            and isinstance(arg, ast.Constant)
            and isinstance(arg.value, str)
        ):
            usage.subsets = arg.value
            self.marks.append(_Mark(usage, statement, "subsets", arg.value, ""))
        elif (
            func == "redefines"
            and isinstance(arg, ast.Attribute)
            and isinstance(arg.value, ast.Name)
        ):
            usage.redefines = arg.attr
            self.marks.append(
                _Mark(usage, statement, "redefines", arg.attr, arg.value.id)
            )
        else:
            message = f"unsupported value of '{usage.name}': use subsets(\"name\") or redefines(Class.member)"
            self.problem(statement, usage.name, message)
        return usage

    def resolve_marks(self, model: StructureModel) -> None:
        """Check subsets and redefines against the members of the model (REQ-SRD-068, 070)."""
        own = {p.name: p for p in model.parts}
        imports = self.imports
        hierarchy = Hierarchy(
            imports.parts | own,
            imports.general_parts,
            imports.member_parts,
            imports.part_modules,
        )
        named = imports.named_parts(model.parts)
        for pending in self.pending:
            mark = pending.mark
            general: PartDef | None = None
            owner: PartDef | None = None
            if mark.kind == "subsets":
                found = _has_part(pending.members, mark.target)
                fault = f"subsets '{mark.target}', which is no part member of the same class"
            else:
                owner = own.get(pending.owner or "")
                general = named.get(mark.owner_class)
                found = _redefinable(hierarchy, owner, general, mark.target)
                fault = f"redefines '{mark.owner_class}.{mark.target}', which is no part member of a general type"
            if not found:
                self.wrong_mark(mark, f"'{mark.usage.name}' {fault}", named)
            elif general is not None:
                mark.usage.redefines = _mark_text(
                    hierarchy, owner, general, mark.target, model.module
                )

    def record_replaced(self, model: StructureModel) -> None:
        """Note at each member the general types it is replaced from (REQ-SRD-138)."""
        for part in model.parts:
            for member, generals in self.hierarchy.replacements(part):
                member.replaces = generals

    def check_replaced(self, model: StructureModel) -> None:
        """Report each member that cannot replace the inherited one of its name."""
        check = ReplacementCheck(self.hierarchy, self.types)
        for part in model.parts:
            for again in self.hierarchy.declared_again(part):
                self.report_replaced(part, again, check)

    def report_replaced(
        self, part: PartDef, again: DeclaredAgain, check: ReplacementCheck
    ) -> None:
        """One error for a member that does not fit, a warning for a second relation.

        Requirements: REQ-DGN-052, REQ-DGN-053, REQ-DGN-054, REQ-DGN-055.
        """
        name, member, inherited = again
        statement = self.statements[id(member)]
        faults = [check.fault(name, member, one) for one in inherited]
        fault = next((f for f in faults if f is not None), None)
        if fault is not None:
            self.problem(statement, name, f"'{part.name}' {fault}")
        elif isinstance(member, AssertConstraint):
            message = (
                f"'{part.name}' inherits a relation '{name}' from "
                f"'{inherited[0].general.name}': Python drops that one, SysML keeps "
                "it, so both relations hold"
            )
            self.problem(statement, name, message, "warning")

    def wrong_mark(
        self, mark: "_Mark", message: str, named: dict[str, PartDef]
    ) -> None:
        """Report the value of a member and take it back."""
        if mark.owner_class in self.imports.parts and mark.owner_class not in named:
            message = not_imported(mark.owner_class)
        self.problem(mark.statement, mark.usage.name, message)
        if mark.kind == "subsets":
            mark.usage.subsets = None
        else:
            mark.usage.redefines = None

    def subscripted(
        self, statement: ast.AnnAssign, name: str, kind: str, annotation: ast.Subscript
    ) -> Member | None:
        """A member annotated `Conjugate[..]`, `attribute[..]`, `Ref[..]`, `Many[..]` or `Port[..]`."""
        inner = annotation.slice
        if kind == "Conjugate":
            return self.conjugated(statement, name, inner)
        if kind == "attribute":
            return self.attribute(statement, name, self.attribute_type(inner, name))
        if kind == "Ref":
            return self.marked(statement, self.reference(statement, name, inner))
        if kind == "Many":
            return self.marked(statement, self.many(statement, name, inner))
        if kind == "Port" and isinstance(inner, ast.Tuple) and len(inner.elts) == 2:
            return self.port_declaration(statement, name, inner)
        self.problem(statement, name, f"unsupported annotation for '{name}'")
        return None

    def port_declaration(
        self, statement: ast.AnnAssign, name: str, inner: ast.Tuple
    ) -> PortDecl | None:
        """`name: Port[In, T]` or `Port[Out, T]`."""
        direction = _type_name(inner.elts[0])
        port_type = self.type_name(inner.elts[1], name)
        self.no_value(statement, name)
        if direction not in ("In", "Out"):
            self.problem(statement, name, f"unsupported port direction for '{name}'")
        elif port_type:
            return PortDecl(name, direction.lower(), port_type, statement.lineno)
        return None

    def no_value(self, statement: ast.AnnAssign, name: str) -> None:
        """A port has no value: report one instead of dropping it."""
        if statement.value is not None:
            self.problem(statement, name, f"unsupported default value of '{name}'")

    def attribute_type(self, inner: ast.expr, name: str) -> str | None:
        """The type in `attribute[T]`: a scalar, unit type or attribute definition, no part."""
        if isinstance(inner, ast.Name) and inner.id in self.part_names:
            message = f"attribute '{name}' is typed by the part '{inner.id}': an attribute needs a scalar, unit type or attribute definition (write {inner.id} for a part usage)"
            self.problem(inner, name, message)
            return None
        if isinstance(inner, ast.Attribute):
            return self.packages.qualified(inner, name)
        return self.type_name(inner, name)

    def part_type(self, inner: ast.expr, name: str, form: str) -> str | None:
        """The part class named in `Ref[...]` or `Many[...]`, or None after an error."""
        if isinstance(inner, ast.Name) and inner.id in self.part_names:
            return inner.id
        if isinstance(inner, ast.Name) and self.alias_as_type(inner, inner.id):
            return None
        if isinstance(inner, ast.Name) and inner.id in self.imports.parts:
            message = not_imported(inner.id)
        else:
            message = f"{form} needs a part class of the model for '{name}'"
        self.problem(inner, name, message)
        return None

    def reference(
        self, statement: ast.AnnAssign, name: str, inner: ast.expr
    ) -> PartUsage | None:
        """`driver: Ref[Person]` is a reference part (REQ-SRD-061)."""
        type_name = self.part_type(inner, name, "Ref")
        if type_name is None:
            return None
        return PartUsage(name, type_name, statement.lineno, reference=True)

    def many(
        self, statement: ast.AnnAssign, name: str, inner: ast.expr
    ) -> PartUsage | None:
        """`Many[P]`, `Many[P, Literal[n]]`, `Many[P, Literal[lo], Literal[hi]]` (REQ-SRD-065, 066)."""
        elements = inner.elts if isinstance(inner, ast.Tuple) else [inner]
        type_name = self.part_type(elements[0], name, "Many")
        bounds = [_literal_bound(e) for e in elements[1:]]
        if type_name is None:
            return None
        if len(bounds) > 2 or any(b is None for b in bounds):
            message = f"the bounds of Many for '{name}' must be Literal[n] with n a non-negative integer, at most two"
            self.problem(statement, name, message)
            return None
        numbers = [b for b in bounds if b is not None]
        if any(n > MAX_INTEGER for n in numbers):
            message = f"a bound of '{name}' is above {MAX_INTEGER}, the largest the pilot reads"
            self.problem(statement, name, message)
            return None
        lower, upper = (0, None) if not numbers else (numbers[0], numbers[-1])
        if upper is not None and lower > upper:
            message = (
                f"the lower bound {lower} of '{name}' is above the upper bound {upper}"
            )
            self.problem(statement, name, message)
            return None
        usage = PartUsage(name, type_name, statement.lineno, lower=lower, upper=upper)
        self.many_usages.add(id(usage))
        return usage

    def conjugated(
        self, statement: ast.AnnAssign, name: str, inner: ast.expr
    ) -> PortUsage | None:
        if isinstance(inner, ast.Name) and inner.id in self.port_defs:
            return self.port_usage(statement, name, inner.id, True)
        if isinstance(inner, ast.Name) and inner.id in self.known:
            message = f"Conjugate needs a port definition, '{inner.id}' is none"
            self.problem(inner, inner.id, message)
        elif isinstance(inner, ast.Name) and self.alias_as_type(inner, inner.id):
            pass
        elif isinstance(inner, ast.Name):
            self.problem(inner, inner.id, f"undefined type '{inner.id}'")
        else:
            self.problem(inner, name, f"unsupported type expression for '{name}'")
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
        elif outside_pilot_range(default):
            message = f"the default of '{name}' is outside {PILOT_INTEGERS}"
            self.problem(statement, name, message)
            default = None
        return AttributeDef(name, type_name, default, statement.lineno)

    def signature_port(self, function: ast.FunctionDef) -> SignaturePort | None:
        arguments = function.args
        if _unsupported_port_parameters(arguments):
            message = f"unsupported parameters of the port '{function.name}': only self and annotated parameters"
            self.problem(function, function.name, message)
            return None
        # the defaults belong to the last parameters; a port writes none of them
        for argument in arguments.args[len(arguments.args) - len(arguments.defaults) :]:
            message = f"unsupported default value of '{argument.arg}' of the port '{function.name}'"
            self.problem(function, argument.arg, message)
        inputs = self.port_inputs(arguments)
        output = None
        if function.returns is not None and not (
            isinstance(function.returns, ast.Constant)
            and function.returns.value is None
        ):
            output = self.type_name(function.returns, function.name)
        return SignaturePort(function.name, inputs, output, function.lineno)

    def port_inputs(self, arguments: ast.arguments) -> list[tuple[str, str]]:
        """The annotated parameters of a port method after `self`, as (name, type)."""
        inputs: list[tuple[str, str]] = []
        for argument in arguments.args[1:]:  # the first parameter is self
            if argument.annotation is None:
                message = f"parameter '{argument.arg}' has no type annotation"
                self.problem(argument, argument.arg, message)
                continue
            type_name = self.type_name(argument.annotation, argument.arg) or ""
            inputs.append((argument.arg, type_name))
        return inputs


def _is_relation_method(statement: ast.stmt) -> TypeGuard[ast.FunctionDef]:
    """A method under `@assert_constraint`."""
    return isinstance(statement, ast.FunctionDef) and any(
        map(is_relation_decorator, statement.decorator_list)
    )


def _is_marked_relation(statement: ast.stmt) -> bool:
    """`@assert_constraint` on any function, also an `async` one."""
    return isinstance(statement, ast.FunctionDef | ast.AsyncFunctionDef) and any(
        map(is_relation_decorator, statement.decorator_list)
    )


def _is_requirement(statement: ast.stmt) -> bool:
    return isinstance(statement, ast.FunctionDef) and any(
        map(is_requirement_decorator, statement.decorator_list)
    )


def _is_action_method(function: ast.FunctionDef) -> bool:
    names = {_decorator_name(d) for d in function.decorator_list}
    return bool(names & {"on_entry", "on_exit"})


def _is_unsafe(decorator: ast.expr) -> bool:
    """`unsafe` or `snakeoil.unsafe`, with or without the import (REQ-SRD-128)."""
    if isinstance(decorator, ast.Attribute):
        base = decorator.value
        is_library = isinstance(base, ast.Name) and base.id == "snakeoil"
        return is_library and decorator.attr == "unsafe"
    return written_name(decorator) == "unsafe"


def _mark_call(value: ast.expr) -> tuple[str, ast.expr | None]:
    """The function name and the single argument of `subsets(...)` or `redefines(...)`."""
    if not isinstance(value, ast.Call):
        return "", None
    arg = value.args[0] if len(value.args) == 1 else None
    return (value.func.id if isinstance(value.func, ast.Name) else ""), arg


def _unsupported_port_parameters(arguments: ast.arguments) -> bool:
    """A port method takes `self` and plain parameters only."""
    return bool(
        arguments.vararg
        or arguments.kwarg
        or arguments.kwonlyargs
        or arguments.posonlyargs
        or not arguments.args
        or arguments.args[0].arg != "self"
    )


def _unconjugated(annotation: ast.expr) -> ast.expr:
    """`Conjugate[P]` as `P`; any other annotation unchanged."""
    if (
        isinstance(annotation, ast.Subscript)
        and _subscripted(annotation) == "Conjugate"
    ):
        return annotation.slice
    return annotation


def _connect_call(node: ast.expr) -> bool:
    """A call of `connect` or of an attribute named `connect` (`snakeoil.connect`)."""
    if not isinstance(node, ast.Call):
        return False
    func = node.func
    return (isinstance(func, ast.Name) and func.id == "connect") or (
        isinstance(func, ast.Attribute) and func.attr == "connect"
    )


def _call_named(node: ast.expr, name: str) -> bool:
    return (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == name
    )


@dataclass
class _Mark:
    """A `subsets` or `redefines` value waiting for the check against all parts."""

    usage: PartUsage
    statement: ast.AnnAssign
    kind: str
    target: str
    owner_class: str


@dataclass
class _Pending:
    owner: str | None  # the module-level part class; None for a nested part
    members: list[Member]
    mark: _Mark


def _has_part(members: list[Member], name: str) -> bool:
    """One of the members is a part member of that name."""
    return any(isinstance(m, PartUsage) and m.name == name for m in members)


def _mark_text(
    hierarchy: Hierarchy,
    owner: PartDef | None,
    general: PartDef,
    name: str,
    module: str,
) -> str:
    """The member a `redefines` mark names, as it is written in SysML (A-96 to A-99).

    Requirements: REQ-SWR-043.
    """
    written = hierarchy.mark_target(general, name, owner)
    return written if owner is None else hierarchy.from_root(owner, written, module)


def _redefinable(
    hierarchy: Hierarchy, owner: PartDef | None, general: PartDef | None, name: str
) -> bool:
    """The owner derives from the general class, and Python finds a part member there.

    The class may declare the member itself or inherit it (A-94).

    Requirements: REQ-SRD-070, REQ-IMP-018, REQ-IMP-019.
    """
    return (
        owner is not None
        and general is not None
        and hierarchy.derives(owner, general)
        and isinstance(hierarchy.member(general, name), PartUsage)
    )


def _names_in(annotation: ast.expr) -> list[str]:
    """The names in a type, also in one written as a text."""
    names: list[str] = []
    for part in ast.walk(annotation):
        if isinstance(part, ast.Name):
            names.append(part.id)
        elif isinstance(part, ast.Constant) and isinstance(part.value, str):
            names.extend(re.findall(r"\w+", part.value))
    return names


def _parameter_types(function: ast.FunctionDef | ast.AsyncFunctionDef) -> list[str]:
    """The names in the types of the parameters, of every kind of parameter."""
    parameters = [n for n in ast.walk(function.args) if isinstance(n, ast.arg)]
    types = [p.annotation for p in parameters if p.annotation is not None]
    return [name for annotation in types for name in _names_in(annotation)]


def _plain_bases(classes: list[ast.ClassDef]) -> dict[str, list[str]]:
    """The base names of the classes whose bases are all plain names. A class without a
    base is left out: it is never a part, and may not hide a part of its name."""
    return {
        c.name: _base_names(c)
        for c in classes
        if c.bases and len(_base_names(c)) == len(c.bases)
    }


def _part_names(classes: list[ast.ClassDef], imported: set[str]) -> set[str]:
    """Imported parts, and classes derived from Part or only from parts, at any depth."""
    bases = _plain_bases(classes)
    names = set(imported)
    changed = True
    while changed:
        changed = False
        for name, base in bases.items():
            if (
                name not in names
                and base
                and all(b == "Part" or b in names for b in base)
            ):
                names.add(name)
                changed = True
    return names


def _is_context(node: ast.ClassDef) -> bool:
    """A class marked `@usage`: a part usage without a type, no part definition (slice 9)."""
    return any(_decorator_name(d) == "usage" for d in node.decorator_list)


def _allowed_module(module: str) -> bool:
    return any(module == m or module.startswith(f"{m}.") for m in ALLOWED_MODULES)


def _decorator_name(node: ast.expr) -> str:
    target = node.func if isinstance(node, ast.Call) else node
    return target.id if isinstance(target, ast.Name) else getattr(target, "attr", "")


def _literal_bound(node: ast.expr) -> int | None:
    """n of `Literal[n]` for a non-negative integer n, else None."""
    if (
        isinstance(node, ast.Subscript)
        and isinstance(node.value, ast.Name)
        and node.value.id == "Literal"
        and isinstance(node.slice, ast.Constant)
        and isinstance(node.slice.value, int)
        and not isinstance(node.slice.value, bool)
        and node.slice.value >= 0
    ):
        return node.slice.value
    return None


def _is_filler(statement: ast.stmt) -> bool:
    """`pass`, a docstring or `...`: no member."""
    return (
        isinstance(statement, ast.Pass)
        or _is_docstring(statement)
        or _is_ellipsis(statement)
    )


def _is_ellipsis(statement: ast.stmt) -> bool:
    return (
        isinstance(statement, ast.Expr)
        and isinstance(statement.value, ast.Constant)
        and statement.value.value is Ellipsis
    )


def _is_docstring(statement: ast.stmt) -> bool:
    return (
        isinstance(statement, ast.Expr)
        and isinstance(statement.value, ast.Constant)
        and isinstance(statement.value.value, str)
    )


def read_source(
    source: str,
    file: str,
    diagnostics: Diagnostics,
    *,
    machines: MachineFactory,
    formulas: FormulaFactory,
    parsed: ParsedFile | None = None,
    max_parts: int = MAX_PARTS,
) -> StructureModel:
    """Read model source text into a structure model.

    `parsed` is the file with its imports of other model files resolved, if it is known.

    A source that is not valid Python gives an error at the first syntax error
    and an empty model; other problems are reported while the rest is still read.
    """
    if parsed is not None:
        reader = _Reader(
            file, diagnostics, machines, parsed.imports, formulas, max_parts
        )
        return reader.read(parsed.tree)
    try:
        tree = ast.parse(source, filename=file)
    except SyntaxError as error:
        problem = Problem(
            file, error.lineno or 0, error.offset or 0, "syntax", "error", error.msg
        )
        diagnostics.report(problem)
        return StructureModel(module=module_name(file))
    reader = _Reader(file, diagnostics, machines, FileImports(), formulas, max_parts)
    return reader.read(tree)


def read_model(
    path: Path,
    diagnostics: Diagnostics,
    *,
    machines: MachineFactory,
    formulas: FormulaFactory,
) -> StructureModel:
    """Read a model file into a structure model."""
    return read_source(
        path.read_text(encoding="utf-8-sig"),
        str(path),
        diagnostics,
        machines=machines,
        formulas=formulas,
    )
