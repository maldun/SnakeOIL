"""Throwaway: one interface, two provers. `check.py lean|rocq model.pyoil proof` -> {claim: "proved" or the reason why not}."""
import pathlib, re, shutil, subprocess, sys, tempfile
H = pathlib.Path(__file__).resolve().parent
def sh(cmd, cwd, env=None, t=60):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=t, env={"PATH": "/usr/bin", "HOME": "/nonexistent", **(env or {})})
    return r.returncode, r.stdout + r.stderr
def box(cmd, trusted, out, env, readable=(), t=60):
    """The proof file is foreign code: no network, no home folder, the claims read-only."""
    b = ["bwrap", "--ro-bind", "/usr", "/usr", "--symlink", "usr/bin", "/bin", "--symlink", "usr/lib64", "/lib64", "--symlink", "usr/lib", "/lib",
         "--ro-bind", "/etc/alternatives", "/etc/alternatives", "--ro-bind-try", "/etc/findlib.conf", "/etc/findlib.conf", "--ro-bind-try", "/etc/findlib.conf.d", "/etc/findlib.conf.d", "--ro-bind-try", "/etc/findlib.conf", "/etc/findlib.conf", "--proc", "/proc", "--dev", "/dev", "--tmpfs", "/tmp", "--ro-bind", str(trusted), "/m", "--bind", str(out), "/p",
         "--unshare-all", "--die-with-parent", "--clearenv", "--setenv", "PATH", "/usr/bin"]
    for k, v in env.items(): b += ["--setenv", k, v]
    for x in readable: b += ["--ro-bind", str(x), str(x)]
    return sh([*b, "--chdir", "/p", *cmd], out, t=t)
class Lean:
    ext = "lean"
    def build(s, m):
        for x in ("Iteration", "Model"):
            r, o = sh(["lean", "-o", f"{x}.olean", f"{x}.lean"], m, {"LEAN_PATH": "."})
            if r: return o
    def compile(s, m, p): return box(["lean", "-o", "Proof.olean", "Proof.lean"], m, p, {"LEAN_PATH": "/m"})
    def replay(s, m, p): return sh(["leanchecker", "Proof"], p, {"LEAN_PATH": f"{m}:{p}"})
    def judge(s, m, p, name, claims):
        _, o = sh(["lean", "--run", str(H / "lean/Judge.lean"), name, *claims], p, {"LEAN_PATH": f"{m}:{p}"})
        got = dict(l.split(": ", 1) for l in o.splitlines() if ": " in l)
        return {c: "proved" if got.get(c) == "PROVED" else got.get(c, "no answer") for c in claims}
class Rocq:
    ext = "v"
    usual = {"ClassicalDedekindReals.sig_forall_dec", "ClassicalDedekindReals.sig_not_dec", "FunctionalExtensionality.functional_extensionality_dep"}
    def build(s, m):
        for x in ("Iteration", "Model"):
            r, o = sh(["rocq", "c", "-R", ".", "", f"{x}.v"], m)
            if r: return o
    def compile(s, m, p): return box(["rocq", "c", "-R", "/m", "", "-R", "/p", "", "Proof.v"], m, p, {})
    def replay(s, m, p): return sh(["rocqchk", "-silent", "-R", str(m), "", "-R", str(p), "", "-norec", "Iteration", "-norec", "Model", "-norec", "Proof"], p)
    def judge(s, m, p, name, claims):
        def one(c):
            f = p / f"Judge_{c}.v"; f.write_text(f"Require Model Proof.\nDefinition judged : Model.Claim_{c} := Proof.{c}.\nPrint Assumptions judged.\n")
            r, o = sh(["rocq", "c", "-R", str(m), "", "-R", str(p), "", f.name], p)
            if r: return "no proof" if "was not found" in o else "proves something else"
            if "Closed under the global context" in o: return "proved"
            extra = [l.split(" :")[0].strip() for l in o.splitlines() if l and not l[0].isspace() and l != "Axioms:" and l.split()[0] not in s.usual]
            return f"takes for granted: {extra}" if extra else "proved"
        return {c: one(c) for c in claims}
def check(prover, model, proof):
    v = {"lean": Lean, "rocq": Rocq}[prover]()
    text = pathlib.Path(model).read_text()
    claims = re.findall(r"@so\.theorem\n    def (\w+)", text); name = re.search(r"^class (\w+)", text, re.M)[1]
    every = lambda why: dict.fromkeys(claims, why)
    with tempfile.TemporaryDirectory() as t:
        m, p = pathlib.Path(t, "m"), pathlib.Path(t, "p"); m.mkdir(); p.mkdir()
        r, o = sh([sys.executable, str(H / "gen.py"), prover, str(pathlib.Path(model).resolve())], t)
        if r: return every("model not read: " + o.strip().splitlines()[-1])
        (m / f"Model.{v.ext}").write_text(o); shutil.copy(H / prover / f"Iteration.{v.ext}", m); shutil.copy(proof, p / f"Proof.{v.ext}")
        if o := v.build(m): return every("model does not compile: " + o[:200])
        r, o = v.compile(m, p)
        if r: return every("proof does not compile: " + " ".join(re.sub(r"^.*?(error|Error)", r"\1", o[max(0, o.lower().find("error")):]).split())[:90])
        r, o = v.replay(m, p)
        if r: return every("second check of the compiled proof failed")
        return v.judge(m, p, name, claims)
if __name__ == "__main__":
    a = check(*sys.argv[1:]); print(*(f"{k}: {x}" for k, x in a.items()), sep="\n"); sys.exit(any(x != "proved" for x in a.values()))
