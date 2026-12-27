"""Prototype round 08 (throwaway): one command that checks a model with its proofs.

    python3 verify.py MODEL.pyoil [--values a=2,first_guess=2,tol=1e-9,max_steps=50]

The proof lies beside the model with the ending .lean (ASM-C). Needs PROVER_LIBS with Lean 4.15 and its Mathlib,
z3 and bwrap.
"""

import ast
import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import watch  # noqa: E402

LIBS_AT = pathlib.Path(os.environ.get("PROVER_LIBS", "/var/opt/claude/snakeoil-third_party"))
BIN, MATHLIB = LIBS_AT / "lean-4.15.0/bin", LIBS_AT / "mathlib-4.15.0"
LIBS = [MATHLIB / ".lake/build/lib", *sorted(MATHLIB.glob(".lake/packages/*/.lake/build/lib"))]
SECONDS = 300


def clean(text):
    """Text of a proof or a model may not steer the terminal."""
    return re.sub(r"[^\x20-\x7e\n\u00a0-\U0010ffff]", "?", text)


def box(cmd, m, p, work, write=(), record=None):
    """The closed box: no network, no home folder. Only the folders named in `write` can be changed."""
    b = ["bwrap", "--ro-bind", "/usr", "/usr", "--symlink", "usr/bin", "/bin", "--symlink", "usr/lib64", "/lib64",
         "--symlink", "usr/lib", "/lib", "--ro-bind", "/etc/alternatives", "/etc/alternatives",
         "--proc", "/proc", "--dev", "/dev", "--tmpfs", "/tmp"]
    for folder, at in ((m, "/m"), (p, "/p")):
        b += ["--bind" if at in write else "--ro-bind", str(folder), at]
    for x in (BIN.parent, MATHLIB):
        b += ["--ro-bind", str(x), str(x)]
    b += ["--unshare-all", "--die-with-parent", "--new-session", "--clearenv",
          "--setenv", "PATH", f"{BIN}:/usr/bin", "--setenv", "LEAN_PATH", ":".join(["/m", "/p", *map(str, LIBS)]),
          "--chdir", work]
    if record:
        b = [*watch.TRACE, str(record), *b]
    r = subprocess.run([*b, *cmd], capture_output=True, text=True, errors="replace", timeout=SECONDS)
    return r.returncode, r.stdout + r.stderr


def smt(node, ints):
    """An assumption as a text for z3. What it does not know it refuses."""
    ops = {ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.Div: "/", ast.Gt: ">", ast.GtE: ">=", ast.Lt: "<",
           ast.LtE: "<="}
    match node:
        case ast.BoolOp(op=ast.And()):
            return f"(and {' '.join(smt(v, ints) for v in node.values)})"
        case ast.BinOp() if type(node.op) in ops:
            return f"({ops[type(node.op)]} {smt(node.left, ints)} {smt(node.right, ints)})"
        case ast.UnaryOp(op=ast.USub()):
            return f"(- {smt(node.operand, ints)})"
        case ast.Compare() if all(type(o) in ops for o in node.ops):
            xs = [node.left, *node.comparators]
            parts = [f"({ops[type(o)]} {smt(a, ints)} {smt(b, ints)})" for a, o, b in zip(xs, node.ops, xs[1:])]
            return f"(and true {' '.join(parts)})"
        case ast.Attribute(value=ast.Name(id="self")):
            return f"|{node.attr}|"
        case ast.Constant(value=v) if type(v) is int:
            return str(v)
    raise SystemExit(f"assumptions, line {node.lineno}: not supported: {ast.unparse(node)}")


def can_be_met(cls):
    """z3: is there any number that meets the assumptions? Returns (answer, example)."""
    fields = {n.target.id: n.annotation.slice.id for n in cls.body if isinstance(n, ast.AnnAssign)}
    body = next(n for n in cls.body if isinstance(n, ast.FunctionDef) and n.name == "assumptions").body
    value = body[-1].value if isinstance(body[-1], ast.Return) else None
    if value is None or len(body) != 1:
        raise SystemExit("assumptions: one `return` with the conditions is supported")
    text = "".join(f"(declare-const |{f}| {'Int' if t == 'int' else 'Real'})" for f, t in fields.items())
    text += f"(assert {smt(value, fields)})(check-sat)(get-model)"
    r = subprocess.run(["z3", "-in", "-T:30"], input=text, capture_output=True, text=True, timeout=60)
    answer = (r.stdout.split() or ["no answer"])[0]
    example = dict(re.findall(r"\(define-fun \|?(\w+)\|? \(\) \w+\s+(.*?)\)(?=\s*(?:\(define-fun|\)\s*$))",
                              r.stdout, re.S))
    return answer, {k: " ".join(v.split()) for k, v in example.items()}


def declarations(proof):
    """The theorems of a proof file: (name, first line, line behind the last one)."""
    lines = proof.splitlines()
    starts = [(i, m[1]) for i, line in enumerate(lines) if (m := re.match(r"theorem\s+([\w.']+)", line))]
    ends = [i for i, line in enumerate(lines) if re.match(r"(theorem|end|def|lemma|open|namespace)\b", line)]
    return [(name, i + 1, next((e for e in ends if e > i), len(lines)) + 1) for i, name in starts]


def without(proof, name):
    """The same proof file with the proof of one theorem left out. Never makes anything count as proved."""
    lines = proof.splitlines()
    first, after = next((a, b) for n, a, b in declarations(proof) if n == name)
    block = "\n".join(lines[first - 1 : after - 1])
    head = block.split(":=", 1)[0]
    lines[first - 1 : after - 1] = (head + ":= by sorry").splitlines()
    return "\n".join(lines) + "\n"


def prove(definitions, proof, name, claims, broken=None, tried=None):
    """For each claim "proved" or why not. The proof is foreign code.

    `broken` receives the steps of the proof file that do not fit, each with its line and the words of the prover.
    """
    broken = {} if broken is None else broken
    tried = [] if tried is None else tried
    with tempfile.TemporaryDirectory() as t:
        m, p = pathlib.Path(t, "m"), pathlib.Path(t, "p")
        m.mkdir()
        p.mkdir()
        (m / "Model.lean").write_text("import Mathlib\n" + definitions)
        for f in ("Iteration.lean", "Judge.lean"):
            shutil.copy(HERE / f, m)
        for x in ("Iteration", "Model"):
            r, o = box([str(BIN / "lean"), "-o", f"{x}.olean", f"{x}.lean"], m, p, "/m", write=("/m",))
            if r:
                line = re.search(r":(\d+):\d+: error", o)
                above = (m / f"{x}.lean").read_text().splitlines()[: int(line[1])] if line else []
                names = [n[1] for text in above if (n := re.match(r"(?:def|structure) ([\w.]+)", text))]
                where = f"`{names[-1]}`" if names else "a definition"
                if broken is not None and names:
                    broken[f"statement:{names[-1]}"] = (None, " ".join(o[o.find("error") :].split())[:200])
                return dict.fromkeys(claims, f"not proved: {where} of the model does not fit the way it is used")
        for _ in range(6):
            (p / "Proof.lean").write_text(proof)
            record = pathlib.Path(t, "record")  # outside the box
            record.unlink(missing_ok=True)
            r, o = box([str(BIN / "lean"), "-o", "Proof.olean", "Proof.lean"], m, p, "/p", write=("/p",), record=record)
            tried += watch.attempts(record, ["/m", str(BIN.parent), str(MATHLIB)])
            if tried:  # the proof is not run a second time
                return dict.fromkeys(claims, "not proved: the proof file tried something a proof may not, see below")
            if not r:
                break
            errors = re.findall(r"^Proof\.lean:(\d+):\d+: error(?:\([\w.]+\))?: ([^\n]*(?:\n  [^\n]*)?)", o, re.M)
            where = next(((n, int(line), why) for line, why in errors for n, a, b in declarations(proof)
                          if a <= int(line) < b and n not in broken), None)
            if not where:
                why = errors[0][1] if errors else o.strip()[-300:]
                return dict.fromkeys(claims, "not proved: the proof file does not compile: " + " ".join(why.split()))
            broken[where[0]] = (where[1], " ".join(where[2].split())[:200])
            proof = without(proof, where[0])
        else:
            return dict.fromkeys(claims, "not proved: the proof file has too many errors")
        r, o = box([str(BIN / "lean"), "--run", "/m/Judge.lean", name, *claims], m, p, "/p")
    if "second check failed" in o:
        return dict.fromkeys(claims, "not proved: the second check of the compiled proof failed")
    got = dict(line.split(": ", 1) for line in o.splitlines() if ": " in line)
    out = {}
    for c in claims:
        v = got.get(c, "no answer of the judge: " + " ".join(o.split())[-200:])
        if v == "PROVED":
            out[c] = "proved"
        elif "sorryAx" in v:
            out[c] = "not proved: " + ("it rests on a step that does not fit, see below" if broken else "the proof has a gap")
        elif v == "NO PROOF":
            out[c] = "not proved: the proof file has no proof for this claim"
        else:
            out[c] = "not proved: " + v
    return out


def run_floats(model, ask):
    with tempfile.TemporaryDirectory() as t:
        m, p = pathlib.Path(t, "m"), pathlib.Path(t, "p")
        shutil.copytree(HERE / "stub", m / "stub")
        p.mkdir()
        shutil.copy(model, m / "model.pyoil")
        shutil.copy(HERE / "floats.py", m)
        r, o = box(["/usr/bin/python3.12", "-I", "-B", "/m/floats.py", json.dumps(ask)], m, p, "/p")
    if r:
        raise SystemExit("running the model failed: " + clean(o[-600:]))
    return json.loads(o.splitlines()[-1])


def parts(cls):
    """The definitions of a model: a fingerprint and the line of each."""
    out = {}
    for n in cls.body:
        name = n.name if isinstance(n, ast.FunctionDef) else n.target.id if isinstance(n, ast.AnnAssign) else None
        if name:
            out[name] = [hashlib.sha256(ast.dump(n).encode()).hexdigest()[:12], n.lineno]
    return out


def changed_since(record, now):
    """What differs from the model for which all claims were proved. Only a hint: no verdict depends on it."""
    if not record.exists():
        return []
    old = json.loads(record.read_text())
    out = [(name, line) for name, (mark, line) in now.items() if old.get(name, [None])[0] != mark]
    return out + [(f"{name} (removed)", None) for name in old if name not in now]


def about(proof, step, now):
    """The definitions of the model that a step of the proof file speaks of.

    A step named `definition__what` says it itself; for any other the words of its proof are searched.
    """
    named = step.split("__")[0]
    if "__" in step and named in now:
        return [(named, now[named][1])]
    first, after = next((a, b) for n, a, b in declarations(proof) if n == step)
    words = set(re.findall(r"[A-Za-z_]\w*", "\n".join(proof.splitlines()[first - 1 : after - 1])))
    return [(name, line) for name, (_, line) in now.items() if name in words and name not in ("a", "tol")]


def rests_on(proof, claim, broken):
    """The broken steps a claim uses, directly or through other steps. Read from the text: only a hint."""
    lines = proof.splitlines()
    blocks = {n: "\n".join(lines[a - 1 : b - 1]) for n, a, b in declarations(proof)}
    seen, todo = set(), [claim]
    while todo:
        name = todo.pop()
        if name not in seen and name in blocks:
            seen.add(name)
            todo += [w for w in re.findall(r"[A-Za-z_][\w']*", blocks[name]) if w in blocks]
    return [n for n in broken if n in seen]


def statement_at(cls, line):
    """The `assert` of the model that holds a line."""
    n = next(n for n in ast.walk(cls) if isinstance(n, ast.Assert) and n.lineno <= line <= n.end_lineno)
    return n.lineno, ast.unparse(n.test)


def version(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=60).stdout.strip()


def main(args):
    model = pathlib.Path(args[0]).resolve()
    values = {}
    if args[1:2] == ["--values"]:
        values = {k: (int if k == "max_steps" else float)(v) for k, v in (x.split("=") for x in args[2].split(","))}
    text = model.read_text()
    cls = next(n for n in ast.parse(text).body if isinstance(n, ast.ClassDef))
    claims = [f.name for f in cls.body if isinstance(f, ast.FunctionDef)
              and "so.theorem" in [ast.unparse(d) for d in f.decorator_list]]
    if values:
        r = run_floats(model, {"name": cls.name, "values": values, "claims": claims})
        print("Calculated with ordinary computer numbers, not proved:", values)
        if not r["met"]:
            print("  These numbers do not meet the assumptions: nothing is calculated.")
            return 1
        if r["value"] is None:
            print(f"  {r['out']}: none. The wanted accuracy was not reached within max_steps = {values['max_steps']}."
                  "\n  No guess is given as a result.")
            return 1
        print(f"  {r['out']}: {r['value']}")
        return 0
    conditions = next(n for n in cls.body if isinstance(n, ast.FunctionDef) and n.name == "assumptions")
    print(f"Model {model.name}: {cls.name}\n\nAssumed:")
    for x in getattr(conditions.body[-1].value, "values", [conditions.body[-1].value]):
        print("  " + clean(ast.unparse(x)))
    answer, example = can_be_met(cls)
    if answer == "unsat":
        print(f"\n{model.name}:{conditions.lineno}: no number can meet these assumptions. No claim counts as proved.")
        return 1
    if answer != "sat":
        print(f"\n{model.name}:{conditions.lineno}: it could not be decided whether the assumptions can be met "
              f"(z3: {answer}). No claim counts as proved.")
        return 1
    print("  They can be met, for example by " + ", ".join(f"{k} = {v}" for k, v in example.items()))
    r = subprocess.run([sys.executable, str(HERE / "gen.py"), "lean", str(model)], capture_output=True, text=True,
                       timeout=60)
    if r.returncode:
        print(f"\n{model.name}: the model is not read, " + clean(r.stderr.strip()[-600:]))
        return 1
    proof = model.with_suffix(".lean")
    broken, tried = {}, []
    if proof.exists():
        try:
            verdicts = prove(r.stdout, proof.read_text(), cls.name, claims, broken, tried)
        except subprocess.TimeoutExpired:
            verdicts = dict.fromkeys(claims, f"not proved: the check took longer than {SECONDS} s")
    else:
        verdicts = dict.fromkeys(claims, f"not proved: there is no proof file {proof.name}")
    now, record = parts(cls), model.with_suffix(".proved.json")
    changed = changed_since(record, now)
    if changed:
        print("\nChanged since all claims were last proved:")
        for name, line in changed:
            print(f"  {model.name}:{line or '-'}  {name}")
    failed = [] if tried else [c for c, v in verdicts.items() if v != "proved"]
    false = run_floats(model, {"name": cls.name, "exact": True, "claims": failed}) if failed else {}
    print("\nClaims:")
    for c, v in verdicts.items():
        if v.endswith("see below") and (used := rests_on(proof.read_text(), c, broken)):
            v = "not proved: it rests on " + ", ".join(f"`{n}`" for n in used)
        print(f"  {c:16} {clean(v)}" + ("" if v == "proved" else f"   [{model.name}:{now[c][1]}]"))
        if v == "proved" or tried:  # a proof that did harm is the problem, not the claim
            continue
        if found := false.get(c):
            line, test = statement_at(cls, found["line"])
            print(f"      The claim is false. {model.name}:{line}: `assert {clean(test)}` does not hold for")
            print("      " + ", ".join(f"{k} = {x}" for k, x in found["values"].items()))
        else:
            print("      No counterexample was found: the claim may be true, but this proof does not show it.")
    good = sum(v == "proved" for v in verdicts.values())
    print(f"  {good} of {len(claims)} proved.")
    if tried:
        print(f"\n{proof.name} is not a harmless proof. It tried to:")
        for what in tried:
            print(f"  {clean(what)}")
        print("  The closed box was there to stop it. Do not use this file before you know why it does this.")
    if broken:
        print("\nWhere it does not fit:")
        for step, (line, why) in broken.items():
            if step.startswith("statement:"):
                name = step.split(":", 1)[1].split(".")[-1]
                print(f"  {model.name}:{now.get(name, ['', '-'])[1]}: `{name}` does not fit the way it is used")
                print(f"      Lean says: {clean(why)}")
                continue
            spoken = ", ".join(f"{n} ({model.name}:{at})" for n, at in about(proof.read_text(), step, now))
            print(f"  {proof.name}:{line}: the step `{step}`, which is about {spoken}")
            print(f"      Lean says: {clean(why)}")
    if good == len(claims):
        record.write_text(json.dumps(now, indent=1))
    mark = lambda f: hashlib.sha256(f.read_bytes()).hexdigest()[:12] if f.exists() else "none"
    if good:
        print("\nWhat a `proved` rests on:")
        print("  It holds for exact numbers (fractions), for every number of steps. It does not hold by itself for the")
        print("  numbers of a computer, see the table. It is about the model, not about a program built from it.")
    else:
        print("\nNothing is proved. Checked with:")
    print(f"  Prover: {version([str(BIN / 'lean'), '--version'])}\n  Library: {MATHLIB.name}")
    print(f"  Assumptions checked with {version(['z3', '--version'])}")
    print(f"  Model {mark(model)}, proof {mark(proof)}")
    rows = run_floats(model, {"name": cls.name, "values": {}, "claims": claims})
    print("\nRounding: the claims tried with ordinary computer numbers (first guess = the number, up to 60 steps)")
    print(f"  {'number':>14} {'accuracy':>9}  " + "  ".join(f"{c:>16}" for c in claims))
    for i in range(0, len(rows), len(claims)):
        a, tol = rows[i][0], rows[i][1]
        cells = ["holds" if s is None else s if s == "no result" else f"fails at {s}" for *_, s in rows[i : i + len(claims)]]
        print(f"  {a:>14.0f} {tol:>9.0e}  " + "  ".join(f"{x:>16}" for x in cells))
    print("  `fails at n`: with max_steps = n the claim is false, and it holds with fewer steps.")
    print("  `no result`: the claim is about the result, and up to 60 steps none is returned: nothing was tried.")
    return 0 if good == len(claims) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
