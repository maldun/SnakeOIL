import ast,sys
O={ast.Add:"+",ast.Sub:"-",ast.Mult:"*",ast.Div:"/",ast.Gt:">",ast.GtE:"≥",ast.Lt:"<",ast.LtE:"≤",ast.Eq:"="}
def e(n):
    if isinstance(n,ast.BinOp): return f"({e(n.left)} {O[type(n.op)]} {e(n.right)})"
    if isinstance(n,ast.Compare): return f"{e(n.left)} {O[type(n.ops[0])]} {e(n.comparators[0])}"
    if isinstance(n,ast.BoolOp): return "("+" ∧ ".join(map(e,n.values))+")"
    if isinstance(n,ast.Call): return "("+" ".join([n.func.id,*map(e,n.args)])+")"
    if isinstance(n,ast.Name): return n.id
    if isinstance(n,ast.Constant): return str(n.value)
    raise SystemExit(f"line {n.lineno}: not supported")
def stmts(b):
    s=b[0]
    if isinstance(s,ast.Assign): return f"let {s.targets[0].id} := {e(s.value)}; {stmts(b[1:])}"
    if isinstance(s,ast.If): return f"{e(s.test)} → {e(s.body[0].test)}"
    raise SystemExit("not supported")
proofs=dict(p.split("\n",1) for p in open(sys.argv[2]).read().split("== ")[1:])
for f in ast.parse(open(sys.argv[1]).read()).body:
    ps=" ".join(a.arg for a in f.args.args)
    if f.decorator_list:
        print(f"theorem {f.name} : ∀ {ps} : Rat, {stmts(f.body)} := by\n{proofs[f.name]}#print axioms {f.name}\n")
    else: print(f"def {f.name} ({ps} : Rat) : Rat := {e(f.body[0].value)}\n")
