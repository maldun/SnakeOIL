# SPDX-License-Identifier: LGPL-3.0-or-later
"""Derivation forms as SysML text: requirement and derivation definitions, usages, contexts.

(N-3.1, slice 9 and A-29, REQ-SWR-055 to REQ-SWR-064.)
"""

from collections.abc import Callable

from snakeoil.model import (
    ContextMember,
    ContextRef,
    DerivationDef,
    DerivationUse,
    Member,
    NestedPart,
    Perform,
    RequirementDecl,
    SatisfyDecl,
    StructureModel,
    UsageContext,
    UsageDecl,
)
from snakeoil.writer.names import lower_camel, quote
from snakeoil.writer.packages import doc_block

INDENT = "    "

IMPORT_LINE = f"{INDENT}private import RequirementDerivation::*;"


def usage_name(name: str) -> str:
    """A usage or context name: `SafetyCase` gives `safetyCase`, `Sys1` gives `sys1`."""
    result = lower_camel(name)
    return result[:1].lower() + result[1:]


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
        name = quote(lower_camel(end.name))
        lines.append(f"{INDENT * 2}end {mark} {name} : {quote(end.type)};")
    return [*lines, f"{INDENT}}}"]


def usage_lines(usage: UsageDecl, depth: int) -> list[str]:
    pad = INDENT * depth
    head = f"{pad}part {quote(usage_name(usage.name))} : {quote(usage.type)}"
    if not usage.usages:
        return [f"{head};"]
    inner = [line for u in usage.usages for line in usage_lines(u, depth + 1)]
    return [f"{head} {{", *inner, f"{pad}}}"]


def _satisfy(declaration: SatisfyDecl, pad: str) -> str:
    name = quote(lower_camel(declaration.name))
    path = ".".join(quote(usage_name(p)) for p in declaration.path)
    requirement = quote(declaration.requirement)
    return f"{pad}satisfy requirement {name} : {requirement} by {path};"


def _derivation_use(
    use: DerivationUse, ends: dict[str, list[str]], pad: str
) -> list[str]:
    """The bindings come in the order of the definition's ends (REQ-SWR-060)."""
    order = ends.get(use.definition, [])
    bindings = sorted(
        use.bindings, key=lambda b: order.index(b[0]) if b[0] in order else len(order)
    )
    name = f" {quote(lower_camel(use.name))}" if use.name else ""
    lines = [f"{pad}#derivation connection{name} : {quote(use.definition)} {{"]
    for end, declaration in bindings:
        target = quote(lower_camel(declaration))
        lines.append(f"{pad}{INDENT}end {quote(lower_camel(end))} ::> {target};")
    return [*lines, f"{pad}}}"]


MemberLines = Callable[[str, Member], list[str]]


def part_members(context: UsageContext) -> list[Member]:
    """The members of a context that a part class can have too."""
    derivation = ContextRef | SatisfyDecl | DerivationUse
    return [m for m in context.members if not isinstance(m, derivation)]


def context_block(
    context: UsageContext, ends: dict[str, list[str]], member_lines: MemberLines
) -> list[str]:
    pad = INDENT * 2
    lines = [
        f"{INDENT}part {quote(usage_name(context.name))} {{",
        *doc_block(context.doc, pad),
    ]
    for member in context.members:
        if isinstance(member, ContextRef):
            lines.append(f"{pad}ref :>> {quote(usage_name(member.name))};")
        elif isinstance(member, SatisfyDecl):
            lines.append(_satisfy(member, pad))
        elif isinstance(member, DerivationUse):
            lines += _derivation_use(member, ends, pad)
        else:
            lines += member_lines(context.name, member)
    return [*lines, f"{INDENT}}}"]


def context_names(context: UsageContext) -> list[tuple[str, str, int]]:
    """(SysML name, written name, line) of the named members of a context (REQ-SWR-064)."""
    found = [_member_entry(context.name, m) for m in context.members]
    return [entry for entry in found if entry is not None]


def _member_entry(owner: str, member: ContextMember) -> tuple[str, str, int] | None:
    if isinstance(member, Perform) or member.name is None:
        return None
    lowered = isinstance(member, ContextRef | NestedPart)
    name = usage_name(member.name) if lowered else lower_camel(member.name)
    return name, f"{owner}.{member.name}", member.line


def derivation_blocks(model: StructureModel) -> list[list[str]]:
    """The blocks in the order of REQ-SWR-062: requirements, derivations, usages."""
    return [
        *(requirement_block(r) for r in model.requirement_defs),
        *(derivation_block(d) for d in model.derivation_defs),
        *(usage_lines(u, 1) for u in model.usages),
    ]
