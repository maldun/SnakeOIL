# SPDX-License-Identifier: MPL-2.0
"""Package forms as SysML text: documentation, imports, aliases, comments (N-3.1, slice 8)."""

from snakeoil.model import AliasDecl, CommentDecl, ImportDecl
from snakeoil.support.names import quote
from snakeoil.support.rendering import break_marks, prose_lines
from snakeoil.support.writer_constants import INDENT


def doc_block(lines: list[str], indent: str) -> list[str]:
    """The doc block of a package or definition, none if there is no documentation (REQ-SWR-049)."""
    return prose_lines("\n".join(lines), indent) if lines else []


def comment_block(head: str, lines: list[str], indent: str) -> list[str]:
    """`comment Comment1 /* text */`, a block with an asterisk per line for several lines."""
    if len(lines) == 1:
        return [f"{indent}{head} /* {break_marks(lines[0])} */"]
    body = [f"{indent} * {break_marks(line)}".rstrip() for line in lines]
    return [f"{indent}{head} /*", *body, f"{indent} */"]


def name_of(name: str) -> str:
    """A name in SysML: a qualified library name stays as it is, any other is quoted if needed."""
    return name if "::" in name else quote(name)


def import_line(declaration: ImportDecl) -> str:
    keyword = "public" if declaration.public else "private"
    return f"{INDENT}{keyword} import {declaration.package}::{quote(declaration.name)};"


def visibility_prefix(visibility: str | None) -> str:
    return f"{visibility} " if visibility else ""


def alias_block(alias: AliasDecl) -> list[str]:
    head = f"{INDENT}alias {quote(alias.name)} for {name_of(alias.target)}"
    inner = doc_block(alias.doc, INDENT * 2)
    for lines in alias.comments:
        inner += comment_block("comment", lines, INDENT * 2)
    if not inner:
        return [f"{head};"]
    return [f"{head} {{", *inner, f"{INDENT}}}"]


def comment_decl_block(comment: CommentDecl) -> list[str]:
    if comment.about is not None:
        head = f"comment about {quote(comment.about)}"
    elif comment.name is not None:
        head = f"comment {quote(comment.name)}"
    else:
        head = "comment"
    return comment_block(head, comment.text, INDENT)
