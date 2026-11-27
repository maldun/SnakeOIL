# SPDX-License-Identifier: LGPL-3.0-or-later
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
)
from snakeoil.reader.source import source_name


class Host(Protocol):
    """What the action reader needs from the structure reader."""

    def problem(
        self, node: ast.AST, name: str, message: str, kind: str = "error"
    ) -> None: ...

    def type_name(self, annotation: ast.expr | None, context: str) -> str | None: ...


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


class ActionReader:
    """Reads action classes into the action elements of the structure model."""

    def __init__(self, host: Host, action_names: set[str]) -> None:
        self.host = host
        self.action_names = action_names

    def definition(self, node: ast.ClassDef) -> ActionDef:
        return ActionDef(node.name, node.lineno, self.members(node))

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
            )
            self.host.problem(node, node.name, message)
            return None
        return NestedAction(node.name, node.lineno, self.members(node))

    def parameter(self, statement: ast.AnnAssign, name: str) -> ActionParam | None:
        annotation = statement.annotation
        if isinstance(annotation, ast.Name) and annotation.id in ("In", "Out"):
            return ActionParam(name, annotation.id.lower(), None, statement.lineno)
        if (
            isinstance(annotation, ast.Subscript)
            and isinstance(annotation.value, ast.Name)
            and annotation.value.id == "Param"
            and isinstance(annotation.slice, ast.Tuple)
            and len(annotation.slice.elts) == 2
        ):
            direction, kind = annotation.slice.elts
            if isinstance(direction, ast.Name) and direction.id in ("In", "Out"):
                type_name = self.host.type_name(kind, name)
                if type_name is not None:
                    return ActionParam(
                        name, direction.id.lower(), type_name, statement.lineno
                    )
                return None
        self.host.problem(
            statement, name, f"unsupported annotation for the parameter '{name}'"
        )
        return None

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
        ends = [self.flow_end(statement, name, arg, before) for arg in call.args]
        if ends[0] is None or ends[1] is None:
            return None
        return ActionFlow(name, (ends[0], ends[1]), statement.lineno)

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
                f"'{action}' is no nested action before the flow '{flow}'",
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
