# SPDX-License-Identifier: MPL-2.0
"""The state machine part of the structure writer (N-3.1, REQ-SWR-030 to REQ-SWR-034).

A state definition with a reference to its subject, the entry transition, states with
entry and exit actions, and transitions with one condition.
"""

from snakeoil.model import (
    BoolOp,
    Expr,
    StateAction,
    StateDef,
    StateMachineDef,
    TransitionDef,
)
from snakeoil.writer.actions import action_usage_name
from snakeoil.writer.names import quote
from snakeoil.writer.packages import doc_block
from snakeoil.writer.requirements import render

INDENT = "    "


def subject_name(machine: StateMachineDef) -> str:
    """The reference to the subject: the camel-cased class name, `snakeGame` (A-16)."""
    return action_usage_name(machine.subject)


def _name(name: str) -> str:
    return quote(action_usage_name(name))


def _comment(action: StateAction) -> str:
    body = " ".join(action.body.split())
    return f" // {body}" if body else ""


def _action(action: StateAction, pad: str) -> str:
    return f"{pad}{action.kind} action {_name(action.name)};{_comment(action)}"


def _state(state: StateDef, pad: str) -> list[str]:
    if not state.actions and not state.doc:
        return [f"{pad}state {_name(state.name)};"]
    inner = [
        *doc_block(state.doc, pad + INDENT),
        *(_action(a, pad + INDENT) for a in state.actions),
    ]
    return [f"{pad}state {_name(state.name)} {{", *inner, f"{pad}}}"]


def _operands(expression: Expr) -> list[Expr]:
    if isinstance(expression, BoolOp) and expression.op == "and":
        return expression.operands
    return [expression]


def condition(transition: TransitionDef, parameter: str) -> str | None:
    """The trigger and the guard as one condition, joined with `and` (REQ-BEH-005)."""
    operands = [
        o
        for part in (transition.trigger, transition.guard)
        if part is not None
        for o in _operands(part)
    ]
    if not operands:
        return None
    combined = operands[0] if len(operands) == 1 else BoolOp("and", operands)
    return render(combined, parameter)


def _transition(transition: TransitionDef, parameter: str, pad: str) -> str:
    text = f"{pad}transition {quote(transition.name)} first {_name(transition.source)}"
    when = condition(transition, parameter)
    if when is not None:
        text += f" if {when}"
    return f"{text} then {_name(transition.target)};"


def state_machine_block(machine: StateMachineDef) -> list[str]:
    """The state definition of a machine, one step deeper than the package."""
    pad = INDENT * 2
    reference = subject_name(machine)
    lines = [
        f"{INDENT}state def {quote(machine.name)} {{",
        *doc_block(machine.doc, pad),
        f"{pad}ref {quote(reference)} : {quote(machine.subject)};",
    ]
    initial = next((s for s in machine.states if s.initial), None)
    if initial is not None:
        lines.append(f"{pad}entry; then {_name(initial.name)};")
    members: list[StateDef | TransitionDef] = [*machine.states, *machine.transitions]
    for member in sorted(members, key=lambda m: m.line):
        if isinstance(member, TransitionDef):
            lines.append(_transition(member, reference, pad))
        else:
            lines += _state(member, pad)
    lines.append(f"{INDENT}}}")
    return lines
