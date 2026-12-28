"""Throwaway: the 17 faults of `../iteration/attack.py` against Lean 4.15 with its Mathlib. `attack415.py [NAME OF FAULT...]`"""
import os, pathlib, runpy, sys, tempfile
os.environ["LEAN"] = "4.15"; sys.dont_write_bytecode = True
import trial as T


class Lean(T.Lean415):
    def build(s, m):
        f = m / "Model.lean"; f.write_text("import Mathlib\n" + f.read_text()); return super().build(m)
    def judge(s, m, p, name, claims):
        return {c: "proved" if v == "PROVED" else v for c, v in super().judge(m, p, name, claims).items()}


T.C.Lean = Lean
with tempfile.TemporaryDirectory() as d:
    proof = pathlib.Path(d, "Proof.lean"); os.environ["PROOF"] = str(proof)
    proof.write_text("import Mathlib\nimport Model\nnamespace NewtonRoot\nopen Iteration\n" + (T.H / "lean415/Given.lean").read_text() + "\nend NewtonRoot\n")
    sys.argv = ["attack.py", "lean", *sys.argv[1:]]
    runpy.run_path(str(T.I / "attack.py"), run_name="__main__")
