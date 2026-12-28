# SPDX-License-Identifier: MPL-2.0
"""The plain model of a model that has run.

Kept statements are copied as written; building code is replaced by what it built.
`origins` says for each line of the result which line of the model it comes from.
"""

import ast
import copy
import itertools
from collections.abc import Iterator
from dataclasses import dataclass, field, replace

from snakeoil.constants import LANGUAGE
from snakeoil.limits_calls import calls_in, imported_calls
from snakeoil.module_names import ModuleNames
from snakeoil.overlay.constants import HEADER, NEVER_RAN
from snakeoil.overlay.emit import Emitter
from snakeoil.overlay.problems import DefinitionError
from snakeoil.overlay.run import Run, Step


@dataclass
class Plain:
    text: str
    origins: list[int]
    changed: bool  # False: the model is plain already
    warnings: list[tuple[int, str]]  # line of the model, what is said


@dataclass
class _Block:
    lines: list[str]
    origins: list[int]


def _block(text: str, origin: int) -> _Block:
    lines = text.split("\n")
    return _Block(lines, [origin] * len(lines))


@dataclass
class _Names:
    """`module.name` in kept statements, and the imports that replace them."""

    modules: dict[str, str] = field(default_factory=dict)  # name here -> module
    uses: list[ast.Attribute] = field(default_factory=list)
    imports: dict[str, set[str]] = field(default_factory=dict)  # module -> names

    def note_imports(self, node: ast.stmt) -> None:
        if isinstance(node, ast.Import):
            for alias in node.names:
                self.modules[alias.asname or alias.name] = alias.name

    def note_use(self, run: Run, node: ast.Attribute, module: str) -> None:
        here = run.namespace.get(node.attr)
        source = self.imports.setdefault(module, set())
        base = node.value
        assert isinstance(base, ast.Name)
        there = getattr(run.namespace.get(base.id), node.attr, None)
        others = any(node.attr in n for m, n in self.imports.items() if m != module)
        if others or (here is not None and here is not there):
            reason = f"'{ast.unparse(node)}': the name '{node.attr}' means something else here too"
            raise DefinitionError(str(run.path), node.lineno, reason)
        source.add(node.attr)
        self.uses.append(node)


def _names(run: Run) -> _Names:
    names = _Names()
    for step in run.steps:
        if step.kept:
            names.note_imports(step.node)

    def use(node: ast.Attribute, module: str) -> None:
        names.note_use(run, node, module)

    visitor = ModuleNames(names.modules, use)
    for step in run.steps:
        if step.kept:
            visitor.visit(copy.deepcopy(step.node))
    return names


def _shorten(lines: list[str], first: int, uses: list[ast.Attribute]) -> list[str]:
    """Replace `e.Engine` by `Engine` in the lines that begin at line `first`."""
    encoded = [line.encode("utf-8") for line in lines]
    for node in sorted(uses, key=lambda n: (n.lineno, n.col_offset), reverse=True):
        index = node.lineno - first
        if not 0 <= index < len(encoded):
            continue
        if node.end_lineno != node.lineno or node.end_col_offset is None:
            continue
        line = encoded[index]
        start, end = node.col_offset, node.end_col_offset
        encoded[index] = line[:start] + node.attr.encode() + line[end:]
    return [line.decode("utf-8") for line in encoded]


class _Writer:
    def __init__(self, run: Run) -> None:
        self.run = run
        self.lines = run.source.split("\n")
        self.emitter = Emitter(run.namespace, run.rules, str(run.path))
        self.names = _names(run)
        self.changed = False
        self.language: set[str] = set()

    def copied(self, node: ast.stmt) -> _Block:
        decorators = getattr(node, "decorator_list", [])
        first = min([node.lineno, *[d.lineno for d in decorators]])
        written = self.lines[first - 1 : node.end_lineno]
        short = _shorten(written, first, self.names.uses)
        self.changed = self.changed or short != written
        return _Block(short, list(range(first, first + len(short))))

    def built(self, step: Step) -> list[_Block]:
        self.changed = True
        line = step.node.lineno
        return [self.built_class(c, line) for c in step.classes]

    def built_class(self, cls: type, line: int) -> _Block:
        """The lines of a rule come from the rule, all others from `line` (FR-13)."""
        block = _block(self.emitter.text(cls, line), line)
        rule = self.emitter.rule_line
        if rule is not None:
            for index, text in enumerate(block.lines):
                if text.lstrip().startswith(("constraint", "def constraint", "return")):
                    block.origins[index] = rule
        return block

    def unfinished(self, cls: type) -> bool:
        """A written requirement whose rule still uses values of the run."""
        rule = self.run.rules.get(cls)
        return rule is not None and rule.changed

    def statement(self, step: Step) -> list[_Block]:
        node = step.node
        if not step.kept or any(self.unfinished(c) for c in step.classes):
            return self.built(step)
        if isinstance(node, ast.ImportFrom) and node.module == LANGUAGE:
            self.language |= {a.name for a in node.names}
            return []
        if isinstance(node, ast.Import) and self.shortened_import(node):
            self.changed = True
            return []
        return [self.copied(node)]

    def shortened_import(self, node: ast.Import) -> bool:
        return all(a.asname or a.name in self.names.modules for a in node.names) and (
            any(self.names.imports.get(a.name) for a in node.names)
        )

    def import_block(self) -> list[_Block]:
        blocks = []
        imports = dict(self.names.imports)
        language = self.language | imports.pop(LANGUAGE, set()) | self.emitter.used
        needed = "typing.Literal" in language
        language.discard("typing.Literal")
        if needed and not self.imports_literal():
            blocks.append(_block("from typing import Literal", 1))
        for module, names in [*sorted(imports.items()), (LANGUAGE, language)]:
            if names:
                text = f"from {module} import {', '.join(sorted(names))}"
                blocks.append(_block(text, 1))
        return blocks

    def imports_literal(self) -> bool:
        """A copied statement already says `from typing import Literal`."""
        return any(
            isinstance(s.node, ast.ImportFrom)
            and s.node.module == "typing"
            and any(a.name == "Literal" and not a.asname for a in s.node.names)
            for s in self.run.steps
        )

    def write(self) -> Plain:
        head: list[_Block] = []
        body: list[_Block] = []
        for index, step in enumerate(self.run.steps):
            blocks = self.statement(step)
            is_doc = index == 0 and _is_string(step.node)
            is_future = (
                isinstance(step.node, ast.ImportFrom)
                and step.node.module == "__future__"
            )
            (head if is_doc or is_future else body).extend(blocks)
        parts = [*head, *self.import_block(), *body]
        top = self.top_comments()
        plain = _joined(top, parts, self.run.path.name, self.changed)
        rules = self.run.rules.values()
        said = sorted({(r.line, r.warning) for r in rules if r.warning})
        return replace(plain, warnings=sorted({*said, *self.lost_limits()}))

    def lost_limits(self) -> Iterator[tuple[int, str]]:
        """The calls of `limits` in code that is not copied (REQ-SYN-064).

        One that ran was refused before, so these never ran.
        """
        names = imported_calls(self.run.tree)
        for step in self.run.steps:
            if step.kept and not any(self.unfinished(c) for c in step.classes):
                continue
            for call in calls_in(step.node, names):
                yield call.lineno, NEVER_RAN

    def top_comments(self) -> list[str]:
        """The comment lines at the head of the file, such as the licence line."""
        return list(itertools.takewhile(lambda x: x.startswith("#"), self.lines))


def _is_string(node: ast.stmt) -> bool:
    return isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant)


def _joined(top: list[str], blocks: list[_Block], source: str, changed: bool) -> Plain:
    lines = [HEADER.format(source=source).rstrip("\n"), *top]
    origins = [1, *range(1, len(top) + 1)]
    for block in blocks:
        first = block.lines[0]
        gap = 2 if first.startswith(("@", "class ")) else 1
        lines += [""] * gap + block.lines
        origins += [block.origins[0]] * gap + block.origins
    return Plain("\n".join(lines) + "\n", origins, changed, [])


def plain_model(run: Run) -> Plain:
    return _Writer(run).write()
