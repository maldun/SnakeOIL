"""Throwaway: does `newton_root.sysml` calculate the same as the Python model? Guesses, result and claims, with floats (Python 3.12)."""
import importlib.machinery, importlib.util, pathlib, re, subprocess, sys, tempfile

H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parent / "stub")); sys.dont_write_bytecode = True
loader = importlib.machinery.SourceFileLoader("newton_for", str(H.parent / "newton_for.pyoil"))
module = importlib.util.module_from_spec(importlib.util.spec_from_loader("newton_for", loader))
sys.modules["newton_for"] = module; loader.exec_module(module)
CLAIMS = ("stays_above", "converges", "result_is_good", "arrives")


def holds(o, claim):
    try: getattr(o, claim)(); return True
    except AssertionError: return False


def value(text):
    found = re.findall(r"Literal(\w+) (\S+)", text)
    return [v == "true" if k == "Boolean" else float(v) for k, v in found] if "ERROR" not in text else text


cases, queries, expected = ["package cases {", "    private import newton_root::*;"], [], []
for a in (2.0, 3.0, 2e10):
    for tol in (1e-2, 1e-17):
        for n in (0, 3, 6):
            name = f"c{len(cases) - 2}"
            cases.append(f"    part {name} : NewtonRoot {{ in :>> a = {a!r}; in :>> first_guess = {a!r}; in :>> tol = {tol!r}; in :>> max_steps = {n}; }}")
            o = module.NewtonRoot(a=a, first_guess=a, tol=tol, max_steps=n); r = o.result()
            for q, e in [("guesses", list(o.guesses)), ("root", [] if r is None else [r]), *((f"{c}.claim()", [holds(o, c)]) for c in CLAIMS)]:
                queries.append(f"cases|{name}.{q}"); expected.append((f"a={a} tol={tol} max_steps={n} {q}", e))
with tempfile.TemporaryDirectory() as t:
    p = pathlib.Path(t); (p / "cases.sysml").write_text("\n".join([*cases, "}"])); (p / "q.txt").write_text("\n".join(queries))
    out = subprocess.run([H / "run.sh", p / "q.txt", H / "newton_root.sysml", p / "cases.sysml"], capture_output=True, text=True).stdout
got = dict(l.split(" => ", 1) if " => " in l else (l.removesuffix(" =>"), "") for l in out.splitlines() if l.startswith("cases|"))
bad = [(e, got.get(q, "no answer")) for q, e in zip(queries, expected) if q not in got or value(got[q]) != e[1]]
print("\n".join(l for l in out.splitlines() if l.startswith("==") or l.startswith(("ERROR", "WARNING"))))
for (what, e), g in bad: print("DIFFERENT", what, "| Python", e, "| SysML", g[:200])
false = sum(e == [False] for _, e in expected)
print(f"{len(queries) - len(bad)} of {len(queries)} the same; {false} of the claims are false in Python (rounding), {sum(e == [] for _, e in expected)} runs without a result")
sys.exit(bool(bad))
