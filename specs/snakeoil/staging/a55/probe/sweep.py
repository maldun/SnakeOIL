"""Mutation sweep for A-55 step 1: change the meaning of an example in one small way and see
whether the SysML text changes. Mutants that translate without error to the SAME text are the
places where the writer erases (or ignores) something."""
import ast, copy, sys, collections
from pathlib import Path
from snakeoil.diagnostics import Diagnostics
from snakeoil.reader import read_requirements, read_source
from snakeoil.writer import write_structure

def tr(src, name):
    d = Diagnostics()
    try:
        m = read_source(src, name, d)
        r = read_requirements(src, name, m, d)
        if d.has_errors:
            return None
        text = write_structure(m, d, r, name)
        return None if d.has_errors else text
    except Exception:
        return None

SWAP = {ast.Lt: ast.Gt, ast.Gt: ast.Lt, ast.LtE: ast.GtE, ast.GtE: ast.LtE, ast.Eq: ast.NotEq, ast.NotEq: ast.Eq,
        ast.And: ast.Or, ast.Or: ast.And, ast.Add: ast.Sub, ast.Sub: ast.Add, ast.Mult: ast.Div, ast.Div: ast.Mult}

def mutations(tree):
    """Yield (kind, lineno, mutate) where mutate(tree_copy) applies the change at the same walk index."""
    for idx, node in enumerate(ast.walk(tree)):
        line = getattr(node, "lineno", 0)
        t = type(node)
        if t is ast.Constant and not isinstance(node.value, type(None)) and node.value is not Ellipsis:
            v = node.value
            new = (not v) if isinstance(v, bool) else v + 1 if isinstance(v, (int, float)) else v + "X" if isinstance(v, str) else None
            if new is not None:
                yield f"const {type(v).__name__}", line, idx, lambda n, new=new: setattr(n, "value", new)
        if t in (ast.Compare,):
            for k, op in enumerate(node.ops):
                if type(op) in SWAP:
                    yield "compare-op", line, idx, lambda n, k=k: n.ops.__setitem__(k, SWAP[type(n.ops[k])]())
        if t is ast.BoolOp and type(node.op) in SWAP:
            yield "boolop", line, idx, lambda n: setattr(n, "op", SWAP[type(n.op)]())
        if t is ast.BinOp and type(node.op) in SWAP:
            yield "binop", line, idx, lambda n: setattr(n, "op", SWAP[type(n.op)]())
        if t is ast.UnaryOp and isinstance(node.op, ast.Not):
            yield "not-removed", line, idx, lambda n: setattr(n, "op", ast.USub())
        if t in (ast.ClassDef, ast.FunctionDef):
            for k in range(len(node.decorator_list)):
                yield f"decorator removed", line, idx, lambda n, k=k: n.decorator_list.pop(k)
        if t in (ast.ClassDef, ast.FunctionDef, ast.Module):
            body = node.body
            for k in range(len(body)):
                if len(body) > 1:
                    yield f"statement dropped in {t.__name__}", getattr(body[k], "lineno", line), idx, lambda n, k=k: n.body.pop(k)
            for k in range(len(body) - 1):
                yield f"adjacent statements swapped in {t.__name__}", getattr(body[k], "lineno", line), idx, lambda n, k=k: n.body.insert(k, n.body.pop(k + 1))
        if t is ast.Name and node.id in ("In", "Out"):
            yield "In/Out", line, idx, lambda n: setattr(n, "id", "Out" if n.id == "In" else "In")
        if t is ast.keyword and node.arg:
            yield f"keyword '{node.arg}' dropped", line, idx, None  # handled below
        if t is ast.Call:
            for k in range(len(node.keywords)):
                yield f"call keyword dropped ({node.keywords[k].arg})", line, idx, lambda n, k=k: n.keywords.pop(k)
            for k in range(len(node.args)):
                yield "call argument dropped", line, idx, lambda n, k=k: n.args.pop(k)

def apply(tree, idx, fn):
    t = copy.deepcopy(tree)
    for i, n in enumerate(ast.walk(t)):
        if i == idx:
            fn(n)
            return t

def main(paths):
    total = collections.Counter(); unchanged = collections.defaultdict(list); errors = collections.Counter()
    for path in paths:
        src = Path(path).read_text(encoding="utf-8")
        tree = ast.parse(src)
        base = tr(ast.unparse(tree), path)
        if base is None:
            print(f"{path}: baseline does not translate"); continue
        for kind, line, idx, fn in mutations(tree):
            if fn is None: continue
            kind = kind.split(" (")[0] if kind.startswith("call keyword") else kind
            m = apply(tree, idx, fn)
            ast.fix_missing_locations(m)
            try:
                text = tr(ast.unparse(m), path)
            except RecursionError:
                text = None
            total[kind] += 1
            if text is None:
                errors[kind] += 1
            elif text == base:
                unchanged[kind].append(f"{Path(path).name}:{line}")
    print(f"{'mutation':50} {'tried':>6} {'error':>6} {'same text':>9}")
    for kind in sorted(total):
        print(f"{kind:50} {total[kind]:6} {errors[kind]:6} {len(unchanged[kind]):9}")
    print()
    for kind in sorted(unchanged):
        print(kind, "->", ", ".join(unchanged[kind][:60]) + (" ..." if len(unchanged[kind]) > 60 else ""))
main(sys.argv[1:])
