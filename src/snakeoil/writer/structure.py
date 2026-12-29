# SPDX-License-Identifier: MPL-2.0
"""The structure writer: a structure model as SysML v2 text (N-3, N-3.1).

Layout (REQ-SWR-011): four-space indent, LF line ends, one blank line between
definitions, the text ends with one LF. After the documentation and the imports the
elements keep the order of the model file (REQ-SWR-065); a generated port definition
stands directly before its owner.
Names that the SysML text cannot hold unquoted are quoted (REQ-SWR-013);
names that become equal are an error (REQ-SWR-015).
"""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Protocol

from snakeoil.diagnostics import Diagnostics, Problem
from snakeoil.model import (
    ActionDef,
    ActionMember,
    ActionUsage,
    AssertConstraint,
    AttributeDef,
    AttributeType,
    Binding,
    Interface,
    Member,
    NestedAction,
    NestedPart,
    PartDef,
    PartUsage,
    Perform,
    PortDecl,
    PortDefinition,
    PortUsage,
    Replacing,
    RequirementModel,
    SignaturePort,
    StateMachineDef,
    StructureModel,
    UnitType,
    UsageContext,
)
from snakeoil.support.names import (
    literal,
    qualified,
    quote,
    spelled_with_class,
    written,
)
from snakeoil.support.rendering import render
from snakeoil.support.writer_constants import IMPORT_LINE, INDENT, SCALAR_TYPES
from snakeoil.writer.actions import (
    action_block,
    action_usage_line,
    interface_perform_line,
    perform_lines,
    subject_name,
)
from snakeoil.writer.derivations import (
    context_block,
    context_names,
    derivation_block,
    needs_import,
    part_members,
    requirement_block,
    usage_lines,
)
from snakeoil.writer.hiding import Spelling, report_hidden
from snakeoil.writer.packages import (
    alias_block,
    comment_decl_block,
    doc_block,
    import_line,
    name_of,
    visibility_prefix,
)


def sysml_type(name: str) -> str:
    """int, float, bool and str become Integer, Real, Boolean and String."""
    return SCALAR_TYPES.get(name) or name_of(name)


def port_definition_name(owner: str, port: PortDecl | SignaturePort) -> str:
    """`owner` is the part name, plus the names of the nested parts around the port."""
    return f"{owner}_{port.name}_Port"


def generated_ports(
    owner: str, members: list[Member]
) -> list[tuple[str, PortDecl | SignaturePort]]:
    """The declared ports of the members and of all nested parts, with their owner."""
    found: list[tuple[str, PortDecl | SignaturePort]] = []
    for member in members:
        if isinstance(member, PortDecl | SignaturePort):
            found.append((owner, member))
        elif isinstance(member, NestedPart):
            found += generated_ports(f"{owner}_{member.name}", member.members)
    return found


def unit_type(unit: UnitType) -> list[str]:
    head = f"{INDENT}attribute def {quote(unit.name)} :> {sysml_type(unit.base)}"
    if not unit.doc:
        return [f"{head};"]
    return [f"{head} {{", *doc_block(unit.doc, INDENT * 2), f"{INDENT}}}"]


def port_definition(owner: str, port: PortDecl | SignaturePort) -> list[str]:
    lines = [f"{INDENT}port def {quote(port_definition_name(owner, port))} {{"]
    if isinstance(port, PortDecl):
        feature = f"{port.direction} {quote(port.name)} : {sysml_type(port.type)};"
        lines.append(f"{INDENT * 2}{feature}")
    else:
        for argument, argument_type in port.inputs:
            feature = f"in {quote(argument)} : {sysml_type(argument_type)};"
            lines.append(f"{INDENT * 2}{feature}")
        if port.output is not None:
            lines.append(f"{INDENT * 2}out result : {sysml_type(port.output)};")
    lines.append(f"{INDENT}}}")
    return lines


def member_name(member: Member) -> str:
    if isinstance(member, Perform | Binding):
        return ""  # a perform and a binding have no name
    return member.name or ""  # nor has a relation that is not named


def attribute_definition(definition: AttributeType) -> list[str]:
    """`attribute def X;`, or with a body holding the members (REQ-SWR-037)."""
    head = f"{INDENT}{visibility_prefix(definition.visibility)}attribute def {quote(definition.name)}"
    if not definition.members and not definition.doc:
        return [f"{head};"]
    lines = [f"{head} {{", *doc_block(definition.doc, INDENT * 2)]
    for member in definition.members:
        lines += member_lines(definition.name, member)
    return [*lines, f"{INDENT}}}"]


def declared_port_definition(definition: PortDefinition) -> list[str]:
    head = f"{INDENT}{visibility_prefix(definition.visibility)}port def {quote(definition.name)}"
    lines = [f"{head} {{", *doc_block(definition.doc, INDENT * 2)]
    for feature in definition.features:
        text = (
            f"{feature.direction} {quote(feature.name)} : {sysml_type(feature.type)};"
        )
        lines.append(f"{INDENT * 2}{text}")
    lines.append(f"{INDENT}}}")
    return lines


def _nested_part_lines(
    owner: str, member: NestedPart, pad: str, depth: int
) -> list[str]:
    """A nested part usage and its members, one step deeper."""
    name = quote(member.name)
    inside = f"{owner}_{member.name}"
    inner = [
        *doc_block(member.doc, pad + INDENT),
        *(line for m in member.members for line in member_lines(inside, m, depth + 1)),
    ]
    return [f"{pad}part {name} {{", *inner, f"{pad}}}"]


def _interface_lines(member: Interface, pad: str, name: str) -> list[str]:
    """An interface that connects two ports, with its `perform` when it has one."""
    (a_part, a_port), (b_part, b_port) = member.ends
    a_end = f"{quote(a_part)}.{quote(a_port)}"
    b_end = f"{quote(b_part)}.{quote(b_port)}"
    line = f"{pad}interface {name} connect {a_end} to {b_end}"
    if member.perform is None:
        return [f"{line};"]
    return [
        f"{line} {{",
        interface_perform_line(member.perform, pad + INDENT),
        f"{pad}}}",
    ]


def _binding_line(binding: Binding, pad: str) -> str:
    """`bind a = b;` with quoted names (REQ-SWR-068)."""
    first, second = (
        ".".join(quote(name) for name in end if name is not None)
        for end in binding.ends
    )
    return f"{pad}bind {first} = {second};"


def _relation_lines(relation: AssertConstraint, pad: str) -> list[str]:
    """`assert constraint name { formula }`, on several lines with a documentation.

    Requirements: REQ-SWR-070, REQ-SWR-049.
    """
    name = "" if relation.name is None else f"{quote(relation.name)} "
    head, formula = f"{pad}assert constraint {name}{{", render(relation.formula, "")
    if not relation.doc:
        return [f"{head} {formula} }}"]
    inside = pad + INDENT
    return [head, *doc_block(relation.doc, inside), f"{inside}{formula}", f"{pad}}}"]


def member_lines(
    owner: str, member: Member, depth: int = 2, generals: list[str] | None = None
) -> list[str]:
    """The lines of one member; nested parts recurse one step deeper.

    `generals` are the general types of the part that holds it (A-96).
    """
    if isinstance(member, Perform):
        return perform_lines(member, INDENT * depth)
    pad = INDENT * depth
    if isinstance(member, Binding):
        return [_binding_line(member, pad)]
    if isinstance(member, AssertConstraint):
        return _relation_lines(member, pad)
    name = _declared_name(member, generals or [])
    if isinstance(member, NestedPart):
        return _nested_part_lines(owner, member, pad, depth)
    if isinstance(member, Interface):
        return _interface_lines(member, pad, name)
    if isinstance(member, PortUsage | AttributeDef | PartUsage):
        return [f"{pad}{_usage_text(name, member)};"]
    return [f"{pad}port {name} : {quote(port_definition_name(owner, member))};"]


def _declared_name(member: Member, generals: list[str]) -> str:
    """`name`, `:>> name`, `:>> G::name` or `:>> A::name, B::name` (REQ-SWR-072)."""
    name = quote(member_name(member))
    replaces = member.replaces if isinstance(member, Replacing) else []
    if spelled_with_class(replaces, generals):
        return ":>> " + ", ".join(f"{qualified(c)}::{name}" for c in replaces)
    return f":>> {name}" if replaces and not _marked(member) else name


def _marked(member: Member) -> bool:
    """`e: E = redefines(G.e)`: the mark says what `:>>` says (REQ-SWR-043)."""
    return (
        isinstance(member, PartUsage)
        and member.redefines is not None
        and member.redefines.split("::")[-1] == member.name
    )


def _usage_text(name: str, member: PortUsage | AttributeDef | PartUsage) -> str:
    """A port, attribute or part usage, without the semicolon."""
    if isinstance(member, PortUsage):
        tilde = "~" if member.conjugated else ""
        return f"port {name} : {tilde}{quote(member.type)}"
    if isinstance(member, AttributeDef):
        return f"attribute {name} : {sysml_type(member.type)}{_value_text(member)}"
    return part_usage(name, member)


def _value_text(attribute: AttributeDef) -> str:
    """`default = ...` of a plain value; `= ...` of a bound end or a formula."""
    if attribute.formula is not None:
        return f" = {render(attribute.formula, '')}"  # REQ-SWR-071
    if attribute.bound is not None:
        return f" = {'.'.join(quote(name) for name in attribute.bound)}"
    if attribute.default is not None:
        return f" default = {literal(attribute.default)}"  # REQ-STR-050, REQ-SWR-006
    return ""


def multiplicity(usage: PartUsage) -> str:
    """`[*]`, `[n]` or `[lo..hi]`; nothing for the default 1 to 1 (REQ-SWR-041)."""
    lower, upper = usage.lower, usage.upper
    if (lower, upper) == (1, 1):
        return ""
    if upper is None:
        return "[*]" if lower == 0 else f"[{lower}..*]"
    return f"[{lower}]" if lower == upper else f"[{lower}..{upper}]"


def part_usage(name: str, usage: PartUsage) -> str:
    """`ref part x : T[4] subsets y redefines z` without the semicolon (REQ-SWR-038..043)."""
    keyword = "ref part" if usage.reference else "part"
    text = f"{keyword} {name} : {sysml_type(usage.type)}{multiplicity(usage)}"
    if usage.subsets is not None:
        text += f" subsets {quote(usage.subsets)}"
    if usage.redefines is not None and not (_marked(usage) and name.startswith(":>>")):
        text += f" redefines {qualified(usage.redefines)}"
    return text


def part_definition(part: PartDef) -> list[str]:
    prefix = visibility_prefix(part.visibility) + ("abstract " if part.abstract else "")
    head = f"{INDENT}{prefix}part def {quote(part.name)}"
    if part.general_types:
        head += " :> " + ", ".join(quote(g) for g in part.general_types)
    lines = [f"{head} {{", *doc_block(part.doc, INDENT * 2)]
    for member in part.members:
        lines += member_lines(part.name, member, generals=part.general_types)
    lines.append(f"{INDENT}}}")
    return lines


class _Collisions:
    """Finds names that become equal in the SysML text (REQ-SWR-015)."""

    def __init__(
        self, model: StructureModel, diagnostics: Diagnostics, file: str
    ) -> None:
        self.model = model
        self.file = file
        self.diagnostics = diagnostics
        self.reported: set[frozenset[str]] = set()

    def error(
        self, line: int, names: tuple[str, str], where: str, sysml_name: str
    ) -> None:
        key = frozenset(names)  # the same pair seen as members and as definitions
        if key in self.reported:
            return
        self.reported.add(key)
        message = f"'{names[0]}' and '{names[1]}' in {where} both become '{sysml_name}'"
        problem = Problem(self.file, line, 1, names[1], "error", message)
        self.diagnostics.report(problem)

    def find(self, requirements: RequirementModel | None) -> None:
        """Check package definitions, members of each part and features of ports."""
        ports = [
            (port_definition_name(owner, m), f"{owner}.{m.name}", m.line)
            for p in self.model.parts
            for owner, m in generated_ports(p.name, p.members)
        ] + [
            (port_definition_name(owner, m), f"{owner}.{m.name}", m.line)
            for c in self.model.contexts
            for owner, m in generated_ports(c.name, part_members(c))
        ]
        package = (
            [(u.name, u.name, u.line) for u in self.model.unit_types]
            + [(a.name, a.name, a.line) for a in self.model.attribute_types]
            + [(d.name, d.name, d.line) for d in self.model.port_defs]
            + [(p.name, p.name, p.line) for p in self.model.parts]
            + [(d.name, d.name, d.line) for d in self.model.action_defs]
            + [(u.name, u.name, u.line) for u in self.model.action_usages]
            + [(m.name, m.name, m.line) for m in self.model.state_machines]
            + [(a.name, a.name, a.line) for a in self.model.aliases]
            + self.derivation_names()
            + ports
        )
        self.within(package, "the package")
        self.requirement_names(package, requirements)
        for definition in self.model.port_defs:
            self.within(
                [
                    (f.name, f"{definition.name}.{f.name}", f.line)
                    for f in definition.features
                ],
                f"port definition '{definition.name}'",
            )
        for attribute_type in self.model.attribute_types:
            self.within(
                [
                    (m.name, f"{attribute_type.name}.{m.name}", m.line)
                    for m in attribute_type.members
                ],
                f"attribute definition '{attribute_type.name}'",
            )
        for part in self.model.parts:
            self.members(part.name, part.members, f"part '{part.name}'")
        for context in self.model.contexts:
            self.contexts(context)
        self.actions()
        self.machines()

    def contexts(self, context: UsageContext) -> None:
        """The members of a context, and those of its nested parts (REQ-SWR-064)."""
        self.within(context_names(context), f"part usage '{context.name}'")
        self.inside(context.name, part_members(context))

    def derivation_names(self) -> list[tuple[str, str, int]]:
        """Names of requirement definitions, derivations, usages and contexts (REQ-SWR-062)."""
        m = self.model
        return (
            [(r.name, r.name, r.line) for r in m.requirement_defs]
            + [(d.name, d.name, d.line) for d in m.derivation_defs]
            + [(u.name, u.name, u.line) for u in m.usages]
            + [(c.name, c.name, c.line) for c in m.contexts]
        )

    def machines(self) -> None:
        """Check the members of each state machine (REQ-SWR-035)."""
        for machine in self.model.state_machines:
            self.within(
                [
                    (
                        subject_name(machine),
                        f"{machine.name}.{machine.subject}",
                        machine.line,
                    )
                ]
                + [(s.name, f"{machine.name}.{s.name}", s.line) for s in machine.states]
                + [
                    (t.name, f"{machine.name}.{t.name}", t.line)
                    for t in machine.transitions
                ],
                f"state machine '{machine.name}'",
            )

    def actions(self) -> None:
        """Check the members of each action and the action usages (REQ-SWR-029)."""
        for definition in self.model.action_defs:
            self.action_members(definition.name, definition.members)
        self.within(
            [(u.name, u.name, u.line) for u in self.model.action_usages],
            "the action usages",
        )

    def action_members(self, owner: str, members: list[ActionMember]) -> None:
        self.within(
            [(_action_member_name(m), f"{owner}.{m.name}", m.line) for m in members],
            f"action '{owner}'",
        )
        for member in members:
            if isinstance(member, NestedAction):
                self.action_members(f"{owner}.{member.name}", member.members)

    def members(self, owner: str, members: list[Member], where: str) -> None:
        """Check the members of a part and, below it, of every nested part."""
        self.within(
            [
                (member_name(m), source_label(owner, m), m.line)
                for m in members
                if not isinstance(m, Perform | Binding) and m.name is not None
            ],
            where,
        )
        self.inside(owner, members)

    def inside(self, owner: str, members: list[Member]) -> None:
        """The checks below the member names: types, nested parts and port features."""
        for member in members:
            self.named_like_type(owner, member)
            if isinstance(member, NestedPart):
                self.members(
                    owner + member.name,
                    member.members,
                    f"nested part '{member.name}'",
                )
            elif isinstance(member, SignaturePort):
                features = [(n, n, member.line) for n, _ in member.inputs]
                if member.output is not None:
                    features.append(
                        ("result", f"{owner}.{member.name}.result", member.line)
                    )
                self.within(features, f"port '{member.name}' of '{owner}'")

    def named_like_type(self, owner: str, member: Member) -> None:
        """A usage named like its type is rejected by the pilot: the type resolves to the usage."""
        if not isinstance(member, PartUsage | AttributeDef | PortUsage):
            return
        if isinstance(member, AttributeDef) and member.type in SCALAR_TYPES:
            return
        if quote(member_name(member)) != sysml_type(member.type):
            return
        message = (
            f"'{owner}.{member.name}' is named like its type '{member.type}': "
            "the usage would hide the type; rename the member"
        )
        problem = Problem(self.file, member.line, 1, member.name, "error", message)
        self.diagnostics.report(problem)

    def requirement_names(
        self,
        package: list[tuple[str, str, int]],
        requirements: RequirementModel | None,
    ) -> None:
        """Requirement definitions against each other and the other definitions.

        The error names the line of the later one, whichever kind it is.
        """
        taken = {sysml_name: (name, line) for sysml_name, name, line in package}
        for requirement in requirements.requirements if requirements else []:
            here = (requirement.name, requirement.line)
            other = taken.setdefault(requirement.name, here)
            if other is not here:
                first, second = sorted((other, here), key=lambda item: item[1])
                names = (first[0], second[0])
                self.error(second[1], names, "the package", requirement.name)

    def within(self, items: list[tuple[str, str, int]], where: str) -> None:
        first: dict[str, tuple[str, int]] = {}
        for sysml_name, source_name, line in items:
            if sysml_name in first:
                self.error(line, (first[sysml_name][0], source_name), where, sysml_name)
            else:
                first[sysml_name] = (source_name, line)


def _action_member_name(member: ActionMember) -> str:
    if isinstance(member, NestedAction):
        return member.name
    return member.name


def source_label(owner: str, member: Member) -> str:
    """How a member is named in a collision message; interfaces say so."""
    suffix = " (interface)" if isinstance(member, Interface) else ""
    if isinstance(member, Binding):
        return f"{owner}.bind"
    name = "perform" if isinstance(member, Perform) else member.name
    return f"{owner}.{name}{suffix}"


def check_reserved(members: list[Member], diagnostics: Diagnostics, file: str) -> None:
    """Warn for member names the SysML libraries use, also in nested parts (REQ-SWR-012)."""
    for member in members:
        if not isinstance(member, Perform | Binding) and member.name is not None:
            diagnostics.check_name(member.name, file, member.line, 1)
        if isinstance(member, NestedPart):
            check_reserved(member.members, diagnostics, file)


def check_reserved_actions(
    members: list[ActionMember], diagnostics: Diagnostics, file: str
) -> None:
    """Warn for member names of an action that the SysML libraries use (F-4)."""
    for member in members:
        diagnostics.check_name(member.name, file, member.line, 1)
        if isinstance(member, NestedAction):
            check_reserved_actions(member.members, diagnostics, file)


def check_reserved_machine(
    machine: StateMachineDef, diagnostics: Diagnostics, file: str
) -> None:
    """Warn for state, action and transition names the SysML libraries use (REQ-SWR-035)."""
    for state in machine.states:
        diagnostics.check_name(state.name, file, state.line, 1)
        for action in state.actions:
            diagnostics.check_name(action.name, file, action.line, 1)
    for transition in machine.transitions:
        diagnostics.check_name(transition.name, file, transition.line, 1)


Placed = tuple[int, object, list[str]]  # line of the element, the element, its block


class _Lined(Protocol):
    @property
    def line(self) -> int: ...


def library_name(name: str) -> str | None:
    """The library name a type is written with: `Real`, or `ISQ` in `ISQ::Torque`."""
    written = sysml_type(name)
    if name in SCALAR_TYPES:
        return written
    return written.split("::")[0] if "::" in written else None


_SPELLING = Spelling(
    type_name=sysml_type,
    member=written,
    usage=written,
    action=written,
    port_definition=port_definition_name,
    library=library_name,
)


def context_blocks(
    context: UsageContext, diagnostics: Diagnostics, file: str
) -> list[list[str]]:
    """A usage context, after the port definitions its ports need."""
    members = part_members(context)
    check_reserved(members, diagnostics, file)
    ports = [port_definition(o, m) for o, m in generated_ports(context.name, members)]
    return [*ports, context_block(context, member_lines)]


def _place(element: _Lined, *blocks: list[str]) -> list[Placed]:
    return [(element.line, element, block) for block in blocks]


@dataclass(frozen=True)
class Fragments:
    """The writers of N-3.2 and N-3.3 that the document writer places; N-3 wires them in."""

    requirement_blocks: Callable[[RequirementModel, Diagnostics, str], list[list[str]]]
    state_machine_block: Callable[[StateMachineDef], list[str]]


def placed_definitions(
    model: StructureModel, fragments: Fragments, diagnostics: Diagnostics, file: str
) -> list[Placed]:
    """The blocks of the structure and behavior elements, not yet in order."""
    placed: list[Placed] = []
    for unit in model.unit_types:
        placed += _place(unit, unit_type(unit))
    for attribute in model.attribute_types:
        placed += _place(attribute, attribute_definition(attribute))
    for declared in model.port_defs:
        placed += _place(declared, declared_port_definition(declared))
    for definition in model.action_defs:
        check_reserved_actions(definition.members, diagnostics, file)
        placed += _place(definition, action_block(definition))
    for action in model.action_usages:
        placed += _place(action, [action_usage_line(action)])
    for part in model.parts:
        check_reserved(part.members, diagnostics, file)
        ports = generated_ports(part.name, part.members)
        generated = [port_definition(o, m) for o, m in ports]
        placed += _place(part, *generated, part_definition(part))
    for machine in model.state_machines:
        check_reserved_machine(machine, diagnostics, file)
        placed += _place(machine, fragments.state_machine_block(machine))
    return placed


def placed_others(
    model: StructureModel,
    fragments: Fragments,
    requirements: RequirementModel | None,
    diagnostics: Diagnostics,
    file: str,
) -> list[Placed]:
    """The blocks of the requirements, derivation forms, aliases and comments."""
    placed = _placed_definitions(model, diagnostics, file)
    if requirements is not None:
        written = fragments.requirement_blocks(requirements, diagnostics, file)
        for requirement, block in zip(requirements.requirements, written, strict=True):
            placed += _place(requirement, block)
    for alias in model.aliases:
        placed += _place(alias, alias_block(alias))
    for comment in model.comments:
        placed += _place(comment, comment_decl_block(comment))
    return placed


def _placed_definitions(
    model: StructureModel, diagnostics: Diagnostics, file: str
) -> list[Placed]:
    """The blocks of the requirement and derivation definitions, usages and contexts."""
    placed: list[Placed] = []
    for declaration in model.requirement_defs:
        placed += _place(declaration, requirement_block(declaration))
    for derivation in model.derivation_defs:
        placed += _place(derivation, derivation_block(derivation))
    for usage in model.usages:
        placed += _place(usage, usage_lines(usage, 1))
    for context in model.contexts:
        placed += _place(context, *context_blocks(context, diagnostics, file))
    return placed


def in_file_order(placed: list[Placed]) -> list[list[str]]:
    """The blocks by line (REQ-SWR-065).

    An action usage that directly follows its definition, or another usage of it, stays
    in that block, without a blank line (REQ-SWR-025).
    """
    blocks: list[list[str]] = []
    action = None  # the action definition whose block is the last one
    for _, element, block in sorted(placed, key=lambda item: item[0]):
        if isinstance(element, ActionUsage) and element.type == action:
            blocks[-1] += block
            continue
        action = element.name if isinstance(element, ActionDef) else None
        blocks.append(list(block))
    return blocks


def write_structure(
    model: StructureModel,
    diagnostics: Diagnostics,
    requirements: RequirementModel | None = None,
    file: str | None = None,
    *,
    fragments: Fragments,
) -> str:
    """Write the model as SysML v2 text (requirements are written after the parts).

    Reserved member names give warnings; names that collide give errors. `file` is the
    name problems are reported with; without it the module name plus `.pyoil`.
    """
    file = file or f"{model.module}.pyoil"
    _Collisions(model, diagnostics, file).find(requirements)
    report_hidden(model, _SPELLING, diagnostics, file)
    placed = placed_definitions(model, fragments, diagnostics, file)
    placed += placed_others(model, fragments, requirements, diagnostics, file)
    blocks = in_file_order(placed)
    package = quote(model.module)
    lines = [f"package {package} {{", *doc_block(model.doc, INDENT)]
    lines.append(f"{INDENT}private import ScalarValues::*;")
    if needs_import(model):
        lines.append(IMPORT_LINE)
    lines += [import_line(i) for i in model.imports]
    for block in blocks:
        lines += ["", *block]
    lines.append("}")
    return "\n".join(lines) + "\n"
