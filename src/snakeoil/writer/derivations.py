# SPDX-License-Identifier: MPL-2.0
"""Derivation forms as SysML text: requirement and derivation definitions, usages, contexts.

(N-3.1, slice 9 and A-29, REQ-SWR-055 to REQ-SWR-064.)
"""

from collections.abc import Callable

from snakeoil.model import (
    Binding,
    ContextMember,
    ContextRef,
    DerivationDef,
    DerivationUse,
    Member,
    Perform,
    RequirementDecl,
    SatisfyDecl,
    StructureModel,
    UsageContext,
    UsageDecl,
)
from snakeoil.support.names import quote
from snakeoil.support.writer_constants import INDENT
from snakeoil.writer.packages import doc_block


def needs_import(model: StructureModel) -> bool:
    """True if the model has a derivation definition or usage (REQ-SWR-061)."""
    return bool(model.derivation_defs) or any(
        isinstance(m, DerivationUse) for c in model.contexts for m in c.members
    )


def requirement_block(requirement: RequirementDecl) -> list[str]:
    head = f"{INDENT}requirement def {quote(requirement.name)}"
    if not requirement.doc:
        return [f"{head};"]
    return [f"{head} {{", *doc_block(requirement.doc, INDENT * 2), f"{INDENT}}}"]


def derivation_block(definition: DerivationDef) -> list[str]:
    lines = [
        f"{INDENT}#derivation connection def {quote(definition.name)} {{",
        *doc_block(definition.doc, INDENT * 2),
    ]
    for end in definition.ends:
        mark = "#original" if end.kind == "original" else "#derive"
        name = quote(end.name)
        lines.append(f"{INDENT * 2}end {mark} {name} : {quote(end.type)};")
    return [*lines, f"{INDENT}}}"]


def usage_lines(usage: UsageDecl, depth: int) -> list[str]:
    pad = INDENT * depth
    head = f"{pad}part {quote(usage.name)} : {quote(usage.type)}"
    if not usage.usages:
        return [f"{head};"]
    inner = [line for u in usage.usages for line in usage_lines(u, depth + 1)]
    return [f"{head} {{", *inner, f"{pad}}}"]


def _satisfy(declaration: SatisfyDecl, pad: str) -> str:
    name = quote(declaration.name)
    path = ".".join(quote(p) for p in declaration.path)
    requirement = quote(declaration.requirement)
    return f"{pad}satisfy requirement {name} : {requirement} by {path};"


def _derivation_use(use: DerivationUse, pad: str) -> list[str]:
    """The bindings come in the order of the call (REQ-SWR-060)."""
    name = f" {quote(use.name)}" if use.name else ""
    lines = [f"{pad}#derivation connection{name} : {quote(use.definition)} {{"]
    for end, declaration in use.bindings:
        target = quote(declaration)
        lines.append(f"{pad}{INDENT}end {quote(end)} ::> {target};")
    return [*lines, f"{pad}}}"]


MemberLines = Callable[[str, Member], list[str]]


def part_members(context: UsageContext) -> list[Member]:
    """The members of a context that a part class can have too."""
    members: list[Member] = []
    for member in context.members:
        if not isinstance(member, ContextRef | SatisfyDecl | DerivationUse):
            members.append(member)
    return members


def context_block(context: UsageContext, member_lines: MemberLines) -> list[str]:
    pad = INDENT * 2
    lines = [
        f"{INDENT}part {quote(context.name)} {{",
        *doc_block(context.doc, pad),
    ]
    for member in context.members:
        if isinstance(member, ContextRef):
            lines.append(f"{pad}ref :>> {quote(member.name)};")
        elif isinstance(member, SatisfyDecl):
            lines.append(_satisfy(member, pad))
        elif isinstance(member, DerivationUse):
            lines += _derivation_use(member, pad)
        else:
            lines += member_lines(context.name, member)
    return [*lines, f"{INDENT}}}"]


def context_names(context: UsageContext) -> list[tuple[str, str, int]]:
    """(SysML name, written name, line) of the named members of a context (REQ-SWR-064)."""
    found = [_member_entry(context.name, m) for m in context.members]
    return [entry for entry in found if entry is not None]


def _member_entry(owner: str, member: ContextMember) -> tuple[str, str, int] | None:
    if isinstance(member, Perform | Binding) or member.name is None:
        return None
    name = member.name
    return name, f"{owner}.{member.name}", member.line
