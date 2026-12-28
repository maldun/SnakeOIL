# SPDX-License-Identifier: MPL-2.0
"""Names for problems found in the syntax tree: what the author wrote, not the tree's class."""

import ast
import inspect
import os
from pathlib import Path

from snakeoil.support.constants import CLASS_MARKS, ELLIPSIS, LIMIT, PURE


def module_name(file: str) -> str:
    """The file name without its suffix, read as UTF-8 whatever the locale says.

    A name that is not UTF-8 stays as the locale decoded it.
    """
    stem = Path(file).stem.removesuffix(PURE)
    try:
        return os.fsencode(stem).decode("utf-8")
    except UnicodeError:
        return stem


def source_name(node: ast.AST) -> str:
    """The name of a class, function or target, else the source text, cut at LIMIT."""
    name = getattr(node, "name", None)
    if isinstance(name, str):
        return name
    if isinstance(node, ast.Expr):
        node = node.value
    try:
        text = " ".join(ast.unparse(node).split())
    except (ValueError, RecursionError):  # an integer too long to print
        if isinstance(node, ast.Constant):
            return "a very long number"
        return type(node).__name__
    return text if len(text) <= LIMIT else text[: LIMIT - len(ELLIPSIS)] + ELLIPSIS


def keyword_note(node: ast.ClassDef) -> str:
    """` (class keyword: metaclass=type)` for a class with keywords, else nothing."""
    if not node.keywords:
        return ""
    return " (class keyword: " + ", ".join(source_name(k) for k in node.keywords) + ")"


def decorator_text(node: ast.expr) -> str:
    """A decorator as written, without its arguments: `final`, `snakeoil.private`."""
    return source_name(node.func if isinstance(node, ast.Call) else node)


def written_name(node: ast.expr) -> str | None:
    """The name a decorator counts as: a plain name, or `snakeoil.<class mark>`.

    None for any other dotted name: it is defined nowhere (REQ-SRD-109, REQ-SRD-119).
    """
    target = node.func if isinstance(node, ast.Call) else node
    if (
        isinstance(target, ast.Attribute)
        and isinstance(target.value, ast.Name)
        and target.value.id == "snakeoil"
        and target.attr in CLASS_MARKS
    ):
        return target.attr
    return target.id if isinstance(target, ast.Name) else None


def doc_lines(text: str | None) -> list[str]:
    """The lines of a docstring as the reader gives them: cleaned, none for blank text."""
    if text is None or not text.strip():
        return []
    return inspect.cleandoc(text).splitlines()


def has_machine_base(node: ast.ClassDef) -> bool:
    """True for a class that derives from `StateMachine`."""
    return any(isinstance(b, ast.Name) and b.id == "StateMachine" for b in node.bases)


def is_requirement_decorator(node: ast.expr) -> bool:
    """A decorator written as `requirement`, in any form."""
    target = node.func if isinstance(node, ast.Call) else node
    name = target.id if isinstance(target, ast.Name) else getattr(target, "attr", "")
    return name == "requirement"


def requirement_classes(classes: list[ast.ClassDef]) -> set[str]:
    """Classes that are requirements, and the classes derived from them.

    A class derived from a base written below it counts too, so that it is reported.
    """
    names = {
        node.name
        for node in classes
        if any(is_requirement_decorator(d) for d in node.decorator_list)
    }
    known = -1
    while known != len(names):
        known = len(names)
        names |= {
            node.name
            for node in classes
            if any(isinstance(b, ast.Name) and b.id in names for b in node.bases)
        }
    return names
