# SPDX-License-Identifier: MPL-2.0
"""Throwaway prototype: translate parts, fixed choices and @effect steps into SysML v2.

Run: python3 effect.py MODEL.pyoil [-o OUT.sysml]. Not product code; see README.md.
"""

import ast
import sys
from pathlib import Path

SCALARS = {"str": "String", "int": "Integer", "bool": "Boolean", "float": "Real"}
OPS = {
    ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.Lt: "<", ast.LtE: "<=", ast.Gt: ">",
    ast.GtE: ">=", ast.Eq: "==", ast.NotEq: "!=", ast.Is: "==", ast.IsNot: "!=",
    ast.And: "and", ast.Or: "or",
}  # fmt: skip


class ModelError(Exception):
    """Something the prototype does not translate."""

    def __init__(self, node: ast.AST, text: str) -> None:
        super().__init__(f"{getattr(node, 'lineno', 0)}: error: {text}")


class Translator:
    """Collects the choices and parts, then writes the text."""

    def __init__(self, tree: ast.Module) -> None:
        self.tree = tree
        self.enums: dict[str, list[str]] = {}
        self.parts: set[str] = set()
        self.owner = ""  # "self" while a method is written

    def run(self, name: str) -> str:
        out = [f"package {name} {{", "    private import ScalarValues::*;"]
        for node in self.tree.body:
            if isinstance(node, ast.ClassDef):
                out += [f"    {line}" for line in self.klass(node)]
            elif isinstance(node, ast.FunctionDef):
                out += [f"    {line}" for line in self.effect(node, "action def")]
            elif not isinstance(node, (ast.ImportFrom, ast.Expr)):
                raise ModelError(node, "not supported at module level")
        return "\n".join([*out, "}", ""])

    def klass(self, node: ast.ClassDef) -> list[str]:
        base = ast.unparse(node.bases[0]) if node.bases else ""
        if base == "Enum":
            names = [
                ast.unparse(s.targets[0])
                for s in node.body
                if isinstance(s, ast.Assign)
            ]
            self.enums[node.name] = names
            return [f"enum def {node.name} {{", *(f"    enum {n};" for n in names), "}"]
        if base not in ("Part", "StateMachine"):
            raise ModelError(node, f"unsupported base '{base}'")
        self.parts.add(node.name)
        lines: list[str] = []
        for s in node.body:
            if isinstance(s, ast.AnnAssign):
                lines.append(self.member(s))
            elif isinstance(s, ast.FunctionDef):
                lines += self.effect(s, "action" if base == "Part" else "action def")
            elif not isinstance(s, (ast.Assign, ast.Expr)):
                raise ModelError(s, "not supported in a class")
        kind = "part def" if base == "Part" else "state def"
        return [f"{kind} {node.name} {{", *(f"    {line}" for line in lines), "}"]

    def member(self, s: ast.AnnAssign) -> str:
        name, kind = ast.unparse(s.target), ast.unparse(s.annotation)
        if kind.endswith(" | None") and kind[:-7] in self.parts:
            return f"ref part {name} : {kind[:-7]}[0..1];"
        if kind.startswith("attribute["):
            inner = kind[10:-1]
            typ = SCALARS.get(inner, inner if inner in self.enums else None)
            if typ:
                default = f" := {self.expr(s.value)}" if s.value else ""
                return f"attribute {name} : {typ}{default};"
        raise ModelError(s, f"unsupported type '{kind}'")

    def effect(self, f: ast.FunctionDef, kind: str) -> list[str]:
        if [ast.unparse(d) for d in f.decorator_list] != ["effect"]:
            raise ModelError(f, f"'{f.name}' changes the model, so it needs @effect")
        args = f.args.args
        self.owner = "self" if args and args[0].arg == "self" else ""
        params = []
        for a in args[1:] if self.owner else args:
            typ = ast.unparse(a.annotation) if a.annotation else ""
            if typ in self.parts:
                params.append(f"    inout ref part {a.arg} : {typ};")
            elif typ in SCALARS or typ in self.enums:
                params.append(f"    in attribute {a.arg} : {SCALARS.get(typ, typ)};")
            else:
                raise ModelError(a, f"unsupported type '{typ}' of '{a.arg}'")
        body = list(f.body)
        needs = []
        while body and isinstance(rule := body[0], ast.Assert):
            needs.append(self.expr(rule.test))
            body.pop(0)
        steps = [f"    {line}" for s in body for line in self.step(s, "then ")]
        if needs:  # its own step: true before the changes, not during them
            joined = " and ".join(needs)
            steps.insert(
                0, f"    then action needs {{ assert constraint {{ {joined} }} }}"
            )
        return [
            f"{kind} {f.name} {{",
            *params,
            "    first start;",
            *steps,
            "    then done;",
            "}",
        ]

    def step(self, s: ast.stmt, then: str) -> list[str]:
        if isinstance(s, ast.Assign) and len(s.targets) == 1:
            return [
                f"{then}assign {self.target(s.targets[0])} := {self.expr(s.value)};"
            ]
        if isinstance(s, ast.AugAssign) and type(s.op) in OPS:
            t = self.target(s.target)
            return [
                f"{then}assign {t} := {t} {OPS[type(s.op)]} ({self.expr(s.value)});"
            ]
        if isinstance(s, ast.If):
            lines = [f"{then}if {self.expr(s.test)} {{", *self.block(s.body), "}"]
            if s.orelse:
                lines[-1] = "} else {"
                lines += [*self.block(s.orelse), "}"]
            return lines
        word = type(s).__name__.lower()
        raise ModelError(
            s, f"'{word}' is outside the checkable part; mark the step unsafe"
        )

    def block(self, body: list[ast.stmt]) -> list[str]:
        first, rest = body[0], body[1:]
        lines = self.step(first, "")
        return [
            f"    {x}" for x in lines + [y for s in rest for y in self.step(s, "then ")]
        ]

    def target(self, t: ast.expr) -> str:
        if not isinstance(t, ast.Attribute):
            raise ModelError(
                t, "a step changes attributes of the model, not local names"
            )
        return self.expr(t)

    def expr(self, e: ast.expr | None) -> str:
        if isinstance(e, ast.Constant):
            return self.literal(e)
        if isinstance(e, ast.Name):
            return e.id
        if isinstance(e, ast.Attribute):
            left = ast.unparse(e.value)
            if left in self.enums:
                return f"{left}::{e.attr}"
            return e.attr if left == self.owner else f"{self.expr(e.value)}.{e.attr}"
        return self.calculation(e)

    def calculation(self, e: ast.expr | None) -> str:
        if isinstance(e, ast.Compare) and len(e.ops) == 1 and type(e.ops[0]) in OPS:
            return f"{self.expr(e.left)} {OPS[type(e.ops[0])]} {self.expr(e.comparators[0])}"
        if isinstance(e, ast.BinOp) and type(e.op) in OPS:
            return f"({self.expr(e.left)} {OPS[type(e.op)]} {self.expr(e.right)})"
        if isinstance(e, ast.BoolOp):
            return (
                "(" + f" {OPS[type(e.op)]} ".join(self.expr(v) for v in e.values) + ")"
            )
        raise ModelError(
            e or ast.Pass(), f"'{ast.unparse(e) if e else ''}' cannot be checked"
        )

    def literal(self, e: ast.Constant) -> str:
        v = e.value
        if v is None:
            return "null"
        if isinstance(v, bool):
            return str(v).lower()
        if isinstance(v, (int, float)):
            return repr(v)
        if isinstance(v, str):
            return '"' + v.replace("\\", "\\\\").replace('"', '\\"') + '"'
        raise ModelError(e, f"'{e.value!r}' cannot be checked")


def main() -> int:
    """Translate one file; print the text or write it."""
    path = Path(sys.argv[1])
    try:
        text = Translator(ast.parse(path.read_text())).run(path.stem)
    except ModelError as problem:
        print(f"{path.name}:{problem}", file=sys.stderr)
        return 1
    if "-o" in sys.argv:
        Path(sys.argv[sys.argv.index("-o") + 1]).write_text(text)
    else:
        print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
