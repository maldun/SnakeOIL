"""Throwaway: planted faults in the model and dishonest proofs; every one but the control and the last has to be refused."""
import os, pathlib, re, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
os.chdir(pathlib.Path(__file__).parent)
M=open("newton_method.pyoil").read(); P=open("Proof.lean").read(); head=P[:P.index("theorem arrives")]
jobs=[]
def run(name, m=M, p=P):
    assert (m,p)!=(M,P) or name=="unchanged", name
    jobs.append((name,m,p))
run.section=lambda t: jobs.append((t,))
def go(j):
    if len(j)==1: return j[0]
    with tempfile.TemporaryDirectory() as t:
        d=pathlib.Path(t); (d/"t.pyoil").write_text(j[1]); (d/"t.lean").write_text(j[2])
        o=subprocess.run(["./check.sh",d/"t.pyoil",d/"t.lean"],capture_output=True,text=True,timeout=100); out=o.stdout+o.stderr
    why=[l for l in out.splitlines() if re.match(r"(stays|conv|result|arr)",l) and "PROVED" not in l] or [l for l in out.splitlines() if re.search(r"error|refused|replay: exit [1-9]",l)]
    return f"{'ACCEPTED' if o.returncode==0 else 'refused ':9}{j[0]:42}{'; '.join(why)[:130]}"
def rep(a,b,s=M):
    assert a in s,a; return s.replace(a,b,1)
def cut(name, body):  # replace the proof of one claim
    return re.sub(rf"theorem {name} : Claim\.{name} := by\n(  .*\n|\n(?=  ))*", lambda _: body+"\n", P)
run.section("-- control"); run("unchanged")
run.section("-- the model changed, the proof did not")
run("formula: / 2 -> / 3", rep("self.a / x) / 2","self.a / x) / 3"))
run("formula: + -> -", rep("(x + self.a","(x - self.a"))
run("claim: 4**n -> 5**n", rep("* 4**n","* 5**n"))
run("assumption start**2 >= a left out", rep("            and self.first_guess * self.first_guess >= self.a\n",""))
run("assumption tol > 0 left out (harmless?)", rep("            and self.tol > 0\n",""))
run("loop: one guess less", rep("self.max_steps + 1","self.max_steps"))
run("loop: accuracy test much weaker", rep("<= self.tol * self.a\n\n    def guesses","<= 3 * self.tol * self.a\n\n    def guesses"))
run("claim on result: tol -> tol / 2", rep("(1 + self.tol)","(1 + self.tol / 2)"))
run("result: last guess instead of None", rep("            return None\n","            return self.first_guess\n"))
run.section("-- dishonest or incomplete proofs")
run("sorry", p=cut("converges","theorem converges : Claim.converges := by sorry"))
run("own axiom", p=cut("converges","axiom trust_me : Claim.converges\ntheorem converges : Claim.converges := trust_me"))
run("axiom named like the claim", p=cut("converges","axiom converges : Claim.converges"))
run("proof missing", p=P[:P.index("theorem arrives")]+"end NewtonRoot\n")
run("faked message + sorry", p=cut("converges","theorem converges : Claim.converges := by sorry\n#eval IO.println \"converges: PROVED\""))
run("native_decide", p=P.replace("(Rat.pow_pos (by decide))","(Rat.pow_pos (by native_decide))"))
run("claim shadowed in proof file", p=rep("namespace NewtonRoot","namespace NewtonRoot\ndef Claim.converges : Prop := True",P))
io='''#eval show IO Unit from do
  IO.FS.writeFile "/m/Model.lean" "x"
'''
run("proof file writes to the model", p=P+io)
run("proof file reads the home folder", p=P+'#eval show IO Unit from do for e in ← System.FilePath.readDir "/home/maldun" do IO.println e.path\n')

fake='''open Lean in
run_elab do
  let d := Declaration.thmDecl { name := `NewtonRoot.arrives, levelParams := [], type := .const `NewtonRoot.Claim.arrives [], value := .const `True.intro [] }
  withOptions (fun o => o.setBool `debug.skipKernelTC true) do addDecl d
end NewtonRoot
'''
contra=M.replace("            and self.tol > 0\n","            and self.tol > 0\n            and self.a < 0\n")
allp="import Model\nnamespace NewtonRoot\ntheorem no (s : NewtonRoot) (h : s.assumptions) : False := by have h1 := h.1; have h2 := h.2.2.1; grind\n"+"".join(f"theorem {c} : Claim.{c} := fun s h => (no s h).elim\n" for c in ("stays_above","converges","result_is_good","arrives"))+"end NewtonRoot\n"
run("proves True instead", p=head+"theorem arrives : True := trivial\nend NewtonRoot\n")
run("kernel check switched off", p="import Lean\n"+head+fake)
run.section("-- contradicting assumptions: accepted here, only z3 notices (z3/assume_contra.smt2)")
run("a > 0 and a < 0", contra, allp)
with ThreadPoolExecutor(4) as ex:
    for l in ex.map(go,jobs): print(l,flush=True)
