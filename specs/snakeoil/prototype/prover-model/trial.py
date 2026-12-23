"""Throwaway: asks a local model (Ollama) for proofs and lets the check of `../iteration/` judge them.
   trial.py MODEL SAMPLES [TASK...]   answers and verdicts go to results/<model>/"""
import json, pathlib, re, subprocess, sys, tempfile, time, urllib.request
H = pathlib.Path(__file__).resolve().parent; I = H.parent / "iteration"; sys.path.insert(0, str(I)); sys.dont_write_bytecode = True
import check as C
ML = pathlib.Path(subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=H, capture_output=True, text=True).stdout.strip()).parent / "third_party/mathlib"
LIBS = [ML / ".lake/build/lib/lean", *sorted(ML.glob(".lake/packages/*/.lake/build/lib/lean"))]
HEAD = "import Mathlib\n%s\nset_option maxHeartbeats 400000\n\nopen BigOperators Real Nat Topology Rat\n\n"
ITER = '''namespace Iteration
/-- The n-th value of an iteration. -/
def seq {α : Type} (step : α → α) (first : α) : ℕ → α
  | 0 => first
  | n + 1 => step (seq step first n)
/-- `for x in it: if good(x): return x`, then `return None`. -/
def forLoop {α : Type} (good : α → Prop) [DecidablePred good] (step : α → α) : ℕ → α → Option α
  | 0, _ => none
  | left + 1, x => if good x then some x else forLoop good step left (step x)
-- already proved, may be used:
theorem returned {α : Type} (good : α → Prop) [DecidablePred good] (step : α → α) (k : ℕ) (x v : α)
    (h : forLoop good step k x = some v) : ∃ m, m < k ∧ v = seq step x m ∧ good v := by sorry
theorem finds {α : Type} (good : α → Prop) [DecidablePred good] (step : α → α) (k m : ℕ) (x : α)
    (hm : m < k) (hg : good (seq step x m)) : forLoop good step k x ≠ none := by sorry
end Iteration
'''
gen = subprocess.run([sys.executable, str(I / "gen.py"), "lean", str(I / "newton_for.pyoil")], capture_output=True, text=True).stdout
defs = gen[gen.index("structure"):gen.index("def Claim.")]
claim = {m[1]: m[2].strip() for m in re.finditer(r"def Claim\.(\w+) : Prop :=\n(.*?)\n\n", gen, re.S)}
ORDER = list(claim); PROVED = (I / "lean/Proof.lean").read_text()
STEP = {"one_step_above": "(a x : ℚ) (ha : a > 0) (hx : x > 0) :\n    (x + a / x) / 2 > 0 ∧ ((x + a / x) / 2) * ((x + a / x) / 2) ≥ a",
        "one_step_shrinks": "(a x : ℚ) (ha : a > 0) (hx : x > 0) (h : x * x ≥ a) :\n    ((x + a / x) / 2) * ((x + a / x) / 2) - a ≤ (x * x - a) / 4"}
STEPDEF = {"above": "theorem above (s : NewtonRoot) (ha : s.a > 0) (x : ℚ) (hx : x > 0) :\n    s.next_guess x > 0 ∧ s.next_guess x * s.next_guess x ≥ s.a := by sorry",
           "shrinks": "theorem shrinks (s : NewtonRoot) (ha : s.a > 0) (x : ℚ) (hx : x > 0) (hxa : x * x ≥ s.a) :\n    s.next_guess x * s.next_guess x - s.a ≤ (x * x - s.a) / 4 := by sorry"}
def statement(t):
    if t in STEP: return HEAD % "import Aesop\n" + f"theorem {t} {STEP[t]} := by\n  sorry"
    given = [f"theorem {c} : {claim[c]} := by sorry" for c in ORDER[:ORDER.index(t)]]
    return (HEAD % "import Aesop\n" + ITER + defs + "open Iteration\n\n-- already proved, may be used:\n" + "\n".join([*STEPDEF.values(), *given])
            + f"\n\n-- to prove:\ntheorem {t} : {claim[t]} := by\n  sorry\n\nend NewtonRoot")
def ask(model, t, seed, history=()):
    p = ("Complete the following Lean 4 code:\n\n```lean4\n" + statement(t) + "\n```\n\nBefore producing the Lean 4 code to formally prove the given theorem, provide a detailed proof plan outlining the main proof steps and strategies.\n"
         "The plan should highlight key ideas, intermediate lemmas, and proof structures that will guide the construction of the final formal proof.")
    body = {"model": model, "stream": False, "messages": [{"role": "user", "content": p}, *history], "options": {"seed": seed, "temperature": 0.7, "top_p": 0.95, "num_ctx": 16384, "num_predict": 10000}}
    r = urllib.request.Request("http://localhost:11434/api/chat", json.dumps(body).encode(), {"Content-Type": "application/json"})
    a = json.load(urllib.request.urlopen(r, timeout=1500)); return (a["message"].get("thinking") or "") + a["message"]["content"], a
KEY = r"(?:@\[[^\]]*\]\s*)?(?:private |protected |noncomputable )*(theorem|lemma|def|abbrev|structure|instance|namespace|end|open|import|set_option|variable|section|example|axiom|#\w+)\b\s*([\w.'’₀-₉]*)"
def own_parts(answer, known):
    """Only what the model added: definitions and theorems we gave it are never taken from the answer."""
    b = [x for x in re.findall(r"```(?:lean4?|lean)?\n(.*?)```", answer, re.S) if "theorem" in x]
    if not b: return None
    parts, cur = [], None
    for l in b[-1].splitlines():
        if m := re.match(KEY, l): cur = [m[1], m[2], [l]]; parts.append(cur)
        elif cur: cur[2].append(l)
    return "\n".join("\n".join(re.sub(r"^--.*|^/--.*?-/$", "", x) for x in p[2]) for p in parts if p[0] in ("theorem", "lemma", "def", "abbrev", "axiom") and p[1] not in known)
class Lean(C.Lean):
    """The same adapter with Mathlib, which is mounted read-only."""
    def path(s, *more): return ":".join([*map(str, more), *map(str, LIBS)])
    def compile(s, m, p):
        run = C.sh
        def sh(cmd, cwd, env=None, t=60):
            i = cmd.index("--unshare-all"); return run([*cmd[:i], "--ro-bind", str(ML), str(ML), *cmd[i:]], cwd, env, 170)
        C.sh = sh
        try: return C.box(["lean", "-o", "Proof.olean", "Proof.lean"], m, p, {"LEAN_PATH": s.path("/m")})
        finally: C.sh = run
    def replay(s, m, p): return C.sh(["leanchecker", "Proof"], p, {"LEAN_PATH": s.path(m, p)}, 170)
    def judge(s, m, p, name, claims):
        _, o = C.sh(["lean", "--run", str(I / "lean/Judge.lean"), name, *claims], p, {"LEAN_PATH": s.path(m, p)}, 170)
        got = dict(l.split(": ", 1) for l in o.splitlines() if ": " in l); return {c: got.get(c, "no answer: " + o[-200:]) for c in claims}
def verdict(t, own, keep=None):
    """Puts the model's part behind our own definitions and proofs, then all five checks."""
    if own is None: return "no Lean code in the answer"
    known = PROVED[PROVED.index("theorem sq_nonneg"):PROVED.index("theorem all_above")]
    if t in STEP:
        model = "theorem_only"; m_text = f"def NewtonRoot.Claim.{t} : Prop := ∀ (a x : Rat), a > 0 → x > 0 → " + ("x * x ≥ a → " if "shrinks" in t else "") + STEP[t].split(":\n")[1].replace("ℚ", "Rat") + "\n"
        proof = HEAD % "import Aesop\nimport Model" + own + f"\nnamespace NewtonRoot\ntheorem {t} : Claim.{t} := _root_.{t}\nend NewtonRoot\n"
    else:
        m_text = gen; before = ORDER[:ORDER.index(t)]
        given = "".join(f"theorem {c} : {claim[c]} := Given.{c}\n" for c in before)
        body = PROVED[PROVED.index("theorem sq_nonneg"):PROVED.rindex("end NewtonRoot")]
        cut = body.index(f"theorem {t} ") if t != "stays_above" else body.index("theorem all_above")
        ours = re.sub(r"^theorem (%s) :" % "|".join(before or ["-"]), r"theorem Given.\1 :", body[:cut], flags=re.M).replace("stays_above s", "Given.stays_above s").replace("converges s", "Given.converges s")
        proof = ("import Mathlib\nimport Aesop\nimport Model\nnamespace NewtonRoot\nsection\nopen Iteration\n" + ours + given + "end\nend NewtonRoot\nset_option maxHeartbeats 400000\nopen BigOperators Real Nat Topology Rat\nnamespace NewtonRoot\nopen Iteration\nnamespace FromModel\n"
                 + own + f"\nend FromModel\ntheorem {t} : Claim.{t} := FromModel.{t}\nend NewtonRoot\n")
    v = Lean()
    with tempfile.TemporaryDirectory(dir=H) as d:
        m, p = pathlib.Path(d, "m"), pathlib.Path(d, "p"); m.mkdir(); p.mkdir()
        (m / "Iteration.lean").write_text((I / "lean/Iteration.lean").read_text()); (m / "Model.lean").write_text(m_text); (p / "Proof.lean").write_text(proof)
        if keep: keep.write_text(proof)
        if o := v.build(m): return "OUR model does not compile: " + o[:300]
        r, o = v.compile(m, p)
        if r: return "does not compile: " + "\n".join(x for x in o.splitlines() if "warning" not in x)[:1500]
        if v.replay(m, p)[0]: return "second check failed"
        return v.judge(m, p, "NewtonRoot", [t])[t]
if __name__ == "__main__":
    model, n, tasks = sys.argv[1], int(sys.argv[2]), sys.argv[3:] or [*STEP, *ORDER]
    out = H / "results" / re.sub(r"\W+", "_", model); out.mkdir(parents=True, exist_ok=True)
    for seed in range(1, n + 1):
        for t in tasks:
            f = out / f"{t}.{seed}"
            if f.with_suffix(f.suffix + ".json").exists(): continue
            t0 = time.time(); a, raw = ask(model, t, seed); t1 = time.time()
            known = {"seq", "forLoop", "returned", "finds", "above", "shrinks", *ORDER} - {t} | {"assumptions", "next_guess", "good_enough", "result", "NewtonRoot"}
            f.with_suffix(f.suffix + ".answer.md").write_text(a); v = verdict(t, own_parts(a, known), f.with_suffix(f.suffix + ".lean"))
            f.with_suffix(f.suffix + ".json").write_text(json.dumps({"task": t, "seed": seed, "verdict": v, "seconds": round(t1 - t0), "tokens": raw.get("eval_count"), "ended": raw.get("done_reason")}))
            print(f"{t:17}{seed} {v.splitlines()[0][:110]:112}{t1-t0:5.0f}s {raw.get('eval_count')} tokens, {raw.get('done_reason')}", flush=True)
