# SPDX-License-Identifier: MPL-2.0
"""Prototype PROOF: read a state machine from a .pyoil file and prove rules about it with z3.

Throwaway, see README.md. Shares no code with src/. Needs the program `z3` on the PATH.
Run: python3 prove.py MODEL.pyoil
"""

import ast
import copy
import re
import subprocess
import sys
from collections.abc import Callable
from dataclasses import dataclass, field

Env = dict[str, str]  # name of an attribute or parameter -> SMT term
OPS = {ast.Eq: "=", ast.Is: "=", ast.Lt: "<", ast.LtE: "<=", ast.Gt: ">", ast.GtE: ">="}
MATH = {ast.Add: "+", ast.Sub: "-", ast.Mult: "*"}


class ModelError(Exception):
    def __init__(self, node: ast.AST, text: str) -> None:
        super().__init__(f"line {getattr(node, 'lineno', 0)}: {text}")


@dataclass
class Transition:
    name: str
    event: str | None  # None: a timer
    limit: ast.expr | None
    source: str
    target: str
    params: list[str]
    needs: list[ast.expr]  # asserts about what the step is given: else it does not happen
    body: list[ast.stmt]


@dataclass
class Rule:
    id: str
    text: str
    kind: str  # always, at, leads_to
    step: str  # only for `at`
    parts: list[ast.expr]


@dataclass
class Model:
    enums: dict[str, list[str]] = field(default_factory=dict)
    attributes: dict[str, tuple[str, ast.expr]] = field(default_factory=dict)
    states: list[str] = field(default_factory=list)
    initial: str = ""
    transitions: list[Transition] = field(default_factory=list)
    ignored: set[tuple[str, str]] = field(default_factory=set)  # (state, event) where the model says: nothing happens
    rules: list[Rule] = field(default_factory=list)
    runs: list[ast.FunctionDef] = field(default_factory=list)


def last(node: ast.expr) -> str:
    """`Part` for `so.Part` and for `Part`."""
    if isinstance(node, ast.Attribute):
        return node.attr
    if isinstance(node, ast.Name):
        return node.id
    raise ModelError(node, "a name is needed")


# --- reading -------------------------------------------------------------------------------
def read(source: str) -> Model:
    model = Model()
    tree = without_aliases(ast.parse(source))
    classes: Classes = {}
    shared = {f.name: f for f in tree.body if isinstance(f, ast.FunctionDef) and not f.decorator_list and returned(f)}
    for node in tree.body:
        if isinstance(node, ast.FunctionDef | ast.ClassDef) and node.decorator_list:
            new = with_next_state(read_rule(node, shared, classes), model)
            if {x.id.split(":")[0] for x in new} & {x.id.split(":")[0] for x in model.rules}:
                raise ModelError(node, f"the id {new[0].id.split(':')[0]} is used more than once")
            model.rules += new
            if isinstance(node, ast.ClassDef):
                classes[node.name] = node
        elif isinstance(node, ast.FunctionDef):
            if node.name not in shared:
                model.runs.append(node)
        elif isinstance(node, ast.ClassDef) and (not node.bases or last(node.bases[0]) not in READERS):
            raise ModelError(node, f"class '{node.name}' needs a base (Part, StateMachine, Enum) or @so.requirement(...)")
        elif isinstance(node, ast.ClassDef):
            READERS[last(node.bases[0])](node, model)
        elif not isinstance(node, ast.Import | ast.ImportFrom | ast.Expr):
            raise ModelError(node, "not supported")
    check_rules(model)
    return model


def check_rules(model: Model) -> None:
    """A rule that would be left out or replaced in silence is an error."""
    steps = {t.name for t in model.transitions}
    for r in model.rules:
        if r.kind == "at" and r.step not in steps:
            raise ModelError(r.parts[0], f"{r.id}: there is no step '{r.step}', only {', '.join(sorted(steps))}")


def returned(function: ast.FunctionDef) -> ast.expr | None:
    """What a function gives back if it does nothing else: such a function can be shared by rules."""
    body = function.body[1:] if ast.get_docstring(function) else function.body
    return body[0].value if len(body) == 1 and isinstance(body[0], ast.Return) else None


class Inline(ast.NodeTransformer):
    """Put the text of a shared function in the place of its call."""

    def __init__(self, shared: dict[str, ast.FunctionDef], open_: tuple[str, ...] = ()) -> None:
        self.shared, self.open = shared, open_

    def visit_Call(self, node: ast.Call) -> ast.expr:
        self.generic_visit(node)
        if not isinstance(node.func, ast.Name) or node.func.id not in self.shared:
            return node
        function = self.shared[node.func.id]
        names = [a.arg for a in function.args.args]
        given = dict(zip(names, node.args, strict=False)) | {k.arg: k.value for k in node.keywords}
        if function.name in self.open:
            raise ModelError(node, f"'{function.name}' calls itself")
        if len(node.args) > len(names) or set(given) != set(names) or len(names) != len(node.args) + len(node.keywords):
            raise ModelError(node, f"'{function.name}' needs exactly: {', '.join(names)}")
        body = Fill(given).visit(copy.deepcopy(returned(function)))
        return Inline(self.shared, (*self.open, function.name)).visit(body)


class Fill(ast.NodeTransformer):
    def __init__(self, given: dict[str, ast.expr]) -> None:
        self.given = given

    def visit_Name(self, node: ast.Name) -> ast.expr:
        return copy.deepcopy(self.given.get(node.id, node))


def without_aliases(tree: ast.Module) -> ast.Module:
    """`from snakeoil import always as T`: write `always` again wherever T stands."""
    names: dict[str, ast.expr] = {}
    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and node.module == "snakeoil":
            names |= {a.asname: ast.Name(a.name, ast.Load()) for a in node.names if a.asname}
    for node in ast.walk(tree):
        bound = node.name if isinstance(node, ast.ClassDef | ast.FunctionDef) else node.arg if isinstance(node, ast.arg) else None
        bound = node.id if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store) else bound
        if bound in names:
            raise ModelError(node, f"'{bound}' is already the short name of '{last(names[bound])}'")
    return Renamed(names).visit(tree)


class Renamed(ast.NodeTransformer):
    def __init__(self, names: dict[str, ast.expr]) -> None:
        self.names = names

    def visit_Name(self, node: ast.Name) -> ast.expr:
        return ast.copy_location(copy.deepcopy(self.names.get(node.id, node)), node)


Classes = dict[str, ast.ClassDef]  # the requirements written as classes so far


def line_of_classes(node: ast.ClassDef, classes: Classes) -> list[ast.ClassDef]:
    """The class and the requirements it is a version of, the nearest first."""
    if not node.bases or [last(b) for b in node.bases] == ["Requirement"]:
        return [node]
    if len(node.bases) > 1 or last(node.bases[0]) not in classes:
        raise ModelError(node, f"requirement '{node.name}' can only be a version of one other requirement above it")
    return [node, *line_of_classes(classes[last(node.bases[0])], classes)]


def own_values(line: list[ast.ClassDef]) -> dict[str, ast.expr]:
    """`longest = seconds(60)` of a requirement; the nearest class wins."""
    values: dict[str, ast.expr] = {}
    for node in reversed(line):
        for s in node.body:
            target = s.targets[0] if isinstance(s, ast.Assign) else s.target if isinstance(s, ast.AnnAssign) else None
            if target is not None and s.value is not None and last(target) not in ("subject", "constraint"):
                values[last(target)] = Fill(values).visit(copy.deepcopy(s.value))
    return values


class FillSelf(ast.NodeTransformer):
    """Put the requirement's own values in the place of `self.name`."""

    def __init__(self, me: str, values: dict[str, ast.expr]) -> None:
        self.me, self.values = me, values

    def visit_Attribute(self, node: ast.Attribute) -> ast.expr:
        if isinstance(node.value, ast.Name) and node.value.id == self.me:
            if node.attr not in self.values:
                raise ModelError(node, f"the requirement has no '{node.attr}' of its own, only: {', '.join(self.values) or 'nothing'}")
            return copy.deepcopy(self.values[node.attr])
        self.generic_visit(node)
        return node


def condition(node: ast.ClassDef | ast.FunctionDef, classes: Classes) -> list[ast.expr]:
    """The condition of a rule: a function, or a class with a `constraint`."""
    if isinstance(node, ast.FunctionDef):
        return body_of(node, 1)
    line = line_of_classes(node, classes)
    for one in line:
        found = [s for s in one.body if isinstance(s, ast.FunctionDef)]
        found += [s.value for s in one.body if isinstance(s, ast.Assign) and isinstance(s.value, ast.Lambda)]
        if len(found) > 1 or any(isinstance(f, ast.FunctionDef) and f.name != "constraint" for f in found):
            raise ModelError(found[-1], "a requirement has one `constraint` and no other function")
        if found:
            break
    else:
        raise ModelError(node, "the requirement has no `constraint`")
    rule = found[0]
    if isinstance(rule, ast.Lambda) or [last(d) for d in rule.decorator_list] == ["staticmethod"]:
        return body_of(rule, 1)
    if rule.decorator_list:
        raise ModelError(rule, "`constraint` takes no other decorator than @staticmethod")
    me = FillSelf(rule.args.args[0].arg if rule.args.args else "", own_values(line))
    return [me.visit(copy.deepcopy(x)) for x in body_of(rule, 2)]


def body_of(rule: ast.FunctionDef | ast.Lambda, size: int) -> list[ast.expr]:
    """The conditions of a rule: one from `return always(...)`, or one from every `assert`."""
    if len(rule.args.args) != size:
        raise ModelError(rule, "write `def constraint(self, u: Usage)`" if size == 2 else "a rule takes one thing: the machine")
    if isinstance(rule, ast.Lambda):
        return [rule.body]
    body = rule.body[1:] if ast.get_docstring(rule) else rule.body
    values: dict[str, ast.expr] = {}
    while body and isinstance(body[0], ast.Assign | ast.AnnAssign):
        target = body[0].targets[0] if isinstance(body[0], ast.Assign) else body[0].target
        if not isinstance(target, ast.Name) or body[0].value is None or target.id in values:
            raise ModelError(body[0], "a rule can name a value once: `name = value`")
        values[target.id] = Fill(values).visit(copy.deepcopy(body[0].value))
        body = body[1:]
    if len(body) == 1 and isinstance(body[0], ast.Return) and body[0].value:
        return [Fill(values).visit(copy.deepcopy(body[0].value))]
    end = body[-1] if body else None
    ended = isinstance(end, ast.Return) and isinstance(end.value, ast.Constant) and end.value.value is True
    found = [Fill(values).visit(x) for x in demands(body[:-1] if ended else body, [])]
    if not found:
        raise ModelError(rule, "the rule demands nothing: `assert ...` or `return condition` is needed")
    if not ended:  # nobody adds it: the decorator only marks the function
        raise ModelError(end, "`return True` is missing at the end of the rule, outside the `if`")
    return found


def step_of(node: ast.AST) -> ast.expr | None:
    """The step in `use.current_step is Usage.sound` (also `==`) or in `so.at(Usage.sound)`: it is about to happen."""
    match node:
        case ast.Compare(left=ast.Attribute(value=ast.Name(id=machine), attr="current_step"), ops=[ast.Is() | ast.Eq()], comparators=[step]):
            if isinstance(step, ast.Attribute) and ast.unparse(step.value) == machine:
                raise ModelError(step, f"in Python this is never true: write the class, Usage.{step.attr}, not {ast.unparse(step)}")
            return step
        case ast.Call(func=f, args=[step]) if last(f) == "at":
            return step
    return None


def named_states(node: ast.AST, attribute: str) -> list[ast.expr]:
    """The states in `use.next_state is Usage.Alarm` or `use.next_state in (Usage.Alarm, Usage.Idle)`."""
    match node:
        case ast.Compare(left=ast.Attribute(value=ast.Name(), attr=name), ops=[ast.Is() | ast.Eq()], comparators=[state]) if name == attribute:
            return [state]
        case ast.Compare(left=ast.Attribute(value=ast.Name(), attr=name), ops=[ast.In()], comparators=[ast.Tuple(elts=states)]) if name == attribute:
            return states
    return []


def next_state(test: ast.expr, when: list[ast.expr]) -> ast.expr:
    """`if use.state is A: assert use.next_state is B`, kept as next_state(A, B, ...) until the steps are known."""
    here = named_states(when[0], "state") if len(when) == 1 else []
    after = named_states(test, "next_state")
    if len(here) != 1 or not after or last(here[0]) in map(last, after):
        raise ModelError(test, "next_state is used like this: if use.state is Usage.A: assert use.next_state is Usage.B")
    return ast.copy_location(ast.Call(ast.Name("next_state", ast.Load()), [*here, *after], []), test)


def with_next_state(rules: list[Rule], model: Model) -> list[Rule]:
    """next_state(A, B): A is left sooner or later, and no step leads from A to anywhere but B."""
    done: list[Rule] = []
    for r in rules:
        if r.kind != "next_state":
            done.append(r)
            continue
        here, *after = r.parts
        state = ast.Name("state", ast.Load())
        first, *others = [ast.copy_location(ast.Compare(state, [ast.Is()], [x]), here) for x in r.parts]
        done.append(Rule(r.id, r.text, "leads_to", "", [first, ast.copy_location(ast.BoolOp(ast.Or(), [*others, *others[:1]]), here)]))
        never = ast.copy_location(ast.Compare(state, [ast.IsNot()], [here]), here)
        for t in model.transitions:
            if t.source == last(here) and t.target not in [last(here), *map(last, after)]:
                done.append(Rule(f"{r.id}:{t.name}", f"'{t.name}' leads to {t.target}", "at", t.name, [never]))
    return done


def demands(body: list[ast.stmt], when: list[ast.expr]) -> list[ast.expr]:
    """`if a: assert b` is always(implies(a, b)); what stands under `else` holds if a does not."""
    found: list[ast.expr] = []
    for s in body:
        match s:
            case ast.Assert(test=ast.Tuple()):
                raise ModelError(s, "an assert with parentheses and a comma is always true: use `and`")
            case ast.Assert(test=test) if "next_state" in ast.unparse(test):
                found.append(next_state(test, when))
            case ast.Assert(test=test):
                steps = [step for x in when if (step := step_of(x))]
                if len(steps) > 1:
                    raise ModelError(s, "only one step happens at a time: one `if use.current_step is ...` is enough")
                whole = test
                for one in reversed([x for x in when if not step_of(x)]):
                    whole = ast.Call(ast.Name("implies", ast.Load()), [one, whole], [])
                if any(step_of(x) for x in ast.walk(whole)):
                    raise ModelError(s, "the step stands alone behind an `if`, without `else`: if use.current_step is Usage.sound: assert ...")
                call = ast.copy_location(ast.Call(ast.Name("at" if steps else "always", ast.Load()), [*steps, whole], []), s)
                found.append(copy.deepcopy(ast.fix_missing_locations(call)))
            case ast.If(test=test, body=yes, orelse=no):
                found += demands(yes, [*when, test])
                found += demands(no, [*when, ast.copy_location(ast.UnaryOp(ast.Not(), test), test)])
            case ast.Pass():
                pass
            case _:
                raise ModelError(s, "a rule holds named values first, then `if` and `assert` with `return True` at the end, or one `return`")
    return found


def read_rule(node: ast.ClassDef | ast.FunctionDef, shared: dict[str, ast.FunctionDef], classes: Classes) -> list[Rule]:
    mark = node.decorator_list[0]
    if not isinstance(mark, ast.Call) or last(mark.func) != "requirement" or not mark.keywords:
        raise ModelError(node, '@so.requirement(id="...") is needed')
    name, text = ast.literal_eval(mark.keywords[0].value), (ast.get_docstring(node) or node.name).splitlines()[0]
    calls = [Inline(shared).visit(copy.deepcopy(x)) for x in condition(node, classes)]
    rules = []
    for call in calls:
        if isinstance(call, ast.Constant):
            raise ModelError(call, "the rule demands nothing: a condition is needed")
        if not isinstance(call, ast.Call) or last(call.func) not in ("always", "at", "leads_to", "next_state"):  # `return condition`: always
            call = ast.copy_location(ast.Call(ast.Name("always", ast.Load()), [call], []), call)
        kind, args = last(call.func), call.args
        if kind != "next_state" and len(args) != (1 if kind == "always" else 2):
            raise ModelError(call, f"wrong number of conditions in {kind}(...)")
        whole = name if len(calls) == 1 else f"{name}:{call.lineno}"  # several asserts: one answer for each line
        step = last(args[0]) if kind == "at" else ""
        rules.append(Rule(whole, text, kind, step, args[1:] if step else args))
    return rules


def read_enum(node: ast.ClassDef, model: Model) -> None:
    model.enums[node.name] = [last(s.targets[0]) for s in node.body if isinstance(s, ast.Assign)]


def read_part(node: ast.ClassDef, model: Model) -> None:
    for s in node.body:
        if not isinstance(s, ast.AnnAssign) or not isinstance(s.annotation, ast.Subscript) or s.value is None:
            raise ModelError(s, "only `name: attribute[type] = value` is supported in a part")
        kind = last(s.annotation.slice)
        if kind != "seconds" and kind not in model.enums:
            raise ModelError(s, f"unsupported type '{kind}'")
        model.attributes[last(s.target)] = (kind, s.value)


def read_machine(node: ast.ClassDef, model: Model) -> None:
    for s in node.body:
        if isinstance(s, ast.ClassDef):
            model.states.append(s.name)
            if any(isinstance(x, ast.Assign) and last(x.targets[0]) == "initial" for x in s.body):
                model.initial = s.name
        elif isinstance(s, ast.FunctionDef):
            if any(isinstance(d, ast.Call) and d.args and is_none(d.args[-1]) for d in s.decorator_list):
                read_ignored(s, model)
            else:
                model.transitions.append(read_transition(s))
        elif not (isinstance(s, ast.Assign) and last(s.targets[0]) == "subject"):
            raise ModelError(s, "not supported in a machine")
    for state, event in model.ignored:
        if state not in model.states:
            raise ModelError(node, f"there is no state '{state}'")
        if any((t.source, t.event) == (state, event) for t in model.transitions):
            raise ModelError(node, f"'{event}' in state '{state}' is ignored and also does something")


def is_none(node: ast.AST) -> bool:
    return isinstance(node, ast.Constant) and node.value is None


def read_ignored(f: ast.FunctionDef, model: Model) -> None:
    """`@on("start", CountDown, None)` with `pass`: nothing happens, the state stays and the time goes on."""
    for d in f.decorator_list:
        match d:
            case ast.Call(func=on, args=[ast.Constant(value=str(event)), source, target]) if last(on) == "on" and is_none(target):
                model.ignored.add((last(source), event))
            case _:
                raise ModelError(f, "with None as the target only @on(event, state, None) is possible, without @effect")
    body = f.body[1:] if ast.get_docstring(f) else f.body
    if not all(isinstance(s, ast.Pass) for s in body):
        raise ModelError(f, "with None as the target nothing happens: only `pass` can stand here")


def read_transition(f: ast.FunctionDef) -> Transition:
    if [last(d) for d in f.decorator_list[1:]] != ["effect"] or not isinstance(f.decorator_list[0], ast.Call):
        raise ModelError(f, "@on(...) or @after(...) and then @effect are needed")
    call = f.decorator_list[0]
    first, source, target = call.args
    event = first.value if last(call.func) == "on" and isinstance(first, ast.Constant) else None
    limit = first if last(call.func) == "after" else None
    if (event is None) == (limit is None):
        raise ModelError(f, "unsupported trigger")
    params = [a.arg for a in f.args.args[1:]]
    needs = [s.test for s in f.body if isinstance(s, ast.Assert) and names_in(s) & set(params)]
    body = [s for s in f.body if not (isinstance(s, ast.Assert) and s.test in needs)]
    return Transition(f.name, event, limit, last(source), last(target), params, needs, body)


def names_in(node: ast.AST) -> set[str]:
    return {n.id for n in ast.walk(node) if isinstance(n, ast.Name)}


READERS = {"Enum": read_enum, "Part": read_part, "StateMachine": read_machine}


# --- expressions and effects as SMT terms ----------------------------------------------------
def term(node: ast.expr, env: Env) -> str:
    match node:
        case ast.Constant(value=bool(v)):
            return str(v).lower()
        case ast.Constant(value=int() | float() as v):
            return f"{float(v):.6f}"
        case ast.UnaryOp(op=ast.Not(), operand=x):
            return f"(not {term(x, env)})"
        case ast.UnaryOp(op=ast.USub(), operand=x):
            return f"(- {term(x, env)})"
        case ast.BinOp(left=a, op=op, right=b) if type(op) in MATH:
            return f"({MATH[type(op)]} {term(a, env)} {term(b, env)})"
        case ast.BoolOp(op=op, values=xs):
            word = "and" if isinstance(op, ast.And) else "or"
            return f"({word} {' '.join(term(x, env) for x in xs)})"
        case ast.Compare(left=a, ops=ops, comparators=bs):
            sides = [term(x, env) for x in [a, *bs]]
            parts = [compare(node, o, x, y) for o, x, y in zip(ops, sides, sides[1:], strict=False)]
            return f"(and {' '.join(parts)})"
        case ast.IfExp(test=a, body=b, orelse=c):
            return f"(ite {term(a, env)} {term(b, env)} {term(c, env)})"
        case ast.Call(func=f, args=[a, b]) if last(f) == "implies":
            return f"(=> {term(a, env)} {term(b, env)})"
        case ast.Call(func=f, args=[a]) if last(f) == "seconds":
            return term(a, env)
        case ast.Name(id=n) if n in env:
            return env[n]
        case ast.Attribute(value=ast.Call(func=f, args=[step]), attr=n) if last(f) == "last":
            raise ModelError(node, f"`last` is now called `last_step` and belongs to the machine: use.last_step({ast.unparse(step)}).{n}")
        case ast.Attribute(value=ast.Call(func=ast.Name() | ast.Attribute(value=ast.Name(id="so" | "snakeoil")) as f, args=[step]), attr=n) if last(f) == "last_step":
            raise ModelError(node, f"`last_step` belongs to the machine: use.last_step({ast.unparse(step)}).{n}")
        case ast.Attribute(value=ast.Call(func=ast.Attribute(attr="last_step"), args=[step]), attr=n):
            whole = f"last.{last(step)}.{n}"
            return env[whole] if whole in env else unknown(node)
        case ast.Attribute(value=ast.Name(id=owner)) if f"{owner}." in env.get("enums", "") and ast.unparse(node) not in env:
            raise ModelError(node, f"'{owner}' has no value '{node.attr}'")
        case ast.Attribute(attr=n):
            whole = ast.unparse(node)
            return env[whole] if whole in env else env[n] if n in env else unknown(node)
    return unknown(node)


def unknown(node: ast.expr) -> str:
    raise ModelError(node, f"cannot be proved about: {ast.unparse(node)}")


def compare(node: ast.expr, op: ast.cmpop, a: str, b: str) -> str:
    if isinstance(op, ast.NotEq | ast.IsNot):
        return f"(not (= {a} {b}))"
    if type(op) not in OPS:
        unknown(node)
    return f"({OPS[type(op)]} {a} {b})"


@dataclass
class After:
    env: Env
    asserts: list[str]


def execute(body: list[ast.stmt], env: Env) -> After:
    """The values after a step; what it does not mention stays the same."""
    env, asserts = dict(env), []
    for s in body:
        match s:
            case ast.Assign(targets=[ast.Attribute(attr=n)], value=v) if n in env:
                env[n] = term(v, env)
            case ast.Assert(test=t):
                asserts.append(term(t, env))
            case ast.If(test=t, body=a, orelse=b):
                c, x, y = term(t, env), execute(a, env), execute(b, env)
                asserts += [f"(=> {c} {q})" for q in x.asserts] + [f"(=> (not {c}) {q})" for q in y.asserts]
                env = {k: v if v == y.env[k] else f"(ite {c} {v} {y.env[k]})" for k, v in x.env.items()}
            case ast.Expr(value=ast.Constant()) | ast.Pass():
                pass
            case _:
                raise ModelError(s, "not supported in a step")
    return After(env, asserts)


# --- the solver --------------------------------------------------------------------------------
class Prover:
    def __init__(self, model: Model) -> None:
        self.model = model
        self.ghosts = {f"last.{t.name}.{p}": (t.name, p) for t in model.transitions for p in t.params}
        self.names = {f"{e}.{v}": f"|{e}.{v}|" for e, vs in model.enums.items() for v in vs}
        self.names |= {s: f"|State.{s}|" for s in model.states}
        self.names["enums"] = " ".join(f"{e}." for e in model.enums)
        self.sorts = {n: "Real" if k == "seconds" else k for n, (k, _) in model.attributes.items()}
        self.sorts |= {"state": "State", "elapsed": "Real"} | dict.fromkeys(self.ghosts, "Real")
        params = sorted({p for t in model.transitions for p in t.params})
        kinds = {"State": [f"State.{s}" for s in model.states]}
        kinds |= {e: [f"{e}.{v}" for v in vs] for e, vs in model.enums.items()}
        lines = [f"(declare-datatypes (({k} 0)) (({' '.join(f'(|{v}|)' for v in vs)})))" for k, vs in kinds.items()]
        lines += [f"(declare-const |{n}| {s})" for n, s in self.sorts.items()]
        lines += [f"(declare-const p_{p} Real)" for p in params] + ["(declare-const d Real)"]
        self.head = "\n".join(lines)
        self.now: Env = self.names | {n: f"|{n}|" for n in self.sorts}
        self.params = {p: f"p_{p}" for p in params}

    def ask(self, facts: list[str], goal: str) -> str | None:
        """None if the goal follows from the facts, else a counterexample."""
        show = " ".join([*(f"|{n}|" for n in self.sorts), *self.params.values(), "d"])
        asserts = "\n".join(f"(assert {f})" for f in [*facts, f"(not {goal})"])
        text = f"{self.head}\n{asserts}\n(check-sat)\n(get-value ({show}))\n"
        out = subprocess.run(["z3", "-in", "-T:20"], input=text, capture_output=True, text=True, check=False).stdout
        verdict, _, values = out.partition("\n")
        if verdict == "unsat":
            return None
        if verdict != "sat":
            raise RuntimeError(f"z3 gave no answer: {out}\n{text}")
        return " ".join(values.replace("|", "").split())

    def start_env(self) -> Env:
        env = self.names | {n: term(v, self.names) for n, (_, v) in self.model.attributes.items()}
        # nothing is known about the last value before the first step
        return env | {"state": self.names[self.model.initial], "elapsed": "0.0"} | {g: f"|{g}|" for g in self.ghosts}

    def limits(self, env: Env) -> list[tuple[str, str]]:
        """For every timer: the condition that its state is active, and its limit."""
        return [(f"(= {env['state']} {self.names[t.source]})", term(t.limit, env))
                for t in self.model.transitions if t.limit is not None]

    def enabled(self, t: Transition, env: Env) -> str:
        here = f"(= {env['state']} {self.names[t.source]})"
        return here if t.limit is None else f"(and {here} (>= {env['elapsed']} {term(t.limit, env)}))"

    def can_wait(self, env: Env, d: str) -> str:
        """Time passes only up to the end of a timer; then the timer comes first."""
        return "(and true " + " ".join(f"(=> {a} (<= (+ {env['elapsed']} {d}) {b}))" for a, b in self.limits(env)) + ")"

    def needs(self, t: Transition, env: Env, given: Env) -> list[str]:
        return [term(n, env | given) for n in t.needs]

    def fire(self, t: Transition, env: Env, given: Env | None = None) -> After:
        given = self.params if given is None else given
        after = execute(t.body, env | given)
        after.env |= {"state": self.names[t.target], "elapsed": "0.0"}
        after.env |= {g: given[p] for g, (step, p) in self.ghosts.items() if step == t.name}
        return after


@dataclass
class Report:
    """UNPROVED: false, or true but not provable from the other rules alone (see README.md)."""

    failed: int = 0

    def say(self, what: str, bad: str | None) -> None:
        self.failed += bad is not None
        print(f"  {'PROVED  ' if bad is None else 'UNPROVED'}  {what}" + (f"\n           counterexample: {bad}" if bad else ""))


HELPER = "helper: "


def helpers(model: Model) -> dict[str, ast.expr]:
    """Simple facts for every state, tried like rules. Those that fail are left out and never shown."""
    enums = [f"{n} == {k}.{v}" for n, (k, _) in model.attributes.items() if k in model.enums for v in model.enums[k]]
    given = [f"use.last_step({t.name}).{p}" for t in model.transitions for p in t.params]
    times = [f"{n} == {g}" for n, (k, _) in model.attributes.items() if k == "seconds" for g in given]
    needs = []
    for t in model.transitions:
        for x in t.needs:
            whole = ast.unparse(x)
            for p in t.params:
                whole = re.sub(rf"\b{p}\b", f"use.last_step({t.name}).{p}", whole)
            needs.append(whole)
    facts = [f"implies(state == {s}, {f})" for s in model.states for f in [*enums, *times, *needs]]
    facts += [f"implies(state == {t.source}, elapsed <= {ast.unparse(t.limit)})" for t in model.transitions if t.limit]
    return {HELPER + f: ast.parse(f, mode="eval").body for f in facts}


def prove(model: Model, report: Report) -> None:
    p = Prover(model)
    always = {f"{r.id} {r.text}": r.parts[0] for r in model.rules if r.kind == "always"}
    always |= helpers(model)
    inv = {name: term(x, p.now) for name, x in always.items()}
    first = p.start_env()
    steps = [("time passes", ["(> d 0.0)", p.can_wait(p.now, "d")], p.now | {"elapsed": "(+ elapsed d)"})]
    steps += [(t.name, [p.enabled(t, p.now), *p.needs(t, p.now, p.params)], p.fire(t, p.now).env) for t in model.transitions]

    def broken(name: str, known: list[str]) -> str | None:
        """Where the rule fails if only the known rules may be used."""
        if p.ask([], term(always[name], first)):
            return "fails at the start, with the values the attributes begin with"
        for step, when, env in steps:
            if bad := p.ask([*known, *when], term(always[name], env)):
                return f"fails after '{step}': {bad}"
        return None

    # A rule that fails must not help to prove another one: leave it out and try the rest again.
    failed: dict[str, str] = {}
    while True:
        facts = [t for n, t in inv.items() if n not in failed] + ["(>= elapsed 0.0)"]
        new = {n: bad for n in inv if n not in failed and (bad := broken(n, facts))}
        if not new:
            break
        failed |= new
    print("Rules that hold at every moment (at the start, and kept by every step)")
    for name in inv:
        if not name.startswith(HELPER):
            report.say(name, failed.get(name))
    found = [n for n in inv if n.startswith(HELPER) and n not in failed]
    print(f"  (used on the way: {len(found)} helper facts that the prover guessed and proved itself)")
    for step, when, _ in steps:
        if p.ask([*facts, *when], "false") is None:  # else its proofs would say nothing
            report.say(f"'{step}' can happen", "it never can")

    print("Rules at one step")
    for t in model.transitions:
        when = [*facts, p.enabled(t, p.now), *p.needs(t, p.now, p.params)]
        for i, a in enumerate(p.fire(t, p.now).asserts, 1):
            report.say(f"assert {i} of '{t.name}' never fails", p.ask(when, a))
        for r in model.rules:
            if r.kind == "at" and r.step == t.name:
                report.say(f"{r.id} {r.text}", p.ask(when, term(r.parts[0], p.now)))
    for r in model.rules:
        if r.kind == "leads_to":
            for x in r.parts:  # not proved here, but a wrong name is still an error
                term(x, p.now)
            print(f"  SKIPPED  {r.id} {r.text}  (z3 sees one step at a time: tla.py)")

    print("The machine as a whole")
    ways = [p.enabled(t, p.now) for t in model.transitions]
    room = "(and true " + " ".join(f"(=> {a} (< elapsed {b}))" for a, b in p.limits(p.now)) + ")"
    report.say("it is never stuck: time can pass or a step can happen", p.ask(facts, f"(or {room} {' '.join(ways)})"))
    for a, b in p.limits(p.now):
        report.say("a running timer always reaches its end", p.ask([*facts, a], f"(>= (- {b} elapsed) 0.0)"))
    for s in model.states:
        out = any(t.source == s for t in model.transitions)
        report.say(f"'{s}' can be reached and left", None if out and s in reached(model) else "no way in or out")
    seen = [(t.source, t.event) for t in model.transitions if t.event]
    report.say("one event never has two answers in a state", None if len(seen) == len(set(seen)) else str(seen))
    for run in model.runs:
        report.say(f"the example run '{run.name}' works", replay(p, run))


def reached(model: Model) -> set[str]:
    """By the graph: enough here, because an event has no condition and a timer always ends."""
    found, size = {model.initial}, 0
    while size != len(found):
        size = len(found)
        found |= {t.target for t in model.transitions if t.source in found}
    return found


def replay(p: Prover, run: ast.FunctionDef) -> str | None:
    """Run an example run on the model; None if every assert in it holds."""
    env = p.start_env()
    for s in run.body:
        match s:
            case ast.Expr(value=ast.Constant()):
                continue
            case ast.Expr(value=ast.Call(func=ast.Attribute(attr="wait"), args=[time])):
                env = wait(p, env, term(time, env))
            case ast.Expr(value=ast.Call(func=ast.Attribute(attr=event), args=args)):
                found = [t for t in p.model.transitions if t.event == event and p.ask([], p.enabled(t, env)) is None]
                if any(e == event and p.ask([], f"(= {env['state']} State.{state})") is None for state, e in p.model.ignored):
                    continue
                if not found:
                    return f"line {s.lineno}: no event '{event}' in state {env['state']}"
                given = {n: term(a, env) for n, a in zip(found[0].params, args, strict=True)}
                if any(p.ask([], n) for n in p.needs(found[0], env, given)):
                    return f"line {s.lineno}: '{event}' is refused, its assert does not hold"
                env = p.fire(found[0], env, given).env
            case ast.Assert(test=t):
                bad = p.ask([], term(t, env))
                if bad:
                    return f"line {s.lineno}: {ast.unparse(t)} is false, state {env['state']}"
            case _:
                raise ModelError(s, "not supported in an example run")
    return None


def wait(p: Prover, env: Env, time: str) -> Env:
    """Let time pass; every timer that ends on the way fires, the rest of the time goes on."""
    for _ in range(100):
        due = [t for t in p.model.transitions if t.limit is not None
               and p.ask([], f"(and {p.enabled(t, env | {'elapsed': f'(+ {env['elapsed']} {time})'})})") is None]
        if not due:
            return env | {"elapsed": f"(+ {env['elapsed']} {time})"}
        time = f"(- {time} (- {term(due[0].limit, env)} {env['elapsed']}))"
        env = p.fire(due[0], env).env
    raise RuntimeError("more than 100 timers in one wait")


def open_points(model: Model) -> None:
    """Warn about every event that a state does not mention: the provers take it as "nothing happens", which may be a mistake."""
    count = 0
    events = sorted({t.event for t in model.transitions if t.event})
    for s in model.states:
        for e in events:
            if (s, e) not in model.ignored and not any(t.source == s and t.event == e for t in model.transitions):
                print(f"  WARNING  the model does not say what '{e}' does in state '{s}'. If nothing: @so.on(\"{e}\", {s}, None) and `pass`")
                count += 1
    print(f"{count} warnings")


def guarded(main: Callable[[], int]) -> int:
    """Say a mistake in the model in one line instead of a traceback."""
    try:
        return main()
    except ModelError as error:
        print(f"{sys.argv[1]}: {error}")
    except SyntaxError as error:
        print(f"{sys.argv[1]}: line {error.lineno}: {error.msg}")
    except RuntimeError as error:
        print(f"the solver did not accept a rule, probably two things of different kinds are compared:\n{str(error).splitlines()[0]}")
    return 2


def main() -> int:
    with open(sys.argv[1], encoding="utf-8") as f:
        model = read(f.read())
    report = Report()
    prove(model, report)
    open_points(model)
    print(f"{report.failed} not proved")
    return int(report.failed > 0)


if __name__ == "__main__":
    raise SystemExit(guarded(main))
