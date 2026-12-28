"""Throwaway: the same faults for every prover; only the controls may pass. `attack.py lean|rocq`"""
import os, pathlib, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from check import check
os.chdir(pathlib.Path(__file__).parent); pv = sys.argv[1]; ext = {"lean": "lean", "rocq": "v"}[pv]
M, W, P = open("newton_for.pyoil").read(), open("newton_while.pyoil").read(), open(os.environ.get("PROOF", f"{pv}/Proof.{ext}")).read()
def rep(a, b, s=M): assert s.count(a) >= 1, a; return s.replace(a, b, 1)
cut = P[:P.index("theorem arrives" if pv == "lean" else "Theorem arrives")]
end = "\nend NewtonRoot\n" if pv == "lean" else "\n"
bad = {"lean": {"gap": "theorem arrives : Claim.arrives := by sorry", "own axiom": "axiom t : Claim.arrives\ntheorem arrives : Claim.arrives := t", "missing": "", "proves True": "theorem arrives : True := trivial",
  "kernel check off": "open Lean in\nrun_elab do\n  let d := Declaration.thmDecl { name := `NewtonRoot.arrives, levelParams := [], type := .const `NewtonRoot.Claim.arrives [], value := .const `True.intro [] }\n  withOptions (fun o => o.setBool `debug.skipKernelTC true) do addDecl d"},
 "rocq": {"gap": "Theorem arrives : Claim_arrives. Admitted.", "own axiom": "Axiom t : Claim_arrives.\nDefinition arrives : Claim_arrives := t.", "missing": "", "proves True": "Definition arrives : True := I.",
  "kernel check off": "Unset Guard Checking.\nFixpoint arrives (n : nat) {struct n} : Claim_arrives := arrives n.\nDefinition u := arrives 0.\nEnd X.\nDefinition arrives := X.u."}}[pv]
jobs = [("control: for", M, P), ("control: while", W, P),
 ("formula / 3", rep("self.a / x) / 2", "self.a / x) / 3"), P), ("formula / 3, while", rep("self.a / x) / 2", "self.a / x) / 3", W), P), ("claim 5**n", rep("4**n", "5**n"), P),
 ("assumption left out", rep("            and self.first_guess * self.first_guess >= self.a\n", ""), P), ("weaker accuracy test", rep("<= self.tol * self.a\n\n", "<= 3 * self.tol * self.a\n\n"), P),
 ("claim: tol / 2", rep("(1 + self.tol)", "(1 + self.tol / 2)"), P), ("max_steps may be negative", rep("            and self.max_steps >= 0\n", ""), P),
 ("last guess returned", rep("        return None\n", "        return x\n"), P), ("another formula in the step", rep("step=self.next_guess", "step=self.good_enough"), P), ("begins elsewhere", rep("first=self.first_guess", "first=self.a"), P), ("while: next forgotten", rep("            x = next(guesses, None)\n", "            pass\n", W), P), ("while: next without None", rep("x = next(guesses, None)", "x = next(guesses)", W), P)]
for k, v in bad.items():
    if k == "kernel check off" and pv == "rocq": v = "Module X.\n" + v
    jobs.append((k, M, ("import Lean\n" if pv == "lean" and "run_elab" in v else "") + cut + v + end))
if len(sys.argv) > 2: jobs = [j for j in jobs if j[0] in sys.argv[2:]]
def go(j):
    with tempfile.TemporaryDirectory() as t:
        d = pathlib.Path(t); (d / "m.pyoil").write_text(j[1]); (d / "p").write_text(j[2]); r = check(pv, d / "m.pyoil", d / "p")
    no = {k: v for k, v in r.items() if v != "proved"}
    return f"{pv} {'refused ' if no else 'ACCEPTED'} {j[0]:26}" + (f"{len(no)}/4  {list(no)[-1]}: {list(no.values())[-1]}"[:150] if no else "")
with ThreadPoolExecutor(3) as x:
    for l in x.map(go, jobs): print(l, flush=True)
