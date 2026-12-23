"""Throwaway: writes Model.lean (definitions and claims, no proofs) from a class like NewtonRoot."""
import ast, sys
OPS = {ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.Div: "/", ast.Pow: "^", ast.Gt: ">", ast.GtE: "≥", ast.Lt: "<", ast.LtE: "≤", ast.Eq: "="}
def no(n): raise SystemExit(f"line {n.lineno}: not supported: {ast.unparse(n)[:60]}")
def ex(n):
    match n:
        case ast.BinOp(): return f"({ex(n.left)} {OPS[type(n.op)]} {ex(n.right)})"
        case ast.Compare(ops=[ast.IsNot()], comparators=[ast.Constant(value=None)]): return f"({ex(n.left)}).isSome = true"
        case ast.Compare(ops=[op]): return f"{ex(n.left)} {OPS[type(op)]} {ex(n.comparators[0])}"
        case ast.BoolOp(op=ast.And()): return "(" + " ∧ ".join(ex(v) for v in n.values) + ")"
        case ast.Call(func=ast.Attribute(value=ast.Name(id="self"), attr=f)): return "(" + " ".join([f"self.{f}", *map(ex, n.args)]) + ")"
        case ast.Name(): return n.id
        case ast.Attribute(value=ast.Name(id="self")): return f"self.{n.attr}"
        case ast.Constant(value=int()) if not isinstance(n.value, bool): return str(n.value)
    no(n)
def demand(body):  # assert/if as in REQ-SYN-047
    out = []
    for s in body:
        match s:
            case ast.Assert(): out.append(ex(s.test))
            case ast.If(orelse=[], test=ast.Compare(left=ast.Name(id=r), ops=[ast.IsNot()])): out.append(f"(∀ v, {r} = some v → let {r} := v; {demand(s.body)})")
            case ast.If(orelse=[]): out.append(f"({ex(s.test)} → {demand(s.body)})")
            case _: no(s)
    return "(" + " ∧ ".join(out) + ")"
def seq(call): return call.func.attr
cls = next(n for n in ast.parse(open(sys.argv[1]).read()).body if isinstance(n, ast.ClassDef))
N, D = cls.name, [f"structure {cls.name} where"]
claims = []
for n in cls.body:
    if isinstance(n, ast.AnnAssign): D.append(f"  {n.target.id} : {'Nat' if n.annotation.slice.id == 'int' else 'Rat'}")
D.append(f"\nnamespace {N}\n")
for f in (n for n in cls.body if isinstance(n, ast.FunctionDef)):
    b, args = f.body, "".join(f" ({a.arg} : Rat)" for a in f.args.args[1:])
    head = f"(self : {N}){args}"
    if f.decorator_list:
        claims.append(f.name)
        if not (isinstance(b[-1], ast.Return) and ast.unparse(b[-1]) == "return True"): no(b[-1])
        b = b[:-1]
        match b:
            case [ast.For(orelse=[], target=ast.Tuple(elts=[k, x]), iter=ast.Call(func=ast.Name(id="enumerate"), args=[c]))]: text = f"∀ {k.id} : Nat, let {x.id} := self.{seq(c)} {k.id}; {demand(b[0].body)}"
            case [ast.For(orelse=[], target=ast.Name(id=x), iter=c)]: text = f"∀ n : Nat, let {x} := self.{seq(c)} n; {demand(b[0].body)}"
            case [ast.Assign(targets=[ast.Name(id=r)], value=v), *rest]: text = f"let {r} := {ex(v)}; {demand(rest)}"
            case _: text = demand(b)
        D.append(f"/-- line {f.lineno} -/\ndef Claim.{f.name} : Prop :=\n  ∀ self : {N}, self.assumptions → {text}\n")
        continue
    match b:
        case [ast.Assign(targets=[ast.Name(id=x)], value=v0), ast.While(test=ast.Constant(value=True), body=[ast.Expr(value=ast.Yield(value=ast.Name(id=y))), ast.Assign(targets=[ast.Name(id=z)], value=v1)])] if x == y == z:
            D.append(f"def {f.name} {head} : Nat → Rat\n  | 0 => {ex(v0)}\n  | n + 1 => let {x} := {f.name} self n; {ex(v1)}\n")
        case [ast.For(target=ast.Name(id=x), iter=ast.Call(func=ast.Name(id="islice"), args=[c, k]), body=[ast.If(test=t, body=[ast.Break()], orelse=[])], orelse=[ast.Return(value=ast.Constant(value=None))]), ast.Return(value=ast.Name(id=y))] if x == y:
            s = f"self.{seq(c)}"
            D.append(f"def {f.name}.search {head} : (left n : Nat) → Option Rat\n  | 0, _ => none\n  | left + 1, n => let {x} := {s} n; if {ex(t)} then some {x} else {f.name}.search self left (n + 1)\n\ndef {f.name} {head} : Option Rat := {f.name}.search self {ex(k)} 0\n")
        case [ast.Return(value=v)]:
            D.append(f"{'@[reducible] def' if f.returns.id == 'bool' else 'def'} {f.name} {head} : {'Prop' if f.returns.id == 'bool' else 'Rat'} := {ex(v)}\n")
        case _: no(f)
D.append(f"end {N}")
print("\n".join(D))
print("claims:", *[f"{N}.{c}" for c in claims], file=sys.stderr)
