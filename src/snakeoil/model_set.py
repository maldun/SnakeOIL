# SPDX-License-Identifier: MPL-2.0
"""A model file and the files it imports (G-IMPORT.PAIR).

Imported files are looked for in the folder of the translated file and nowhere else
(FR-17). The first problem stops the run (FR-19). The set comes out in dependency
order: every file after the files it imports.
"""

import ast
import keyword
import re
import sys
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

import snakeoil
from snakeoil.constants import LANGUAGE, MAX_PARTS, OTHER_MODULES, SUFFIX
from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.file_limits import Limits, WrongLimits, read_limits
from snakeoil.model import PartDef, PartUsage, RequirementModel, StructureModel
from snakeoil.module_names import ModuleNames
from snakeoil.support.constants import PURE
from snakeoil.support.imports import (
    FileImports,
    ImportedName,
    ParsedFile,
    definitions,
    feature_types,
    type_names,
)
from snakeoil.support.source import module_name

_IMPORT_LINE = re.compile(r"\s*(?:from|import)\s+(?P<module>[^\s,;#]+)")

Read = Callable[
    [str, str, ParsedFile | None, Diagnostics, int],
    tuple[StructureModel, RequirementModel],
]
"""Reads one file: (source, file, parsed file or None if it is no valid Python,
diagnostics, part limit)."""


@dataclass
class ModelFile:
    """One file of the set, read."""

    path: Path
    model: StructureModel
    requirements: RequirementModel
    imports: FileImports
    class_names: dict[str, str]  # every class -> the class it stands in, or ""
    chain: str  # who imports it, ready for a message; "" for the named file


class ImportProblem(Exception):
    """The first problem with an import; it stops the run."""

    def __init__(self, problem: Problem) -> None:
        super().__init__(problem.message)
        self.problem = problem


class UnreadableFile(Exception):
    """A file of the set that cannot be read; `reason` is for the user."""

    def __init__(self, path: Path, reason: str, chain: str) -> None:
        super().__init__(reason)
        self.path, self.reason, self.chain = path, reason, chain


@dataclass
class _Step:
    """A file that is being read, and the import in it that is followed."""

    path: Path
    line: int = 0


@dataclass
class _File:
    """What the import statements of one file say."""

    modules: dict[str, str] = field(default_factory=dict)  # name here -> module
    lines: dict[str, int] = field(default_factory=dict)  # module -> line of its import
    names: dict[str, ImportedName] = field(default_factory=dict)


class ModelSet:
    """Loads a file with everything it imports.

    `limits` are those of the call; they go before the limits of the files (A-78). A
    file can set the recursion limit of Python: the caller puts the old one back.
    """

    def __init__(
        self,
        folder: Path,
        read: Read,
        diagnostics: Diagnostics,
        limits: Limits | None = None,
    ) -> None:
        self.folder = folder
        self.read = read
        self.diagnostics = diagnostics
        self.limits = limits or Limits()
        self.files: dict[str, ModelFile] = {}  # module -> file, in dependency order
        self.steps: list[_Step] = []

    # --- messages -----------------------------------------------------------------------

    def chain(self) -> str:
        """` (imported by a.pyoil line 3, imported by b.pyoil line 1)`, or nothing."""
        above = [f"imported by {s.path} line {s.line}" for s in self.steps[-2::-1]]
        return f" ({', '.join(above)})" if above else ""

    def stop(self, node: ast.AST, name: str, message: str) -> ImportProblem:
        line = getattr(node, "lineno", 0)
        column = getattr(node, "col_offset", 0) + 1
        file = str(self.steps[-1].path)
        return ImportProblem(
            Problem(file, line, column, name, "error", message + self.chain())
        )

    # --- one file -----------------------------------------------------------------------

    def load(self, path: Path) -> ModelFile | None:
        """Read the file after everything it imports; None if it has errors."""
        self.steps.append(_Step(path))
        source = self.source(path)
        max_parts = MAX_PARTS
        try:
            tree = self.parse(source, path)
        except SyntaxError as error:
            self.check_module_syntax(source, error)
            parsed, class_names = None, dict[str, str]()
        else:
            max_parts = self.take_limits(tree)
            class_names = _class_names(tree)
            parsed = self.resolve(tree, class_names)
        if self.diagnostics.has_errors:
            return None
        model, requirements = self.read(
            source, str(path), parsed, self.diagnostics, max_parts
        )
        if self.diagnostics.has_errors:
            return None
        imports = parsed.imports if parsed else FileImports()
        loaded = ModelFile(
            path, model, requirements, imports, class_names, self.chain()
        )
        self.files[module_name(str(path))] = loaded
        self.steps.pop()
        return loaded

    def parse(self, source: str, path: Path) -> ast.Module:
        """The syntax tree; the parser of Python has a nesting limit of its own, which
        no setting changes (REQ-TRN-012)."""
        try:
            return ast.parse(source, filename=str(path))
        except (RecursionError, MemoryError):
            reason = "it is nested too deeply for the parser of Python"
            raise UnreadableFile(path, reason, self.chain()) from None

    def take_limits(self, tree: ast.Module) -> int:
        """Apply the call `limits(...)` of the file; returns its part limit.

        The recursion limit counts only in the named file: Python has one for the run.
        """
        try:
            own, index = read_limits(tree)
        except WrongLimits as error:
            raise self.stop(error.call, "limits", error.message) from None
        if index is not None:
            tree.body[index] = _nothing(tree.body[index])
        named = len(self.steps) == 1
        if own.recursion and named and not self.limits.recursion:
            sys.setrecursionlimit(own.recursion)
        return self.limits.max_parts or own.max_parts or MAX_PARTS

    def source(self, path: Path) -> str:
        try:
            return path.read_text(encoding="utf-8-sig")
        except UnicodeDecodeError as error:
            reason = f"the file is not valid UTF-8 ({error.reason})"
        except OSError as error:
            reason = str(error)
        raise UnreadableFile(path, reason, self.chain())

    def check_module_syntax(self, source: str, error: SyntaxError) -> None:
        """`from my-engine import Engine` is no Python: say why, not only that."""
        lines = source.splitlines()
        number = error.lineno or 0
        found = (
            _IMPORT_LINE.match(lines[number - 1]) if 0 < number <= len(lines) else None
        )
        if found is None:
            return
        module = found["module"]
        parts = module.lstrip(".").split(".")
        if all(p.isidentifier() and not keyword.iskeyword(p) for p in parts):
            return
        place = ast.Pass(lineno=number, col_offset=found.start("module"))
        message = (
            f"'{module}' cannot be a module name: use letters, digits and underscores, "
            f"no Python keyword, and rename the file '{module}{SUFFIX}' to match"
        )
        raise self.stop(place, module, message)

    def resolve(self, tree: ast.Module, class_names: dict[str, str]) -> ParsedFile:
        """Follow the imports of the file and replace the names through modules."""
        found = _File()
        for index, statement in enumerate(tree.body):
            if self.follows(statement, found):
                tree.body[index] = _nothing(statement)
        self.check_rebound(tree, found)

        def use(node: ast.Attribute, module: str) -> None:
            self.use(node, module, class_names, found)

        ModuleNames(found.modules, use).visit(tree)
        names = sorted(found.names.values(), key=lambda n: (n.module, n.name))
        imports = FileImports(names, self.reachable(names))
        self.resolve_definitions(imports)
        return ParsedFile(tree, imports)

    def reachable(self, names: list[ImportedName]) -> dict[str, PartDef]:
        """The parts of the imported files and of the files below; named ones win."""
        parts = {
            n.name: n.definition for n in names if isinstance(n.definition, PartDef)
        }
        for module in dict.fromkeys(n.module for n in names):
            loaded = self.files[module]
            below = {p.name: p for p in loaded.model.parts} | loaded.imports.parts
            parts = below | parts
        return parts

    def resolve_definitions(self, imports: FileImports) -> None:
        """Note which definition each name of the imported files and of the files
        below stands for: unit bases, types of features and general types (A-84)."""
        for module in dict.fromkeys(n.module for n in imports.names):
            loaded = self.files[module]
            model = loaded.model
            own = [u.name for u in model.unit_types]
            own += [a.name for a in model.attribute_types]
            own += [d.name for d in model.port_defs]
            keys = type_names(module, own, loaded.imports.names)
            parts = loaded.imports.parts | {p.name: p for p in model.parts}
            imports.unit_bases |= loaded.imports.unit_bases
            imports.unit_bases |= {keys[u.name]: u.base for u in model.unit_types}
            imports.feature_types |= loaded.imports.feature_types
            imports.general_parts |= loaded.imports.general_parts
            imports.member_parts |= loaded.imports.member_parts
            imports.part_modules |= loaded.imports.part_modules
            imports.part_modules |= {id(p): module for p in model.parts}
            for part in model.parts:
                imports.feature_types |= feature_types(part.members, keys)
                imports.general_parts[id(part)] = {
                    g: parts[g] for g in part.general_types if g in parts
                }
                imports.member_parts |= {
                    id(m): parts[m.type]
                    for m in part.members
                    if isinstance(m, PartUsage) and m.type in parts
                }

    def use(
        self,
        node: ast.Attribute,
        module: str,
        class_names: dict[str, str],
        found: _File,
    ) -> None:
        """Check `e.Engine` and note its use; a wrong name stops the run."""
        if node.attr in class_names:
            message = (
                f"'{ast.unparse(node)}' and the class '{node.attr}' of this file have "
                "the same name: rename the class"
            )
            raise self.stop(node, node.attr, message)
        if module == LANGUAGE:
            self.check_language_name(node)
        else:
            self.note(node, module, node.attr, found)

    # --- import statements --------------------------------------------------------------

    def follows(self, statement: ast.stmt, found: _File) -> bool:
        """An import of model files only: it is followed and done with."""
        if isinstance(statement, ast.Import):
            return self.plain(statement, found)
        return isinstance(statement, ast.ImportFrom) and self.single(statement, found)

    def plain(self, statement: ast.Import, found: _File) -> bool:
        """`import engine as e`; True if the statement is done with."""
        mine = [a for a in statement.names if self.is_model(statement, a.name)]
        for alias in mine:
            self.follow(statement, alias.name, found)
            found.modules[alias.asname or alias.name] = alias.name
        for alias in statement.names:
            if alias.name == LANGUAGE:
                found.modules[alias.asname or alias.name] = LANGUAGE
        return len(mine) == len(statement.names)

    def single(self, statement: ast.ImportFrom, found: _File) -> bool:
        """`from engine import Engine`; True if the statement is done with.

        Requirements: REQ-IMP-014 (the forms that come with later goals).
        """
        module = statement.module or ""
        if statement.level:
            shown = "." * statement.level + module
            message = (
                f"the relative import '{shown}' is not supported yet: "
                "write `from <module> import <name>`"
            )
            raise self.stop(statement, shown, message)
        if not self.is_model(statement, module):
            return False
        self.follow(statement, module, found)
        for alias in statement.names:
            if alias.name == "*" or alias.asname:
                raise self.stop(statement, alias.name, _later_form(module, alias))
            self.note(statement, module, alias.name, found)
        return True

    def is_model(self, statement: ast.stmt, module: str) -> bool:
        """The module is a model file; False for the language and what the reader skips."""
        top = module.split(".")[0]
        if top == LANGUAGE or top in OTHER_MODULES:
            return False
        if "." in module:
            raise self.stop(statement, module, _dotted(module))
        # a Python module such as `os` stays what it is today: ignored with a warning
        return self.file_of(module).is_file() or module not in sys.stdlib_module_names

    def file_of(self, module: str) -> Path:
        pure = self.folder / f"{module}{PURE}{SUFFIX}"
        return pure if pure.is_file() else self.folder / f"{module}{SUFFIX}"

    def follow(self, statement: ast.stmt, module: str, found: _File) -> None:
        """Load the module once; a cycle or a missing file stops the run."""
        found.lines.setdefault(module, statement.lineno)
        self.steps[-1].line = statement.lineno
        if module in self.files:
            return
        path = self.file_of(module)
        names = [module_name(str(s.path)) for s in self.steps]
        if module in names:
            cycle = self.steps[names.index(module) :]
            shown = " -> ".join(f"{s.path} (line {s.line})" for s in cycle)
            message = f"the files import each other in a cycle: {shown} -> {path}"
            problem = Problem(
                str(self.steps[-1].path), statement.lineno, 1, module, "error", message
            )
            raise ImportProblem(problem)
        if not path.is_file():
            message = f"the model file '{module}{SUFFIX}' was not found in the folder of '{self.steps[-1].path}'"
            raise self.stop(statement, module, message + self.hint(module))
        depth = len(self.steps)
        if self.load(path) is None:
            chain = self.chain()
            del self.steps[depth:]
            raise ImportStopped(chain)

    def hint(self, module: str) -> str:
        """`my-engine.pyoil` lies there while `my_engine` is imported."""
        other = module.replace("_", "-")
        if other == module or not self.file_of(other).is_file():
            return ""
        return f"; '{other}{SUFFIX}' is there, but that is no module name: rename it to '{module}{SUFFIX}'"

    # --- names --------------------------------------------------------------------------

    def note(self, node: ast.AST, module: str, name: str, found: _File) -> None:
        """Use one name of an imported file; a wrong name stops the run."""
        loaded = self.files[module]
        definition = definitions(loaded.model).get(name)
        if definition is None:
            raise self.stop(node, name, self.missing(loaded, module, name))
        if getattr(definition, "visibility", None) == "private":
            message = f"'{name}' is private in the module '{module}' ({loaded.path})"
            raise self.stop(node, name, message)
        before = found.names.get(name)
        if before is not None and before.module != module:
            message = f"'{name}' comes from both '{before.module}' and '{module}': only one of them can be used in a file"
            raise self.stop(node, name, message)
        found.names[name] = ImportedName(module, definition, found.lines[module])

    @staticmethod
    def missing(loaded: ModelFile, module: str, name: str) -> str:
        for imported in loaded.imports.names:
            if imported.name == name:
                return f"'{name}' is not defined in the module '{module}' ({loaded.path}): import it from '{imported.module}'"
        owner = loaded.class_names.get(name)
        if owner:
            return f"'{name}' stands inside the class '{owner}' of the module '{module}' ({loaded.path}), so it is not public: put it outside the class to import it"
        if owner is not None:
            return f"'{name}' of the module '{module}' ({loaded.path}) cannot be imported: only parts, attribute and port definitions and unit types can"
        offered = ", ".join(sorted(definitions(loaded.model))) or "nothing to import"
        return f"the module '{module}' ({loaded.path}) has no name '{name}'; it has: {offered}"

    def check_language_name(self, node: ast.Attribute) -> None:
        if node.attr not in snakeoil.__all__:
            message = f"the module '{LANGUAGE}' has no name '{node.attr}'"
            raise self.stop(node, node.attr, message)

    def check_rebound(self, tree: ast.Module, found: _File) -> None:
        """A class or assignment with the name of a module hides the module (seen in the
        pilot: `engine = Engine()` beside `private import engine::Engine;`)."""
        for statement in tree.body:
            for name in _defined(statement):
                if name in found.modules or name in found.lines:
                    message = f"'{name}' is also the name of an imported module: rename it, the result could not tell them apart"
                    raise self.stop(statement, name, message)


def _defined(statement: ast.stmt) -> list[str]:
    """The names a class, function or assignment of the module defines."""
    if isinstance(statement, ast.Assign):
        return [t.id for t in statement.targets if isinstance(t, ast.Name)]
    name = getattr(statement, "name", None)
    return [name] if isinstance(name, str) else []


class ImportStopped(Exception):
    """An imported file has errors of its own; they are reported, `chain` says who asked."""

    def __init__(self, chain: str) -> None:
        super().__init__(chain)
        self.chain = chain


def _dotted(module: str) -> str:
    """The message for a module with a dot in its name (REQ-IMP-014, REQ-IMP-026)."""
    if module.split(".")[0] in sys.stdlib_module_names:
        return f"'{module}' is a module of Python: importing it needs the overlay"
    return (
        f"the import of '{module}' from a folder is not supported yet: "
        "only files of the same folder can be imported"
    )


def _later_form(module: str, alias: ast.alias) -> str:
    """The message for `import *` and `import <name> as <other>` (REQ-IMP-014)."""
    written = f"`from {module} import {ast.unparse(alias)}` is not supported yet: "
    if alias.name == "*":
        return written + "import the names one by one"
    return written + f"write `from {module} import {alias.name}`"


def _class_names(tree: ast.Module) -> dict[str, str]:
    """Every class of the file -> the class it stands in; "" for one outside of all."""
    names: dict[str, str] = {}
    for owner in (n for n in ast.walk(tree) if isinstance(n, ast.ClassDef)):
        for node in owner.body:
            if isinstance(node, ast.ClassDef):
                names.setdefault(node.name, owner.name)
    return names | {n.name: "" for n in tree.body if isinstance(n, ast.ClassDef)}


def _nothing(statement: ast.stmt) -> ast.stmt:
    """An import that says nothing, in the place of a statement that is done with.

    The statement stays, so that a string after it does not become the docstring.
    """
    return ast.copy_location(ast.Import([ast.alias(LANGUAGE)]), statement)
