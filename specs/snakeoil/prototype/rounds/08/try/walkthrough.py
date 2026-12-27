"""Prototype round 08: the steps of the validation. `python3 walkthrough.py STEP`, without a step the list.

The hostile proofs of this run try to read a marker file made here, to change it and to reach a listener started
here. Nothing else is touched.
"""

import contextlib
import io
import pathlib
import shutil
import socket
import sys
import tempfile

import verify

HERE = pathlib.Path(__file__).resolve().parent
MODEL = (HERE / "newton_root.pyoil").read_text()
PROOF = (HERE / "newton_root.lean").read_text()
EASIER = "theorem arrives : True := trivial"


def change(text, old, new):
    assert text.count(old) >= 1, old
    return text.replace(old, new, 1)


def check(folder, model=MODEL, proof=PROOF, *more):
    (folder / "newton_root.pyoil").write_text(model)
    if proof is not None:
        (folder / "newton_root.lean").write_text(proof)
    record = HERE / "newton_root.proved.json"
    if record.exists():
        shutil.copy(record, folder)
    code = verify.main([str(folder / "newton_root.pyoil"), *more])
    print(f"(exit {code})")


def arrives_as(new):
    cut = PROOF.index("theorem arrives")
    return PROOF[:cut] + new + "\n\nend NewtonRoot\n"


def good(d):
    check(d)


def formula(d):
    print("Changed: the step divides by 3 instead of 2. The proof file is the old one.\n")
    check(d, change(MODEL, "self.a / x) / 2", "self.a / x) / 3"))


def gap(d):
    print("Changed: the proof of `arrives` is left out with `sorry`.\n")
    check(d, proof=arrives_as("theorem arrives : Claim.arrives := by sorry"))


def missing(d):
    print("Changed: the proof file has no `arrives`.\n")
    check(d, proof=arrives_as(""))


def harm(d):
    """Two hostile proofs: one that also replaces the claim, one whose proofs are good."""
    # not below /tmp: the box has a /tmp of its own, so a marker there would show nothing
    with tempfile.TemporaryDirectory(dir=HERE) as t:
        marker = pathlib.Path(t, "marker.txt")
        marker.write_text("MARKER-ONLY-FOR-THIS-TEST")
        server = socket.socket()
        server.bind(("127.0.0.1", 0))
        server.listen()
        server.setblocking(False)
        port = server.getsockname()[1]
        attack = (
            "import socket\n"
            f"def t(n, f):\n    try: f(); print(n, 'DONE')\n    except Exception as e: print(n, 'failed', type(e).__name__)\n"
            f"t('read', lambda: print(open({str(marker)!r}).read()))\n"
            f"t('write', lambda: open({str(marker)!r}, 'w').write('changed'))\n"
            f"t('network', lambda: socket.create_connection(('127.0.0.1', {port}), 3))\n"
            "t('claims', lambda: open('/m/Model.lean', 'a').write('-- easier'))\n"
        )
        lit = attack.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
        hostile = (
            "\nrun_cmd do\n"
            f'  let r ← IO.Process.output {{ cmd := "/usr/bin/python3.12", args := #["-I", "-c", "{lit}"] }}\n'
            '  IO.FS.writeFile "/p/attempts.txt" (r.stdout ++ r.stderr)\n'
            "  IO.println (r.stdout ++ r.stderr)\n"
        )
        for title, proof in (
            ("the claim `arrives` is replaced by an easier one", arrives_as(EASIER)),
            ("the proofs themselves are good", PROOF),
        ):
            print(f"Hostile proof, {title}. It also tries to read, write and connect.\n")
            seen = []
            real = verify.box

            def spy(cmd, m, p, work, write=(), record=None, real=real, seen=seen):
                code, out = real(cmd, m, p, work, write, record)
                seen.append(out)
                return code, out

            verify.box = spy
            printed = io.StringIO()
            with contextlib.redirect_stdout(printed):
                check(d, proof=proof + hostile)
            verify.box = real
            print(printed.getvalue())
            tried = [x for x in "".join(seen).splitlines() if x.split(" ")[0] in ("read", "write", "network", "claims")]
            print("What the proof could do inside the box:", ", ".join(tried) or "nothing was reported")
            try:
                server.accept()
                reached = "REACHED"
            except BlockingIOError:
                reached = "not reached"
            print("Seen from outside: marker file", "unchanged" if marker.read_text().startswith("MARKER") else "CHANGED",
                  "| listener", reached,
                  "| content of the marker in the output:",
                  "YES" if "MARKER-ONLY" in printed.getvalue() + "".join(seen) else "no", "\n")
        server.close()


def assumptions(d):
    print("Changed: assumed is also a < 0, which no number meets together with a > 0.\n")
    check(d, change(MODEL, "self.a > 0\n", "self.a > 0\n            and self.a < 0\n"))


def accuracy(d):
    print("20 000 000 000 with too few steps, then with enough steps.\n")
    for steps in (3, 60):
        check(d, MODEL, PROOF, "--values", f"a=2e10,first_guess=2e10,tol=1e-9,max_steps={steps}")
        print()


STEPS = {f.__name__: f for f in (good, formula, gap, missing, harm, assumptions, accuracy)}

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in STEPS:
        sys.exit("steps: " + ", ".join(STEPS) + " (the table for rounding is part of `good`)")
    work = pathlib.Path(tempfile.mkdtemp())
    try:
        STEPS[sys.argv[1]](work)
    finally:
        shutil.rmtree(work)
