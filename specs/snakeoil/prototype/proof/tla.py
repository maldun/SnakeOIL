# SPDX-License-Identifier: MPL-2.0
"""Prototype PROOF, second opinion: write a .pyoil machine and its rules as TLA+ and check them with TLC.

Throwaway, see README.md. Reads the model with prove.py; the TLA+ is made by code of its own.
Run: python3 tla.py MODEL.pyoil [OUT.tla]     (needs Java and third_party/tla/tla2tools.jar)
TLC tries whole seconds only: `start` gets every time of TIMES.
"""

import ast
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from prove import Env, Model, ModelError, Transition, guarded, last, read

TIMES = range(-2, 13)
CAP = 14  # in a state without a timer, the time passed is counted only up to here
JAR = Path(__file__).resolve().parents[4] / "third_party/tla/tla2tools.jar"
OPS = {ast.Eq: "=", ast.Is: "=", ast.NotEq: "#", ast.IsNot: "#", ast.Lt: "<", ast.LtE: "<=", ast.Gt: ">", ast.GtE: ">="}
MATH = {ast.Add: "+", ast.Sub: "-", ast.Mult: "*"}
VERDICT = {0: "holds", 11: "stuck", 12: "fails", 13: "fails"}  # exit codes of TLC


def term(node: ast.expr, env: Env) -> str:
    match node:
        case ast.Constant(value=bool(v)):
            return str(v).upper()
        case ast.Constant(value=int() | float() as v) if v == int(v):
            return str(int(v))
        case ast.UnaryOp(op=ast.Not(), operand=x):
            return f"(~{term(x, env)})"
        case ast.UnaryOp(op=ast.USub(), operand=x):
            return f"(-{term(x, env)})"
        case ast.BinOp(left=a, op=op, right=b) if type(op) in MATH:
            return f"({term(a, env)} {MATH[type(op)]} {term(b, env)})"
        case ast.BoolOp(op=op, values=xs):
            return "(" + (" /\\ " if isinstance(op, ast.And) else " \\/ ").join(term(x, env) for x in xs) + ")"
        case ast.Compare(left=a, ops=ops, comparators=bs) if all(type(o) in OPS for o in ops):
            sides = [term(x, env) for x in [a, *bs]]
            pairs = zip(ops, sides, sides[1:], strict=False)
            return "(" + " /\\ ".join(f"{x} {OPS[type(o)]} {y}" for o, x, y in pairs) + ")"
        case ast.IfExp(test=a, body=b, orelse=c):
            return f"(IF {term(a, env)} THEN {term(b, env)} ELSE {term(c, env)})"
        case ast.Call(func=f, args=[a, b]) if last(f) == "implies":
            return f"({term(a, env)} => {term(b, env)})"
        case ast.Call(func=f, args=[a]) if last(f) == "seconds":
            return term(a, env)
        case ast.Attribute(value=ast.Call(func=f, args=[step]), attr=n) if last(f) == "last_step":
            return f"last_{last(step)}_{n}"
        case ast.Name(id=n) if n in env:
            return env[n]
        case ast.Attribute(value=ast.Name(id=owner)) if f"{owner}." in env.get("enums", "") and ast.unparse(node) not in env:
            raise ModelError(node, f"'{owner}' has no value '{node.attr}'")
        case ast.Attribute(attr=n):
            whole = ast.unparse(node)
            if whole in env or n in env:
                return env.get(whole) or env[n]
    raise ModelError(node, f"cannot be written in TLA+: {ast.unparse(node)}")


def execute(body: list[ast.stmt], env: Env) -> tuple[Env, list[str]]:
    env, asserts = dict(env), []
    for s in body:
        match s:
            case ast.Assign(targets=[ast.Attribute(attr=n)], value=v) if n in env:
                env[n] = term(v, env)
            case ast.Assert(test=t):
                asserts.append(term(t, env))
            case ast.If(test=t, body=a, orelse=b):
                c, (x, p), (y, q) = term(t, env), execute(a, env), execute(b, env)
                asserts += [f"({c} => {z})" for z in p] + [f"((~{c}) => {z})" for z in q]
                env = {k: v if v == y[k] else f"(IF {c} THEN {v} ELSE {y[k]})" for k, v in x.items()}
            case ast.Expr(value=ast.Constant()) | ast.Pass():
                pass
            case _:
                raise ModelError(s, "not supported in a step")
    return env, asserts


class Module:
    def __init__(self, model: Model) -> None:
        self.model = model
        self.names = {f"{e}.{v}": f'"{v}"' for e, vs in model.enums.items() for v in vs}
        self.names |= {f"Usage.{s}": f'"{s}"' for s in model.states} | {s: f'"{s}"' for s in model.states}
        self.names["enums"] = " ".join(f"{e}." for e in model.enums)
        self.ghosts = [f"last_{t.name}_{p}" for t in model.transitions for p in t.params]
        self.variables = ["state", "elapsed", *model.attributes, *self.ghosts]
        self.now = self.names | {v: v for v in self.variables}
        self.checks: dict[str, tuple[str, str]] = {}  # name -> (kind for TLC, formula)
        self.lines = [self.initial(), *(self.step(t) for t in model.transitions), self.tick(), self.next()]
        self.add_checks()

    def guard(self, t: Transition) -> str:
        here = f'state = "{t.source}"'
        return here if t.limit is None else f"({here} /\\ elapsed >= {term(t.limit, self.now)})"

    def initial(self) -> str:
        facts = [f'state = "{self.model.initial}"', "elapsed = 0"]
        facts += [f"{n} = {term(v, self.names)}" for n, (_, v) in self.model.attributes.items()]
        return define("Init", facts + [f"{g} = 0" for g in self.ghosts])

    def step(self, t: Transition) -> str:
        env = self.now | {p: p for p in t.params}
        after, _ = execute(t.body, env)
        after |= {"state": f'"{t.target}"', "elapsed": "0"} | {f"last_{t.name}_{p}": p for p in t.params}
        head = f"Do_{t.name}" + (f"({', '.join(t.params)})" if t.params else "")
        return define(head, [self.guard(t), *(term(n, env) for n in t.needs), *(f"{v}' = {after[v]}" for v in self.variables)])

    def tick(self) -> str:
        timers = [(t.source, term(t.limit, self.now)) for t in self.model.transitions if t.limit is not None]
        room = [f'(state = "{s}" => elapsed + 1 <= {x})' for s, x in timers]
        timed = " \\/ ".join(f'state = "{s}"' for s, _ in timers) or "FALSE"
        more = f"elapsed' = IF ({timed}) \\/ elapsed < {CAP} THEN elapsed + 1 ELSE elapsed"
        rest = ", ".join(v for v in self.variables if v != "elapsed")
        return define("Tick", [*room, more, f"UNCHANGED <<{rest}>>"])

    def next(self) -> str:
        calls = []
        for t in self.model.transitions:
            some = "".join(f"\\E {p} \\in Times : " for p in t.params)
            calls.append(f"({some}Do_{t.name}" + (f"({', '.join(t.params)})" if t.params else "") + ")")
        fair = ["Tick"] + [f"Do_{t.name}" for t in self.model.transitions if t.limit is not None]
        spec = "Spec == Init /\\ [][Next]_vars" + "".join(f" /\\ WF_vars({f})" for f in fair)
        return "Next ==\n" + "\n".join(f"  \\/ {c}" for c in [*calls, "Tick"]) + f"\n\n{spec}"

    def add_checks(self) -> None:
        for r in self.model.rules:
            x = [term(p, self.now) for p in r.parts]
            if r.kind == "always":
                self.checks[r.id] = ("INVARIANT", x[0])
            elif r.kind == "leads_to":
                self.checks[r.id] = ("PROPERTY", f"({x[0]}) ~> ({x[1]})")
            else:
                step = next(t for t in self.model.transitions if t.name == r.step)
                self.checks[r.id] = ("INVARIANT", f"({self.guard(step)}) => {x[0]}")
        for t in self.model.transitions:
            for i, a in enumerate(execute(t.body, self.now | {p: p for p in t.params})[1], 1):
                self.checks[f"assert {i} of {t.name}"] = ("INVARIANT", f"({self.guard(t)}) => {a}")
        for s in self.model.states:
            self.checks[f"reach {s}"] = ("INVARIANT", f'state # "{s}"')  # must fail: the trace is the way
        self.checks["never stuck"] = ("DEADLOCK", "")

    def text(self, name: str) -> str:
        head = f"---- MODULE {name} ----\nEXTENDS Integers\nVARIABLES {', '.join(self.variables)}\n\nTimes == ({TIMES.start})..{TIMES.stop - 1}  \\* the times that are tried\nvars == <<{', '.join(self.variables)}>>"
        rules = [f"{key(n)} == {x}" for n, (kind, x) in self.checks.items() if kind != "DEADLOCK"]
        return "\n\n".join([head, *self.lines, "\n".join(rules)]) + "\n\n====\n"


def key(name: str) -> str:
    return "Rule_" + re.sub(r"\W", "_", name)


def define(name: str, facts: list[str]) -> str:
    return f"{name} ==\n" + "\n".join(f"  /\\ {f}" for f in facts)


def run_tlc(folder: Path, name: str, kind: str) -> tuple[str, str]:
    config = "SPECIFICATION Spec\n"
    config += "" if kind == "DEADLOCK" else f"{kind} {key(name)}\n"
    path = folder / f"{key(name)}.cfg"
    path.write_text(config, encoding="utf-8")
    own = folder / f"tmp_{key(name)}"  # TLC unpacks its modules there: runs side by side must not share it
    own.mkdir()
    call = ["java", "-XX:+UseSerialGC", "-Xmx400m", f"-Djava.io.tmpdir={own}", "-cp", str(JAR), "tlc2.TLC", "-workers", "1", "-config", path.name]
    call += ["-metadir", str(folder / f"states_{key(name)}")] + ([] if kind == "DEADLOCK" else ["-deadlock"]) + ["Model.tla"]
    done = subprocess.run(call, cwd=folder, capture_output=True, text=True, timeout=100, check=False)
    if done.returncode not in VERDICT:
        raise RuntimeError(f"TLC failed on '{name}' ({done.returncode}):\n{done.stdout[-1500:]}")
    return VERDICT[done.returncode], done.stdout


def check(model: Model, copy: Path | None = None) -> dict[str, tuple[str, str]]:
    """For every check: holds, fails or stuck, and what TLC printed."""
    module = Module(model)
    if copy:
        copy.write_text(module.text(copy.stem), encoding="utf-8")
    with tempfile.TemporaryDirectory() as name, ThreadPoolExecutor(6) as pool:
        folder = Path(name)
        (folder / "Model.tla").write_text(module.text("Model"), encoding="utf-8")
        jobs = {n: pool.submit(run_tlc, folder, n, kind) for n, (kind, _) in module.checks.items()}
        return {n: j.result() for n, j in jobs.items()}


def main() -> int:
    model = read(Path(sys.argv[1]).read_text(encoding="utf-8"))
    results = check(model, Path(sys.argv[2]) if len(sys.argv) > 2 else None)
    texts = {r.id: r.text for r in model.rules}
    bad = 0
    for name, (verdict, out) in results.items():
        good = (verdict == "fails") if name.startswith("reach ") else verdict == "holds"
        bad += not good
        print(f"  {'OK    ' if good else 'FAILED'}  {name}  {texts.get(name, '')}")
        if not good:
            steps = re.findall(r"^State \d+: <?(\w+).*?\n(.*?)\n\n", out, re.S | re.M)
            print("".join(f"            {a}: {' '.join(b.split())}\n" for a, b in steps), end="")
    found = re.search(r"(\d+) distinct states found", results["never stuck"][1])
    print(f"{bad} failed; times {TIMES.start} to {TIMES.stop - 1} s, {found[1] if found else '?'} different situations")
    return int(bad > 0)


if __name__ == "__main__":
    raise SystemExit(guarded(main))
