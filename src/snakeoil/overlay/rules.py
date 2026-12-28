# SPDX-License-Identifier: MPL-2.0
"""The finished rule of a constraint made by running code (R-16).

The rule is taken from the syntax tree of its source. Every part of it that does not
mention the subject is computed with the values the function holds (closure, defaults,
globals); the rest stays as written. So `s.value <= row["limit"]` becomes
`s.value <= 80.0`, while `and`, `or`, `not` and chains stay what they are.
"""

import ast
import copy
import math
from dataclasses import dataclass
from pathlib import Path
from types import CodeType, FunctionType

from snakeoil import vocabulary
from snakeoil.overlay.problems import RuleError

RuleNode = ast.Lambda | ast.FunctionDef


@dataclass
class Rule:
    """A finished rule."""

    parameter: str
    body: ast.expr
    is_function: bool  # written with `def`, not as a lambda
    changed: bool  # it differs from what is written
    file: str
    line: int
    warning: str | None = None


def _span(node: ast.AST) -> tuple[tuple[int, int], tuple[int, int]]:
    start = (getattr(node, "lineno", 0), getattr(node, "col_offset", 0))
    end = (getattr(node, "end_lineno", 0), getattr(node, "end_col_offset", 0))
    return start, end


def _places(code: CodeType) -> list[tuple[tuple[int, int], tuple[int, int]]]:
    """The source places of the instructions; empty ones say nothing."""
    places = []
    for line, end_line, column, end_column in code.co_positions():
        if None in (line, end_line, column, end_column):
            continue
        assert line and end_line and column is not None and end_column is not None
        if (line, column) != (end_line, end_column):
            places.append(((line, column), (end_line, end_column)))
    return places


def _is_rule_node(node: ast.AST, code: CodeType) -> bool:
    if code.co_name == "<lambda>":
        return isinstance(node, ast.Lambda) and node.lineno == code.co_firstlineno
    if not isinstance(node, ast.FunctionDef) or node.name != code.co_name:
        return False
    first = min([node.lineno, *[d.lineno for d in node.decorator_list]])
    return first == code.co_firstlineno


def _holds(node: ast.AST, code: CodeType) -> bool:
    """Every instruction of the code stands inside the node."""
    start, end = _span(node)
    return all(start <= a and b <= end for a, b in _places(code))


def _find(tree: ast.Module, code: CodeType) -> RuleNode | None:
    """The smallest node that holds the code: it separates lambdas of one line."""
    found = [n for n in ast.walk(tree) if _is_rule_node(n, code) and _holds(n, code)]
    found.sort(key=lambda n: (_span(n)[1], tuple(-x for x in _span(n)[0])))
    node = found[0] if found else None
    assert node is None or isinstance(node, ast.Lambda | ast.FunctionDef)
    return node


def _written(node: RuleNode, refuse: "Refusal") -> ast.expr:
    if isinstance(node, ast.Lambda):
        return node.body
    body = node.body[1:] if ast.get_docstring(node) is not None else node.body
    if len(body) == 1 and isinstance(body[0], ast.Return) and body[0].value:
        return body[0].value
    raise refuse("a rule written with def may hold only one return")


@dataclass
class Refusal:
    """Makes the problem of one rule."""

    file: str
    line: int
    name: str  # of the requirement

    def __call__(self, reason: str) -> RuleError:
        text = f"requirement '{self.name}': the rule cannot be read back: {reason}"
        return RuleError(self.file, self.line, text)


def _loop_names(loop: ast.AST) -> set[str]:
    """The names a loop or comprehension gives a new value in each round."""
    if isinstance(loop, ast.For | ast.While):
        roots: list[ast.AST] = [loop]
    else:
        roots = [g.target for g in getattr(loop, "generators", [])]
    return {
        n.id
        for root in roots
        for n in ast.walk(root)
        if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)
    }


def _ended_loop_names(
    tree: ast.Module, rule: RuleNode, running: frozenset[int]
) -> set[str]:
    """The names changed by loops around the rule that are over when it is declared.

    `running` are the lines of the file that are being executed at that moment.
    """
    parents = {c: p for p in ast.walk(tree) for c in ast.iter_child_nodes(p)}
    names: set[str] = set()
    node: ast.AST = rule
    while node in parents:
        node = parents[node]
        if isinstance(node, ast.FunctionDef | ast.Lambda):
            break
        (first, _), (last, _) = _span(node)
        if not any(first <= line <= last for line in running):
            names |= _loop_names(node)
    return names


def _mentions(node: ast.AST, name: str) -> bool:
    return any(isinstance(n, ast.Name) and n.id == name for n in ast.walk(node))


def _constant(value: float | str | bool) -> ast.expr:
    """The literal; a negative number as minus a number, so that it is bracketed."""
    if not isinstance(value, bool | str) and math.copysign(1, value) < 0:
        return ast.UnaryOp(ast.USub(), ast.Constant(-value))
    return ast.Constant(value)


def plain_value(value: object) -> float | str | bool | None:
    """The value as a plain number, text or truth value; None if it is none of these."""
    if isinstance(value, bool):
        return value
    if isinstance(value, int):
        return int.__int__(value)
    if isinstance(value, float):
        number = float.__float__(value)
        return number if math.isfinite(number) else None
    return str.__str__(value) if isinstance(value, str) else None


class _Finisher:
    def __init__(
        self, parameter: str, values: dict[str, object], refuse: Refusal
    ) -> None:
        self.parameter, self.values, self.refuse = parameter, values, refuse

    def compute(self, node: ast.expr) -> object:
        code = compile(ast.Expression(node), self.refuse.file, "eval")
        try:
            return eval(code, self.values)  # noqa: S307 - needs the model's code (maldun)
        except Exception as error:
            reason = f"'{ast.unparse(node)}' fails: {type(error).__name__}: {error}"
            raise self.refuse(reason) from error

    def literal(self, node: ast.expr) -> ast.expr:
        value = self.compute(node)
        plain = plain_value(value)
        if plain is None:
            kind = type(value).__name__
            reason = f"'{ast.unparse(node)}' is {value!r} ({kind}), not a finite number, text or truth value"
            raise self.refuse(reason)
        return _constant(plain)

    def finish(self, node: ast.expr) -> ast.expr:
        if not _mentions(node, self.parameter):
            return self.literal(node)
        if isinstance(node, ast.IfExp) and not _mentions(node.test, self.parameter):
            chosen = node.body if self.compute(node.test) else node.orelse
            return self.finish(chosen)
        if isinstance(node, ast.Call):
            return self.call(node)
        return self.inside(node)

    def inside(self, node: ast.expr) -> ast.expr:
        for field, value in ast.iter_fields(node):
            if isinstance(value, ast.expr):
                setattr(node, field, self.finish(value))
            elif isinstance(value, list):
                done = [self.finish(v) if isinstance(v, ast.expr) else v for v in value]
                setattr(node, field, done)
        return node

    def call(self, node: ast.Call) -> ast.expr:
        """`implies` and `always` must be those of the language, not namesakes."""
        name = node.func.id if isinstance(node.func, ast.Name) else ""
        if name in ("implies", "always"):
            if self.values.get(name) is not getattr(vocabulary, name):
                raise self.refuse(f"'{name}' is not the one of snakeoil here")
            node.args = [self.finish(a) for a in node.args]
        return node


def _values(function: FunctionType, node: RuleNode) -> dict[str, object]:
    """What the names of the rule mean: globals, closure and default values."""
    values = dict(function.__globals__)
    cells = zip(function.__code__.co_freevars, function.__closure__ or (), strict=True)
    for name, cell in cells:
        values[name] = cell.cell_contents
    positional = [a.arg for a in [*node.args.posonlyargs, *node.args.args]]
    defaults = function.__defaults__ or ()
    values.update(
        zip(positional[len(positional) - len(defaults) :], defaults, strict=True)
    )
    values.update(function.__kwdefaults__ or {})
    return values


def _subject_parameter(function: FunctionType, refuse: Refusal) -> str:
    """The first parameter; all others must have a value of their own."""
    code = function.__code__
    needed = code.co_argcount - len(function.__defaults__ or ())
    if code.co_argcount < 1 or needed > 1:
        raise refuse("it needs exactly one parameter without a default value")
    return code.co_varnames[0]


def read_rule(
    value: object,
    trees: dict[str, ast.Module],
    place: tuple[str, int],
    name: str,
    running: frozenset[int] = frozenset(),
) -> Rule:
    """The finished rule of a constraint; `place` is file and line of the requirement."""
    function = value.__func__ if isinstance(value, staticmethod) else value
    if not isinstance(function, FunctionType):
        raise Refusal(*place, name)(f"'{value!r}' is no function written in a file")
    code = function.__code__
    refuse = Refusal(code.co_filename, code.co_firstlineno, name)
    tree = _tree(code.co_filename, trees)
    node = _find(tree, code) if tree else None
    if tree is None or node is None:
        raise Refusal(*place, name)(
            "its source cannot be found (made by exec or eval?)"
        )
    parameter = _subject_parameter(function, refuse)
    written = _written(node, refuse)
    if any(isinstance(n, ast.NamedExpr) for n in ast.walk(written)):
        raise refuse("':=' is not allowed in a rule")
    finisher = _Finisher(parameter, _values(function, node), refuse)
    body = finisher.finish(copy.deepcopy(written))
    changed = ast.dump(body) != ast.dump(written) or code.co_argcount > 1
    is_function = isinstance(node, ast.FunctionDef)
    warning = _late(tree, node, written, running)
    return Rule(
        parameter,
        body,
        is_function,
        changed,
        code.co_filename,
        code.co_firstlineno,
        warning,
    )


def _late(
    tree: ast.Module, node: RuleNode, body: ast.expr, running: frozenset[int]
) -> str | None:
    """The warning for a rule that is declared after the loop that made it (Python's
    late binding: it then has the last value of the loop)."""
    own = [*node.args.posonlyargs, *node.args.args, *node.args.kwonlyargs]
    read = {n.id for n in ast.walk(body) if isinstance(n, ast.Name)}
    read -= {a.arg for a in own}
    late = sorted(read & _ended_loop_names(tree, node, running))
    if not late:
        return None
    return (
        f"the rule reads '{late[0]}' of a loop that has ended: it has the last value "
        "of the loop"
    )


def _tree(file: str, trees: dict[str, ast.Module]) -> ast.Module | None:
    """The syntax tree of a source file, read once."""
    if file not in trees:
        try:
            trees[file] = ast.parse(Path(file).read_text(encoding="utf-8-sig"))
        except (OSError, UnicodeError, SyntaxError):
            return None
    return trees[file]
