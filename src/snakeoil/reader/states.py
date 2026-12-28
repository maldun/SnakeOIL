# SPDX-License-Identifier: MPL-2.0
"""The state machine part of the structure reader: machines, states, actions, transitions (N-2.1).

REQ-SRD-047 to REQ-SRD-056. Syntax only, nothing is executed. A guard is read with the
constraint expression subset of the requirement reader (OQ-9), its first parameter being the
subject of the machine.
"""

import ast
from collections.abc import Mapping
from typing import Protocol

from snakeoil.model import (
    Expr,
    PartDef,
    StateAction,
    StateDef,
    StateMachineDef,
    TransitionDef,
)
from snakeoil.support.expressions import Expressions, Stop
from snakeoil.support.imports import not_imported
from snakeoil.support.inheritance import Hierarchy
from snakeoil.support.source import (
    decorator_text,
    doc_lines,
    keyword_note,
    source_name,
    written_name,
)


class Host(Protocol):
    """What the state reader needs from the structure reader."""

    def problem(
        self, node: ast.AST, name: str, message: str, kind: str = "error"
    ) -> None: ...

    def check_decorator(
        self, decorator: ast.expr, owner: str, defined: tuple[str, ...]
    ) -> None: ...


def _only_base(node: ast.ClassDef, base: str, keywords: bool = False) -> bool:
    """One base `base`; with `keywords` a class keyword is not looked at."""
    return (
        len(node.bases) == 1
        and isinstance(node.bases[0], ast.Name)
        and node.bases[0].id == base
        and (keywords or not node.keywords)
    )


def _decorator_name(decorator: ast.expr) -> str | None:
    target = decorator.func if isinstance(decorator, ast.Call) else decorator
    return target.id if isinstance(target, ast.Name) else None


def _is_docstring(statement: ast.stmt) -> bool:
    return (
        isinstance(statement, ast.Expr)
        and isinstance(statement.value, ast.Constant)
        and isinstance(statement.value.value, str)
    )


def _loses_nothing(statement: ast.stmt) -> bool:
    """A string (documentation, or warned about as late), `pass` or `...`."""
    return isinstance(statement, ast.Pass) or (
        isinstance(statement, ast.Expr)
        and isinstance(statement.value, ast.Constant)
        and (
            isinstance(statement.value.value, str) or statement.value.value is Ellipsis
        )
    )


def _target(statement: ast.stmt) -> str | None:
    """The name `x = ...`, `x: T = ...` or `x: T` is about, else None."""
    target: ast.expr
    if isinstance(statement, ast.AnnAssign):
        target = statement.target
    elif isinstance(statement, ast.Assign) and len(statement.targets) == 1:
        target = statement.targets[0]
    else:
        return None
    return target.id if isinstance(target, ast.Name) else None


def _bool_annotation(statement: ast.stmt) -> bool:
    """No annotation, or `bool`."""
    if not isinstance(statement, ast.AnnAssign):
        return True
    return (
        isinstance(statement.annotation, ast.Name) and statement.annotation.id == "bool"
    )


def _assigned(statement: ast.stmt, name: str) -> ast.expr | None:
    """The value of `name = value` or `name: T = value`, or None if the statement is another."""
    if (
        isinstance(statement, ast.AnnAssign)
        and isinstance(statement.target, ast.Name)
        and statement.target.id == name
    ):
        return statement.value
    if (
        isinstance(statement, ast.Assign)
        and len(statement.targets) == 1
        and isinstance(statement.targets[0], ast.Name)
        and statement.targets[0].id == name
    ):
        return statement.value
    return None


def _trigger_fault(arguments: ast.arguments) -> str | None:
    """Why the parameters of a trigger lambda are not one plain parameter, or None."""
    if (
        len(arguments.posonlyargs) + len(arguments.args) != 1
        or arguments.vararg
        or arguments.kwarg
        or arguments.kwonlyargs
    ):
        return "the trigger must be a lambda with one parameter"
    if arguments.posonlyargs:
        return "the trigger must take the subject as a plain parameter, not positional-only"
    if arguments.defaults:
        return "the trigger parameter has a default value"
    return None


def _dropped_by_machine(statement: ast.stmt) -> bool:
    """A statement of a machine body that is read nowhere, so it is reported."""
    return not (
        isinstance(statement, ast.ClassDef)  # a state: see states()
        or _loses_nothing(statement)
        or _target(statement) == "subject"  # see subject()
    )


class StateReader:
    """Reads machine classes into state machines of the structure model."""

    def __init__(
        self, host: Host, hierarchy: Hierarchy, named: Mapping[str, PartDef]
    ) -> None:
        """Keep the parts.

        Args:
            host: takes the problems.
            hierarchy: every part the file can reach.
            named: those of them the file can name (REQ-IMP-025).
        """
        self.host = host
        self.hierarchy = hierarchy
        self.named = named

    def machine(self, node: ast.ClassDef) -> StateMachineDef | None:
        """The machine of a class, or None if its header or subject is wrong (reported)."""
        for d in node.decorator_list:
            # the visibility and abstract marks are reported with the classes
            if written_name(d) not in ("abstract", "private", "public"):
                self.host.check_decorator(d, node.name, ())
        if not _only_base(node, "StateMachine"):
            message = f"unsupported: '{node.name}' must derive from StateMachine only{keyword_note(node)}"
            self.host.problem(node, node.name, message)
            return None
        subject = self.subject(node)
        if subject is None:
            return None
        states = self.states(node, subject.name)
        machine = StateMachineDef(
            node.name,
            subject.name,
            states,
            [],
            node.lineno,
            doc_lines(ast.get_docstring(node, clean=False)),
        )
        self.check_initial(node, states)
        self.read_body(node, machine, subject, {s.name for s in states})
        return machine

    def read_body(
        self,
        node: ast.ClassDef,
        machine: StateMachineDef,
        subject: PartDef,
        names: set[str],
    ) -> None:
        """The transitions of a machine; anything else that is dropped is reported."""
        for statement in node.body:
            if isinstance(statement, ast.AsyncFunctionDef):
                self.check_async(statement, ("transition",))
            elif isinstance(statement, ast.FunctionDef):
                found = self.method(statement, subject, names)
                if found is not None:
                    machine.transitions.append(found)
            elif _dropped_by_machine(statement):
                self.lost(statement, f"state machine '{node.name}'", node.name)

    def lost(self, statement: ast.stmt, owner: str, name: str) -> None:
        """A statement that is no part of a machine or state (REQ-SRD-115, 116)."""
        message = f"unsupported statement in the {owner}: '{source_name(statement)}'"
        self.host.problem(statement, name, message)

    def method(
        self, function: ast.FunctionDef, subject: PartDef, states: set[str]
    ) -> TransitionDef | None:
        """A transition of the machine; entry and exit actions belong in a state."""
        names = [_decorator_name(d) for d in function.decorator_list]
        if "on_entry" in names or "on_exit" in names:
            message = f"'{function.name}': entry and exit actions belong in a state"
            self.host.problem(function, function.name, message)
        marked = bool({"on_entry", "on_exit"} & set(names))
        if names.count("transition") > 1:
            message = f"'{function.name}' has more than one @transition"
            self.host.problem(function, function.name, message)
            return None
        if "transition" not in names:
            if not marked:
                self.unmarked(function, ("transition",))
            return None
        self.check_extra(function, ("transition", "staticmethod"))
        return self.transition(function, subject, states)

    def unmarked(
        self,
        function: ast.FunctionDef | ast.AsyncFunctionDef,
        marks: tuple[str, ...],
    ) -> None:
        """A method without the mark of its place would be lost (REQ-SRD-113, 114)."""
        wanted = " or ".join(f"@{m}" for m in marks)
        message = f"the method '{function.name}' is not read: it has no {wanted}"
        for d in function.decorator_list:
            shown = decorator_text(d)
            for mark in marks:
                if shown == f"snakeoil.{mark}":
                    message = (
                        f"the method '{function.name}' is not read: "
                        f"write @{mark}, not @{shown}"
                    )
        self.host.problem(function, function.name, message)

    def check_extra(self, function: ast.FunctionDef, defined: tuple[str, ...]) -> None:
        """Decorators a method's place does not define (REQ-SRD-118)."""
        for d in function.decorator_list:
            # entry and exit actions in a machine have their own error (REQ-SRD-058)
            if written_name(d) not in ("on_entry", "on_exit"):
                self.host.check_decorator(d, function.name, defined)

    def subject(self, node: ast.ClassDef) -> PartDef | None:
        declared = [s for s in node.body if _target(s) == "subject"]
        values = [v for s in node.body if (v := _assigned(s, "subject")) is not None]
        if not values:
            self.host.problem(
                node,
                node.name,
                f"state machine '{node.name}' has no subject: write subject = Part",
            )
            return None
        if len(declared) > 1:  # the first one is used, the rest is reported
            self.host.problem(
                node, node.name, f"state machine '{node.name}' has several subjects"
            )
        return self.named_part(node, values[0])

    def named_part(self, node: ast.ClassDef, value: ast.expr) -> PartDef | None:
        """The part that is the subject of a machine, or None after an error."""
        name = value.id if isinstance(value, ast.Name) else ""
        if name in self.named:
            return self.named[name]
        if name in self.hierarchy.parts:
            self.host.problem(value, name, not_imported(name))
            return None
        what = name or "an expression"
        message = f"the subject of '{node.name}' is {what}, not a part of the model"
        self.host.problem(node, node.name, message)
        return None

    def states(self, node: ast.ClassDef, subject: str) -> list[StateDef]:
        states: list[StateDef] = []
        for statement in node.body:
            if isinstance(statement, ast.ClassDef):
                self.read_state(statement, node.name, states, subject)
        return states

    def read_state(
        self,
        statement: ast.ClassDef,
        machine: str,
        states: list[StateDef],
        subject: str,
    ) -> None:
        """A class of a machine body: a state, or a problem."""
        bases_only_state = _only_base(statement, "State", keywords=True)
        if not bases_only_state or statement.keywords:
            message = f"unsupported: '{statement.name}' in the state machine '{machine}' must derive from State only{keyword_note(statement)}"
            self.host.problem(statement, statement.name, message)
            if bases_only_state:  # the state itself is still read (one error)
                states.append(self.state(statement, subject))
        elif any(s.name == statement.name for s in states):
            message = f"the state '{statement.name}' is defined twice in '{machine}'"
            self.host.problem(statement, statement.name, message)
        else:
            states.append(self.state(statement, subject))

    def state(self, node: ast.ClassDef, subject: str) -> StateDef:
        initial = False
        seen = False
        actions: list[StateAction] = []
        for d in node.decorator_list:
            self.host.check_decorator(d, node.name, ())
        for statement in node.body:
            value = _assigned(statement, "initial")
            if isinstance(value, ast.Constant) and isinstance(value.value, bool):
                self.check_initial_flag(node, statement, seen)
                seen = True
                initial = initial or value.value
            else:
                self.state_statement(node, statement, actions, subject)
        return StateDef(
            node.name,
            initial,
            actions,
            node.lineno,
            doc_lines(ast.get_docstring(node, clean=False)),
        )

    def state_statement(
        self,
        node: ast.ClassDef,
        statement: ast.stmt,
        actions: list[StateAction],
        subject: str,
    ) -> None:
        """A statement of a state body other than `initial = ...`."""
        if isinstance(statement, ast.AsyncFunctionDef):
            self.check_async(statement, ("on_entry", "on_exit"))
        elif isinstance(statement, ast.FunctionDef):
            self.action(node, statement, actions, subject)
        elif isinstance(statement, ast.ClassDef):
            message = f"unsupported: the state '{node.name}' holds the class '{statement.name}'"
            self.host.problem(statement, statement.name, message)
        elif not _loses_nothing(statement):
            self.lost(statement, f"state '{node.name}'", node.name)

    def check_initial_flag(
        self, node: ast.ClassDef, statement: ast.stmt, seen: bool
    ) -> None:
        """`initial = True`: once per state, and annotated bool at most."""
        if seen:
            message = f"'initial' is set more than once in the state '{node.name}'"
            self.host.problem(statement, node.name, message)
        elif not _bool_annotation(statement):
            message = f"'initial' in the state '{node.name}' may only be annotated bool"
            self.host.problem(statement, node.name, message)

    def action(
        self,
        state: ast.ClassDef,
        function: ast.FunctionDef,
        actions: list[StateAction],
        subject: str,
    ) -> None:
        """Read the entry or exit action of a method; a second one of a kind is an error."""
        kinds = {_decorator_name(d) for d in function.decorator_list}
        if not kinds & {"on_entry", "on_exit"}:
            self.unmarked(function, ("on_entry", "on_exit"))
            return
        for d in function.decorator_list:
            self.check_action_decorator(d, function.name)
        self.check_signature(function, state.name, subject)
        for kind in ("entry", "exit"):
            if f"on_{kind}" not in kinds:
                continue
            if any(a.kind == kind for a in actions):
                message = f"state '{state.name}' has more than one {kind} action"
                self.host.problem(function, function.name, message)
                continue
            body = "; ".join(
                ast.unparse(s) for s in function.body if not _is_docstring(s)
            )
            actions.append(StateAction(function.name, kind, body, function.lineno))

    def check_action_decorator(self, d: ast.expr, name: str) -> None:
        """A decorator of an entry or exit action: known, and without arguments."""
        self.host.check_decorator(d, name, ("on_entry", "on_exit", "staticmethod"))
        if (
            _decorator_name(d) in ("on_entry", "on_exit")
            and isinstance(d, ast.Call)
            and (d.args or d.keywords)
        ):
            message = f"'@{_decorator_name(d)}' takes no arguments ('{name}')"
            self.host.problem(d, name, message)

    def single_parameter(self, function: ast.FunctionDef, owner: str) -> bool:
        """The action takes one plain parameter; False after reporting why not."""
        a = function.args
        others = a.vararg or a.kwarg or a.kwonlyargs or a.defaults
        if len(a.posonlyargs) == 1 and not (a.args or others):
            message = f"the action '{function.name}' must take the subject as a plain parameter, not positional-only"
        elif len(a.args) != 1 or others or a.posonlyargs:
            message = f"the action '{function.name}' of '{owner}' needs exactly one parameter (the subject), without a default"
        else:
            return True
        self.host.problem(function, function.name, message)
        return False

    def check_signature(
        self, function: ast.FunctionDef, owner: str, subject: str
    ) -> None:
        """An entry or exit action takes the subject (annotated or not) and returns None."""
        a = function.args
        if not self.single_parameter(function, owner):
            return
        annotation = a.args[0].annotation
        if annotation is not None and not (
            isinstance(annotation, ast.Name) and annotation.id == subject
        ):
            message = f"the parameter of the action '{function.name}' must be annotated '{subject}' (the subject)"
            self.host.problem(a.args[0], function.name, message)
        returns = function.returns
        if returns is not None and not (
            isinstance(returns, ast.Constant) and returns.value is None
        ):
            message = f"the action '{function.name}' must return None"
            self.host.problem(function, function.name, message)

    def check_async(
        self, function: ast.AsyncFunctionDef, marks: tuple[str, ...]
    ) -> None:
        """An async method is never read: one error, whatever it is marked with."""
        names = {_decorator_name(d) for d in function.decorator_list}
        if names & {"on_entry", "on_exit", "transition"}:
            message = f"'{function.name}' must not be async: it is not read"
            self.host.problem(function, function.name, message)
        else:
            self.unmarked(function, marks)

    def check_initial(self, node: ast.ClassDef, states: list[StateDef]) -> None:
        initial = [s.name for s in states if s.initial]
        if len(initial) == 1:
            return
        if not initial:
            message = f"state machine '{node.name}' has no initial state: write initial = True in one state"
        else:
            message = f"state machine '{node.name}' has several initial states: {', '.join(initial)}"
        self.host.problem(node, node.name, message)

    def transition(
        self, function: ast.FunctionDef, subject: PartDef, states: set[str]
    ) -> TransitionDef | None:
        decorator = next(
            d for d in function.decorator_list if _decorator_name(d) == "transition"
        )
        ends = self.ends(function, decorator)
        if ends is None:
            return None
        for end in ends:
            if end not in states:
                message = (
                    f"transition '{function.name}': '{end}' is no state of the machine"
                )
                self.host.problem(function, function.name, message)
                return None
        try:
            guard = self.guard(function, subject)
            trigger = self.trigger(function, decorator, subject)
        except Stop as stop:
            message = f"transition '{function.name}': {stop.message} ({stop.name})"
            self.host.problem(function, function.name, message)
            return None
        return TransitionDef(
            function.name, ends[0], ends[1], guard, trigger, function.lineno
        )

    def ends(
        self, function: ast.FunctionDef, decorator: ast.expr
    ) -> tuple[str, str] | None:
        if (
            isinstance(decorator, ast.Call)
            and len(decorator.args) == 2
            and all(isinstance(a, ast.Name) for a in decorator.args)
            and all(k.arg == "trigger" for k in decorator.keywords)
            and len(decorator.keywords) <= 1
        ):
            first, second = decorator.args
            assert isinstance(first, ast.Name) and isinstance(second, ast.Name)
            return first.id, second.id
        message = (
            f"transition '{function.name}' needs the form @transition(Source, Target)"
        )
        self.host.problem(function, function.name, message)
        return None

    def guard(self, function: ast.FunctionDef, subject: PartDef) -> Expr:
        arguments = function.args
        if (
            len(arguments.posonlyargs) + len(arguments.args) != 1
            or arguments.vararg
            or arguments.kwarg
            or arguments.kwonlyargs
        ):
            raise Stop(
                function, function.name, "exactly one parameter (the subject) is needed"
            )
        if arguments.posonlyargs:
            raise Stop(
                function,
                function.name,
                "the guard must take the subject as a plain parameter, not positional-only",
            )
        body = [s for s in function.body if not _is_docstring(s)]
        if (
            len(body) != 1
            or not isinstance(body[0], ast.Return)
            or body[0].value is None
        ):
            raise Stop(
                function,
                function.name,
                "unsupported statement in a guard: only one return is allowed",
            )
        self.check_function_form(function, subject, "guard")
        parameter = arguments.args[0].arg
        return Expressions(parameter, subject, self.hierarchy).tree(body[0].value)

    def check_function_form(
        self, function: ast.FunctionDef, subject: PartDef, what: str
    ) -> None:
        """A guard has no default, takes the subject and returns bool (or no annotation)."""
        arguments = function.args
        if arguments.defaults:
            raise Stop(
                function, function.name, f"the {what} parameter has a default value"
            )
        annotation = arguments.args[0].annotation
        if annotation is not None and not (
            isinstance(annotation, ast.Name) and annotation.id == subject.name
        ):
            raise Stop(
                arguments.args[0],
                function.name,
                f"the {what} parameter must be annotated '{subject.name}' (the subject)",
            )
        returns = function.returns
        if returns is not None and not (
            isinstance(returns, ast.Name) and returns.id == "bool"
        ):
            raise Stop(function, function.name, f"the {what} must return bool")

    def trigger(
        self, function: ast.FunctionDef, decorator: ast.expr, subject: PartDef
    ) -> Expr | None:
        assert isinstance(decorator, ast.Call)
        for keyword in decorator.keywords:
            lam = keyword.value
            if isinstance(lam, ast.Constant) and lam.value is None:
                return None  # the default of the library: no trigger
            if not isinstance(lam, ast.Lambda):
                one = "the trigger must be a lambda with one parameter"
                raise Stop(function, function.name, one)
            if message := _trigger_fault(lam.args):
                raise Stop(function, function.name, message)
            return Expressions(lam.args.args[0].arg, subject, self.hierarchy).tree(
                lam.body
            )
        return None
