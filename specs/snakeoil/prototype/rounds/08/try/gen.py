"""Throwaway: reads a class like NewtonRoot once and writes its definitions and claims for Lean or Rocq (`gen.py lean|rocq file`)."""
import ast, sys
A = ast
def no(n): raise SystemExit(f"line {n.lineno}: not supported: {ast.unparse(n)[:70]}")
which, path = sys.argv[1:]; L = which == "lean"
cls = next(n for n in ast.parse(open(path).read()).body if isinstance(n, A.ClassDef)); N = cls.name
fields = {n.target.id: n.annotation.slice.id for n in cls.body if isinstance(n, A.AnnAssign)}
AND, REAL, NAT = ("∧", "Rat", "Nat") if L else ("/\\", "R", "nat")
OPS = {A.Add: "+", A.Sub: "-", A.Mult: "*", A.Div: "/", A.Pow: "^", A.Gt: ">", A.GtE: "≥" if L else ">=", A.Lt: "<", A.LtE: "≤" if L else "<="}
def selfcall(n): return isinstance(n, A.Call) and isinstance(n.func, A.Attribute) and ast.unparse(n.func.value) == "self"
def whole(n): return isinstance(n, A.Constant) or (isinstance(n, A.Attribute) and fields.get(n.attr) == "int")
def field(f): return f"self.{f}" if L else f"{f} self"
def ex(n):
    match n:
        case A.BinOp(): return f"({ex(n.left)} {OPS[type(n.op)]} {ex(n.right)})"
        case A.UnaryOp(op=A.USub()): return f"(-{ex(n.operand)})"
        case A.Compare(ops=[A.IsNot()], comparators=[A.Constant(value=None)]): return f"{ex(n.left)} {'≠' if L else '<>'} {'none' if L else 'None'}"
        case A.Compare():
            xs, out = [n.left, *n.comparators], []
            for l, o, r in zip(xs, n.ops, xs[1:]):
                if type(o) not in OPS: no(n)
                t = f"{ex(l)} {OPS[type(o)]} {ex(r)}"; out.append(f"({t})%nat" if not L and whole(l) and whole(r) else t)
            return "(" + f" {AND} ".join(out) + ")"
        case A.BoolOp(op=A.And()): return "(" + f" {AND} ".join(map(ex, n.values)) + ")"
        case A.Call() if selfcall(n): return f"({' '.join([n.func.attr + ' self', *map(ex, n.args)])})"
        case A.Name(): return n.id
        case A.Attribute(value=A.Name(id="self")) if n.attr in fields: return f"({field(n.attr)})"
        case A.Constant(value=v) if type(v) is int: return str(v)
    no(n)
IMP = "→" if L else "->"
ALL = lambda v, t: f"∀ {v} : {t}, " if L else f"forall {v} : {t}, "
def demand(body):
    out = []
    for s in body:
        match s:
            case A.Assert(): out.append(ex(s.test))
            case A.If(orelse=[], test=A.Compare(left=A.Name(id=r), ops=[A.IsNot()])): out.append(f"({ALL('v', REAL)}{r} = {'some' if L else 'Some'} v {IMP} let {r} := v {';' if L else 'in'} {demand(s.body)})")
            case A.If(orelse=[]): out.append(f"({ex(s.test)} {IMP} {demand(s.body)})")
            case _: no(s)
    return "(" + f" {AND} ".join(out) + ")"
LET = ";" if L else " in"
SEQ = "Iteration.seq"; BOUND = f"n {'≤' if L else '<='} {field('max_steps')}" + ("" if L else ")%nat")
D, funs = [], {f.name: f for f in cls.body if isinstance(f, A.FunctionDef)}
its = {}
for f in list(funs.values()):
    if [ast.unparse(d) for d in f.decorator_list] == ["property"]:
        match f.body:
            case [A.Return(value=A.Call(func=c, args=[], keywords=ks))] if ast.unparse(c) == "so.Iteration" and [k.arg for k in ks] == ["first", "step", "max_steps"] and ast.unparse(ks[1].value)[5:] in funs and ast.unparse(ks[2].value) == "self.max_steps" and fields.get("max_steps") == "int":
                its[f"self.{f.name}"] = (f"({ks[1].value.attr} self)", ex(ks[0].value)); del funs[f.name]
            case _: no(f.body[0])
if not its: no(cls)
if "self.max_steps >= 0" not in ast.unparse(funs["assumptions"]): raise SystemExit("max_steps has to be assumed >= 0: it becomes a natural number")
if L: D += ["import Iteration", f"structure {N} where", *(f"  {f} : {NAT if t == 'int' else REAL}" for f, t in fields.items()), f"\nnamespace {N}\n"]
else: D += ["From Stdlib Require Import Reals.", "Require Import Iteration.", "Open Scope R_scope.", f"Record {N} := {{ " + "; ".join(f"{f} : {NAT if t == 'int' else REAL}" for f, t in fields.items()) + " }."]
END = "" if L else "."
def define(name, args, kind, text): D.append(f"{'def' if L else 'Definition'} {name} (self : {N}){args} : {kind} :={text}{END}\n")
for f in funs.values():
    args = "".join(f" ({a.arg} : {REAL})" for a in f.args.args[1:]); b = f.body
    if [ast.unparse(d) for d in f.decorator_list] == ["so.theorem"]:
        if ast.unparse(b[-1]) != "return True": no(b[-1])
        b = b[:-1]; pre = f"{ALL('self', N)}assumptions self {IMP} "
        every = f"{ALL('n', NAT)}{'' if L else '('}{BOUND} {IMP} let %s := {SEQ} %i n{LET} "
        match b:
            case [A.For(orelse=[], target=A.Tuple(elts=[A.Name(id="n"), x]), iter=A.Call(func=A.Name(id="enumerate"), args=[it]))] if ast.unparse(it) in its: t = every.replace("%i", " ".join(its[ast.unparse(it)])).replace("%s", x.id) + demand(b[0].body)
            case [A.For(orelse=[], target=A.Name(id=x), iter=it)] if ast.unparse(it) in its: t = every.replace("%i", " ".join(its[ast.unparse(it)])).replace("%s", x) + demand(b[0].body)
            case [A.Assign(targets=[A.Name(id=r)], value=v), *rest]: t = f"let {r} := {ex(v)}{LET} {demand(rest)}"
            case _: t = demand(b)
        D.append(f"{'def Claim.' if L else 'Definition Claim_'}{f.name} : Prop :=\n  {pre}{t}{END}\n"); continue
    loop = lambda kind, good, x, it: (f" Iteration.{kind} (fun {x} => {good}) {its[it][0]} (self.max_steps + 1) {its[it][1]}" if L else f" Iteration.{kind} (fun {x} => {good}_dec self {x}) {its[it][0]} (S (max_steps self)) {its[it][1]}")
    match b:
        case [A.For(target=A.Name(id=x), iter=it, body=[A.If(test=t, body=[A.Return(value=A.Name(id=y))], orelse=[])], orelse=[]), A.Return(value=A.Constant(value=None))] if ast.unparse(it) in its and x == y and selfcall(t) and ast.unparse(t.args[0]) == x:
            define(f.name, "", f"{'Option' if L else 'option'} {REAL}", loop("forLoop", ex(t) if L else t.func.attr, x, ast.unparse(it)))
        case [A.Assign(targets=[A.Name(id=g)], value=i), A.Assign(targets=[A.Name(id=x)], value=n1), A.While(test=A.BoolOp(op=A.And(), values=[c, A.UnaryOp(op=A.Not(), operand=t)]), body=[A.Assign(targets=[A.Name(id=x2)], value=n2)], orelse=[]), A.Return(value=A.Name(id=x3))] if x == x2 == x3 and ast.unparse(i)[5:-1] in its and ast.unparse(i)[:5] == "iter(" and ast.unparse(n1) == ast.unparse(n2) == f"next({g}, None)" and ast.unparse(c) == f"{x} is not None" and selfcall(t) and ast.unparse(t.args[0]) == x:
            define(f.name, "", f"{'Option' if L else 'option'} {REAL}", loop("whileLoop", ex(t) if L else t.func.attr, x, ast.unparse(i)[5:-1]))
        case [A.Return(value=v)] if f.returns.id == "bool":
            if L: D.append("@[reducible]")
            define(f.name, args, "Prop", " " + ex(v))
            if not L and args:
                pairs = [(l, o, r) for c in ast.walk(v) if isinstance(c, A.Compare) for l, o, r in zip([c.left, *c.comparators], c.ops, c.comparators)]
                if any(not isinstance(o, A.LtE) for _, o, _ in pairs): no(v)
                cases = "".join(f"destruct (Rle_dec {ex(l)} {ex(r)}); " for l, _, r in pairs)
                D.append(f"Definition {f.name}_dec (self : {N}){args} : {{{f.name} self x}} + {{~ {f.name} self x}}.\nProof. unfold {f.name}. repeat apply Iteration.both_dec; (apply Rle_dec || apply Rlt_dec || apply Rge_dec || apply Rgt_dec). Defined.\n")
        case [A.Return(value=v)]: define(f.name, args, REAL, " " + ex(v))
        case _: no(b[0])
if L: D.append(f"end {N}")
print("\n".join(D))
