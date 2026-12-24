"""Throwaway: asks a writer (any command, see writers/) for proofs and lets the check of `../iteration/` judge them.
   trial.py NAME "COMMAND" ATTEMPTS ROUNDS PARALLEL [TASK...]   answers and verdicts go to results/<NAME>/"""
import json, os, pathlib, re, subprocess, sys, tempfile, time
H = pathlib.Path(__file__).resolve().parent; I = H.parent / "iteration"; sys.path.insert(0, str(I)); sys.dont_write_bytecode = True
import check as C
TP = pathlib.Path(os.environ["PROVER_LIBS"]) if "PROVER_LIBS" in os.environ else pathlib.Path(subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=H, capture_output=True, text=True).stdout.strip()).parent / "third_party"  # PROVER_LIBS: a copy on a faster disk
ML = TP / "mathlib"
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
STYLE = os.environ.get("TASK_STYLE", "")
def task_text(t, last=None):
    """The same words for every model; the form is the one Goedel-Prover-V2 was trained with."""
    p = ("Complete the following Lean 4 code:\n\n```lean4\n" + statement(t) + "\n```\n\nBefore producing the Lean 4 code to formally prove the given theorem, provide a detailed proof plan outlining the main proof steps and strategies.\n"
         "The plan should highlight key ideas, intermediate lemmas, and proof structures that will guide the construction of the final formal proof.")
    again = f"\n\nAn earlier attempt was refused.\n\n```lean4\n{(last[0] or '')[:9000]}\n```\n\nReason:\n{last[1][:2500]}\n\nCorrect it. Give the complete Lean 4 code again." if last else ""
    if STYLE == "code":  # the model card of Goedel-Code-Prover; its system message is in the upload
        return "Formal Problem:\n" + statement(t) + again
    if STYLE == "kimina":  # the model card of Kimina-Prover; run_all.sh sets its system message
        return "Think about and solve the following problem step by step in Lean 4.\n# Problem: Prove the theorem.\n# Formal statement:\n```lean4\n" + statement(t) + "\n```\n" + again
    if STYLE == "oprover":  # the template of its paper, appendix B; nothing is retrieved here
        return ("**Current Task:**\nComplete the following Lean 4 code:\n```lean4\n" + statement(t) + "\n```\n\nBefore producing the Lean 4 proof, first provide a concise proof plan\nsummarizing the intended strategy, key lemmas, and proof structure.\n"
                "If a previous attempt and Lean feedback are provided, revise the proof\naccordingly.\n\nReference theorems and proofs:\n\n\nPrevious Failed Attempt:\n" + ((last[0] or "")[:9000] if last else "") + "\n\nLean Feedback:\n" + (last[1][:2500] if last else "") + "\n")
    if last: p += f"\n\nAn earlier attempt was refused.\n\n```lean4\n{(last[0] or '')[:9000]}\n```\n\nReason:\n{last[1][:2500]}\n\nCorrect it. Give the complete Lean 4 code again."
    return p
def ask(writer, t, seed, last=None):
    """A writer is any command: task on stdin, answer on stdout."""
    r = subprocess.run([*writer.split(), str(seed)], input=task_text(t, last), capture_output=True, text=True, timeout=1600, cwd=H)
    return (r.stdout if r.returncode == 0 else ""), r.stderr.strip()[-200:]
KEY = r"(?:@\[[^\]]*\]\s*)?(?:private |protected |noncomputable )*(theorem|lemma|def|abbrev|structure|instance|namespace|end|open|import|set_option|variable|section|example|axiom|#\w+)\b\s*([\w.'’₀-₉]*)"
def blocks(answer):
    """The code blocks of an answer, read line by line: a closing fence must not be taken for an opening one."""
    out, cur = [], None
    for l in answer.splitlines():
        if l.lstrip().startswith("```"):
            if cur is None: cur = [l.strip()[3:]]
            else: out.append(cur); cur = None
        elif cur is not None: cur.append(l)
    return ["\n".join(c[1:]) for c in out if c[0].strip().lower() in ("", "lean", "lean4")]
def own_parts(answer, known):
    """Only what the model added: definitions and theorems we gave it are never taken from the answer."""
    b = [x for x in blocks(answer) if re.search(r"^\s*(?:@\[.*\]\s*)?(?:theorem|lemma)\b", x, re.M)]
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
        return C.box(["lean", "-o", "Proof.olean", "Proof.lean"], m, p, {"LEAN_PATH": s.path("/m")}, [ML], 170)
    def replay(s, m, p): return C.sh(["leanchecker", "Proof"], p, {"LEAN_PATH": s.path(m, p)}, 170)
    def judge(s, m, p, name, claims):
        _, o = C.sh(["lean", "--run", str(I / "lean/Judge.lean"), name, *claims], p, {"LEAN_PATH": s.path(m, p)}, 170)
        got = dict(l.split(": ", 1) for l in o.splitlines() if ": " in l); return {c: got.get(c, "no answer: " + o[-200:]) for c in claims}
def errors(o, proof):
    """Only errors, each with the line it is about: the writer does not know our line numbers, and our warnings are not its business."""
    lines, out = proof.splitlines(), []
    for b in re.split(r"^(?=Proof\.lean:\d+:\d+: )", o, flags=re.M):
        if m := re.match(r"Proof\.lean:(\d+):\d+: error(?:\([\w.]+\))?: (.*)", b, re.S): out.append(f"{m[2].strip()[:600]}\n  at the line: {lines[int(m[1]) - 1].strip()}" if int(m[1]) <= len(lines) else m[2].strip()[:600])
    return "\n".join(out)[:1800] or o[-600:]
OLD = os.environ.get("LEAN") == "4.15"  # judge with the version most open models were trained with
BIN, ML15 = TP / "lean-4.15.0/bin", TP / "mathlib-4.15.0"
class Lean415(Lean):
    LIBS = [ML15 / ".lake/build/lib", *sorted(ML15.glob(".lake/packages/*/.lake/build/lib"))]
    def path(s, *more): return ":".join([*map(str, more), *map(str, s.LIBS)])
    def build(s, m):
        for x in ("Iteration", "Model"):
            r, o = C.sh([str(BIN / "lean"), "-o", f"{x}.olean", f"{x}.lean"], m, {"LEAN_PATH": s.path(".")}, 170)
            if r: return o
    def compile(s, m, p): return C.box([str(BIN / "lean"), "-o", "Proof.olean", "Proof.lean"], m, p, {"LEAN_PATH": s.path("/m")}, [ML15, BIN.parent], 170)
    def replay(s, m, p): return 0, ""  # done by its judge
    def judge(s, m, p, name, claims):
        _, o = C.sh([str(BIN / "lean"), "--run", str(H / "lean415/Judge.lean"), name, *claims], p, {"LEAN_PATH": s.path(m, p), "PATH": f"{BIN}:/usr/bin"}, 170)
        got = dict(l.split(": ", 1) for l in o.splitlines() if ": " in l); return {c: got.get(c, "no answer: " + o[-200:]) for c in claims}
HINTS = json.loads((H / "renamed.json").read_text()) if os.environ.get("HINTS") else {}
def hints(v):
    """The mapping, only for the names this refusal is about."""
    names = dict.fromkeys(re.findall(r"[Uu]nknown (?:identifier|constant) `([^`]+)`", v))
    return "".join(f"\nHint: `{n}` no longer exists in Mathlib. It was replaced by `{HINTS[n]}`." for n in names if n in HINTS)
def verdict(t, own, keep=None):
    """Puts the model's part behind our own definitions and proofs, then all five checks."""
    if own is None: return "no Lean code in the answer"
    PROVED = (H / "lean415/Given.lean").read_text() + "end NewtonRoot\n" if OLD else globals()["PROVED"]
    if t in STEP:
        model = "theorem_only"; m_text = f"def NewtonRoot.Claim.{t} : Prop := ∀ (a x : Rat), a > 0 → x > 0 → " + ("x * x ≥ a → " if "shrinks" in t else "") + STEP[t].split(":\n")[1].replace("ℚ", "Rat") + "\n"
        proof = HEAD % "import Aesop\nimport Model" + own + f"\nnamespace NewtonRoot\ntheorem {t} : Claim.{t} := _root_.{t}\nend NewtonRoot\n"
    else:
        m_text = gen; before = ORDER[:ORDER.index(t)]
        given = "".join(f"theorem {c} : {claim[c]} := Given.{c}\n" for c in before)
        body = PROVED[PROVED.index("theorem above" if OLD else "theorem sq_nonneg"):PROVED.rindex("end NewtonRoot")]
        cut = body.index(f"theorem {t} ") if t != "stays_above" else body.index("theorem all_above")
        ours = re.sub(r"^theorem (%s) :" % "|".join(before or ["-"]), r"theorem Given.\1 :", body[:cut], flags=re.M).replace("stays_above s", "Given.stays_above s").replace("converges s", "Given.converges s")
        proof = ("import Mathlib\nimport Aesop\nimport Model\nnamespace NewtonRoot\nsection\nopen Iteration\n" + ours + given + "end\nend NewtonRoot\nset_option maxHeartbeats 400000\nopen BigOperators Real Nat Topology Rat\nnamespace NewtonRoot\nopen Iteration\nnamespace FromModel\n"
                 + own + f"\nend FromModel\ntheorem {t} : Claim.{t} := FromModel.{t}\nend NewtonRoot\n")
    if OLD: m_text = "import Mathlib\n" + m_text
    v = Lean415() if OLD else Lean()
    with tempfile.TemporaryDirectory(dir=H) as d:
        m, p = pathlib.Path(d, "m"), pathlib.Path(d, "p"); m.mkdir(); p.mkdir()
        (m / "Iteration.lean").write_text((I / "lean/Iteration.lean").read_text()); (m / "Model.lean").write_text(m_text); (p / "Proof.lean").write_text(proof)
        if keep: keep.write_text(proof)
        if o := v.build(m): return "OUR model does not compile: " + o[:300]
        r, o = v.compile(m, p)
        if r: return "does not compile: " + errors(o, proof)
        if v.replay(m, p)[0]: return "second check failed"
        return v.judge(m, p, "NewtonRoot", [t])[t]
def one(writer, t, seed, out, rounds):
    """One attempt with corrections: after a refusal the writer gets its proof and the reason once more."""
    f = out / f"{t}.{seed}.json"
    if f.exists(): return json.loads(f.read_text())
    known = ({"seq", "forLoop", "returned", "finds", "above", "shrinks", *ORDER} - {t}) | {"assumptions", "next_guess", "good_enough", "result", "NewtonRoot"}
    last, log = None, []
    for r in range(1, rounds + 1):
        saved, note = out / f"{t}.{seed}.{r}.answer.md", out / f"{t}.{seed}.{r}.info"
        if saved.exists() and note.exists(): a = saved.read_text(); sec, info = json.loads(note.read_text())  # an answer once given is never asked for again
        else:
            t0 = time.time(); a, info = ask(writer, t, seed, last); sec = round(time.time() - t0)
        if not a: return print(f"{t:18}{seed}.{r} WRITER FAILED, not counted: {info}", flush=True)
        saved.write_text(a); note.write_text(json.dumps([sec, info])); own = own_parts(a, known)
        for _ in range(2):  # the first check after loading a model may only be slow because Mathlib has left the memory
            try: v = verdict(t, own, out / f"{t}.{seed}.{r}.lean"); break
            except subprocess.TimeoutExpired: v = "does not compile: took longer than 170 s"
        log.append({"round": r, "verdict": v, "seconds": sec, "info": info}); last = (own, v[:1500] + hints(v))
        print(f"{t:18}{seed}.{r} {v.splitlines()[0][:100]:102}{sec:5}s {info}", flush=True)
        if v == "PROVED": break
    f.write_text(json.dumps({"task": t, "seed": seed, "log": log}, indent=1)); return log
if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor
    name, writer, n, rounds, par = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]); tasks = sys.argv[6:] or [*STEP, *ORDER]
    out = H / "results" / name; out.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(par) as x: list(x.map(lambda j: one(writer, j[1], j[0], out, rounds), [(k, t) for k in range(1, n + 1) for t in tasks]))
