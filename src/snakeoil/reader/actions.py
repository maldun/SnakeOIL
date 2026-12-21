# SPDX-License-Identifier: MPL-2.0
"""The action part of the structure reader: action classes, parameters, flows, usages (N-2.1).

REQ-SRD-029 to REQ-SRD-033 and REQ-SRD-038 to REQ-SRD-041. Syntax only, nothing is executed.
"""

import ast
from typing import Protocol

from snakeoil.model import (
    ActionDef,
    ActionFlow,
    ActionMember,
    ActionParam,
    ActionUsage,
    NestedAction,
    Perform,
    PerformBinding,
)
from snakeoil.support.source import doc_lines, keyword_note, source_name


class Host(Protocol):
    """What the action reader needs from the structure reader."""

    def problem(
        self, node: ast.AST, name: str, message: str, kind: str = "error"
    ) -> None: ...

    def type_name(self, annotation: ast.expr | None, context: str) -> str | None: ...

    def check_decorator(
        self, decorator: ast.expr, owner: str, defined: tuple[str, ...]
    ) -> None: ...


def only_action_base(node: ast.ClassDef) -> bool:
    """True if `Action` is the only base and the class header has no keyword."""
    return (
        len(node.bases) == 1
        and isinstance(node.bases[0], ast.Name)
        and node.bases[0].id == "Action"
        and not node.keywords
    )


def has_action_base(node: ast.ClassDef) -> bool:
    return any(isinstance(b, ast.Name) and b.id == "Action" for b in node.bases)


def _skippable(statement: ast.stmt) -> bool:
    if isinstance(statement, ast.Pass):
        return True
    if not (
        isinstance(statement, ast.Expr) and isinstance(statement.value, ast.Constant)
    ):
        return False
    return isinstance(statement.value.value, str) or statement.value.value is Ellipsis


def _call_of(node: ast.expr, name: str) -> ast.Call | None:
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        return node if node.func.id == name else None
    return None


def _param_shape(annotation: ast.expr) -> tuple[str, ast.expr] | None:
    """`Param[In, T]` or `Param[Out, T]` as (`in` or `out`, T); None for any other form."""
    if not (
        isinstance(annotation, ast.Subscript)
        and isinstance(annotation.value, ast.Name)
        and annotation.value.id == "Param"
        and isinstance(annotation.slice, ast.Tuple)
        and len(annotation.slice.elts) == 2
    ):
        return None
    direction, kind = annotation.slice.elts
    if isinstance(direction, ast.Name) and direction.id in ("In", "Out"):
        return direction.id.lower(), kind
    return None


class ActionReader:
    """Reads action classes into the action elements of the structure model."""

    def __init__(self, host: Host, action_names: set[str]) -> None:
        self.host = host
        self.action_names = action_names
        self.part_names: set[str] = set()
        self.definitions: dict[str, ActionDef] = {}
        self.usages: dict[str, str] = {}  # usage name -> action definition name
        self.port_features: dict[str, set[str]] = {}  # port definition -> features

    @staticmethod
    def documentation(node: ast.ClassDef) -> list[str]:
        return doc_lines(ast.get_docstring(node, clean=False))

    def definition(self, node: ast.ClassDef) -> ActionDef:
        definition = ActionDef(
            node.name, node.lineno, self.members(node), self.documentation(node)
        )
        self.definitions[node.name] = definition
        return definition

    def is_usage_statement(self, statement: ast.Assign) -> bool:
        """True if the assignment calls an action class, whether or not it is well formed."""
        call = statement.value
        return (
            isinstance(call, ast.Call)
            and isinstance(call.func, ast.Name)
            and call.func.id in self.action_names
        )

    def usage(self, statement: ast.Assign) -> ActionUsage | None:
        """`x = X()` with X an action class; None if the statement is no usage."""
        call = statement.value
        if not (isinstance(call, ast.Call) and isinstance(call.func, ast.Name)):
            return None
        if call.func.id not in self.action_names:
            return None
        target = statement.targets[0]
        if len(statement.targets) != 1 or not isinstance(target, ast.Name):
            self.host.problem(
                statement, call.func.id, "assign an action usage to one name"
            )
            return None
        if call.args or call.keywords:
            message = f"the action usage '{target.id}' takes no arguments"
            self.host.problem(statement, target.id, message)
            return None
        return ActionUsage(target.id, call.func.id, statement.lineno)

    def members(self, node: ast.ClassDef) -> list[ActionMember]:
        members: list[ActionMember] = []
        for statement in node.body:
            member = self.member(statement, node, members)
            if member is not None:
                members.append(member)
        return members

    def member(
        self, statement: ast.stmt, owner: ast.ClassDef, before: list[ActionMember]
    ) -> ActionMember | None:
        if isinstance(statement, ast.ClassDef):
            return self.nested(statement)
        if isinstance(statement, ast.AnnAssign) and isinstance(
            statement.target, ast.Name
        ):
            return self.parameter(statement, statement.target.id)
        if isinstance(statement, ast.Assign):
            return self.flow(statement, before)
        if _skippable(statement):
            return None
        message = f"unsupported construct in action '{owner.name}': {type(statement).__name__}"
        self.host.problem(statement, source_name(statement), message)
        return None

    def nested(self, node: ast.ClassDef) -> NestedAction | None:
        if not only_action_base(node):
            message = (
                f"unsupported: nested class '{node.name}' must derive from Action only"
                f"{keyword_note(node)}"
            )
            self.host.problem(node, node.name, message)
            return None
        for d in node.decorator_list:
            self.host.check_decorator(d, node.name, ())
        return NestedAction(
            node.name, node.lineno, self.members(node), self.documentation(node)
        )

    def parameter(self, statement: ast.AnnAssign, name: str) -> ActionParam | None:
        if statement.value is not None:
            self.host.problem(statement, name, f"unsupported default value of '{name}'")
            return None
        annotation = statement.annotation
        if isinstance(annotation, ast.Name) and annotation.id in ("In", "Out"):
            return ActionParam(name, annotation.id.lower(), None, statement.lineno)
        shape = _param_shape(annotation)
        if shape is None:
            self.host.problem(
                statement, name, f"unsupported annotation for the parameter '{name}'"
            )
            return None
        direction, kind = shape
        if isinstance(kind, ast.Name) and kind.id in self.part_names:
            message = f"'{kind.id}' is a part, not an attribute definition or unit type"
            self.host.problem(kind, kind.id, message)
            return None
        type_name = self.host.type_name(kind, name)
        if type_name is None:
            return None
        return ActionParam(name, direction, type_name, statement.lineno)

    def flow(
        self, statement: ast.Assign, before: list[ActionMember]
    ) -> ActionFlow | None:
        target = statement.targets[0]
        name = target.id if isinstance(target, ast.Name) else "flow"
        call = _call_of(statement.value, "flow")
        if call is None:
            message = f"member '{name}' of an action must be flow(...)"
            self.host.problem(statement, name, message)
            return None
        if len(statement.targets) != 1 or len(call.args) != 2 or call.keywords:
            self.host.problem(
                statement, name, f"flow '{name}' needs two parameter ends"
            )
            return None
        first = self.flow_end(statement, name, call.args[0], before)
        if first is None:
            return None
        second = self.flow_end(statement, name, call.args[1], before)
        if second is None:
            return None
        return ActionFlow(name, (first, second), statement.lineno)

    def flow_end(
        self,
        statement: ast.Assign,
        flow: str,
        arg: ast.expr,
        before: list[ActionMember],
    ) -> tuple[str, str] | None:
        """(nested action, parameter) of `A.p`; None after reporting an error."""
        if not (isinstance(arg, ast.Attribute) and isinstance(arg.value, ast.Name)):
            message = f"an end of the flow '{flow}' must be Action.parameter of a direct nested action"
            self.host.problem(statement, flow, message)
            return None
        action, parameter = arg.value.id, arg.attr
        nested = [m for m in before if isinstance(m, NestedAction) and m.name == action]
        if not nested:
            self.host.problem(
                statement,
                action,
                f"'{action}' is no nested action before the flow '{flow}' (define it first, as Python needs)",
            )
            return None
        if any(
            isinstance(m, ActionParam) and m.name == parameter
            for m in nested[0].members
        ):
            return action, parameter
        self.host.problem(
            statement, parameter, f"'{action}' has no parameter '{parameter}'"
        )
        return None

    # Performs (REQ-SRD-034 to REQ-SRD-037)

    def resolve(
        self, statement: ast.stmt, arg: ast.expr, what: str
    ) -> tuple[str, str, ActionDef] | None:
        """(usage, member name, definition) of `u.member`; None after an error."""
        if not (isinstance(arg, ast.Attribute) and isinstance(arg.value, ast.Name)):
            self.host.problem(
                statement, what, f"{what} needs an argument of the form usage.name"
            )
            return None
        usage, member = arg.value.id, arg.attr
        if usage not in self.usages:
            self.host.problem(
                statement, usage, f"'{usage}' is no action usage of the model"
            )
            return None
        return usage, member, self.definitions[self.usages[usage]]

    def perform(self, statement: ast.Expr, ports: dict[str, str]) -> Perform | None:
        """`perform(u.A, p=port.f)` in a part; `ports` maps the part's ports to their definitions."""
        call = statement.value
        assert isinstance(call, ast.Call)
        if len(call.args) != 1 or any(k.arg is None for k in call.keywords):
            self.host.problem(
                statement,
                "perform",
                "perform needs one action, usage.Action, and keyword bindings",
            )
            return None
        names = [k.arg for k in call.keywords]
        repeated = [n for n in names if names.count(n) > 1]
        if repeated:
            message = f"the binding '{repeated[0]}' is given twice"
            self.host.problem(statement, str(repeated[0]), message)
            return None
        found = self.resolve(statement, call.args[0], "perform")
        if found is None:
            return None
        usage, name, definition = found
        nested = [
            m
            for m in definition.members
            if isinstance(m, NestedAction) and m.name == name
        ]
        if not nested:
            self.host.problem(
                statement, name, f"'{usage}' has no nested action '{name}'"
            )
            return None
        bindings = [self.binding(statement, k, nested[0], ports) for k in call.keywords]
        if any(b is None for b in bindings):
            return None
        return Perform(usage, name, [b for b in bindings if b], statement.lineno)

    def binding(
        self,
        statement: ast.Expr,
        keyword: ast.keyword,
        action: NestedAction,
        ports: dict[str, str],
    ) -> PerformBinding | None:
        name = keyword.arg or ""
        params = [
            m for m in action.members if isinstance(m, ActionParam) and m.name == name
        ]
        if not params:
            self.host.problem(
                statement, name, f"'{action.name}' has no parameter '{name}'"
            )
            return None
        value = keyword.value
        if (
            isinstance(value, ast.Attribute)
            and isinstance(value.value, ast.Name)
            and value.value.id in ports
            and value.attr in self.port_features.get(ports[value.value.id], set())
        ):
            return PerformBinding(name, params[0].direction, value.value.id, value.attr)
        message = f"the value of '{name}' must be a port of this part with one of its features"
        self.host.problem(statement, name, message)
        return None

    def interface_perform(
        self, statement: ast.Assign, keyword: ast.keyword
    ) -> tuple[str, str] | None:
        """`perform=u.f` of a connect call: (usage, flow); None after an error."""
        found = self.resolve(statement, keyword.value, "perform")
        if found is None:
            return None
        usage, name, definition = found
        if any(
            isinstance(m, ActionFlow) and m.name == name for m in definition.members
        ):
            return usage, name
        self.host.problem(statement, name, f"'{usage}' has no flow '{name}'")
        return None
