"""Throwaway: writes the Lean statements of a class like `newton_class.pyoil` (one class, this form only)."""
import ast
import sys

OPS = {ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.Div: "/", ast.Pow: "^",
       ast.Gt: ">", ast.GtE: "≥", ast.Lt: "<", ast.LtE: "≤"}


def ex(n, up=""):
    if isinstance(n, ast.BinOp): return f"({ex(n.left, up)} {OPS[type(n.op)]} {ex(n.right, up)})"
    if isinstance(n, ast.Compare) and len(n.ops) == 1:
        return f"{ex(n.left, up)} {OPS[type(n.ops[0])]} {ex(n.comparators[0], up)}"
    if isinstance(n, ast.BoolOp) and isinstance(n.op, ast.And): return "(" + " ∧ ".join(ex(v, up) for v in n.values) + ")"
    if isinstance(n, ast.Call): return f"({n.func.attr} {FIELDS} " + " ".join(ex(a, up) for a in n.args) + ")"
    if isinstance(n, (ast.Name, ast.Attribute)): return n.id if isinstance(n, ast.Name) else n.attr
    if isinstance(n, ast.Constant): return str(n.value)
    raise SystemExit(f"line {n.lineno}: not supported")


cls = next(n for n in ast.parse(open(sys.argv[1]).read()).body if isinstance(n, ast.ClassDef))
proofs = dict(p.split("\n", 1) for p in open(sys.argv[2]).read().split("== ")[1:])
FIELDS = " ".join(n.target.id for n in cls.body if isinstance(n, ast.AnnAssign))
for f in (n for n in cls.body if isinstance(n, ast.FunctionDef)):
    body, args = f.body, [a.arg for a in f.args.args[1:]]
    if f.decorator_list:
        loop = body[0]
        call = loop.iter
        if call.func.__class__ is ast.Name and call.func.id == "enumerate":
            n, x, call = loop.target.elts[0].id, loop.target.elts[1].id, call.args[0]
        else: n, x = "n", loop.target.id
        print(f"theorem {f.name} ({FIELDS} : Rat) (given : assumptions {FIELDS}) (n' : Nat) :\n"
              f"    let {n} := n'; let {x} := {call.func.attr} {FIELDS} {n}; {ex(loop.body[0].test)} := by\n"
              f"{proofs[f.name]}#print axioms {f.name}\n")
    elif isinstance(body[-1], ast.While):
        step = body[-1].body[1]
        x = step.targets[0].id
        inner = ex(step.value).replace(f" {x})", f" ({f.name} {FIELDS} n))")
        print(f"def {f.name} ({FIELDS} : Rat) : Nat → Rat\n  | 0 => {ex(body[0].value)}\n  | n + 1 => {inner}\n")
    else:
        kind = "Prop" if f.returns.id == "bool" else "Rat"
        print(f"def {f.name} ({' '.join([FIELDS, *args])} : Rat) : {kind} := {ex(body[0].value)}\n")
