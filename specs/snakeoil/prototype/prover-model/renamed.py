"""Collects from Mathlib's own notes which names were replaced by which: writes `renamed.json` (old -> new).

Reads the versions fetched into third_party/mathlib and third_party/mathlib-4.15.0. Only names that are gone today, only
targets that exist today."""
import collections, json, pathlib, re, subprocess
import trial as T
TP = T.ML.parent; today = {l[2:].strip() for l in open(TP / "names-4.36.txt")}
def files(repo, rev):
    r = subprocess.run(["git", "archive", rev, "Mathlib"], cwd=repo, capture_output=True); import io, tarfile
    if r.returncode: return
    with tarfile.open(fileobj=io.BytesIO(r.stdout)) as t:
        for m in t:
            if m.name.endswith(".lean"): yield t.extractfile(m).read().decode()
NAME = r"[^\s:({\[\]})]+"
def notes(text):
    """(old, new, namespace) of every note in one file."""
    text = re.sub(r"/-.*?-/", "", text, flags=re.S); ns = []
    for m in re.finditer(rf"^(namespace|section|noncomputable section|end)\b[ ]*({NAME})?|@\[([^\]]*?\bdeprecated\b[^\]]*)\]\s*((?:@\[[^\]]*\]\s*|protected |private |noncomputable )*)(alias|theorem|lemma|def|abbrev)\s+({NAME})(?:\s*:=\s*({NAME}))?|^attribute \[deprecated ({NAME})[^\]]*\] ({NAME})", text, re.M):
        if m[1] == "namespace": ns.append(m[2])
        elif m[1] and "section" in m[1]: ns.append(None)
        elif m[1] == "end": ns and ns.pop()
        elif m[9]: yield m[9], m[8], ".".join(filter(None, ns))
        elif m[3]:
            named = re.search(rf"deprecated ({NAME})", m[3]); new = m[7] if m[5] == "alias" and m[7] else named[1] if named and named[1][0] not in '"(' else None
            if new: yield m[6], new, ".".join(filter(None, ns))
def full(name, ns): return [name.removeprefix("_root_.")] if name.startswith("_root_.") or not ns else [".".join(ns.split(".")[:k] + [name]) for k in range(len(ns.split(".")), -1, -1)]
sources = [(TP / "mathlib-4.15.0", "v4.15.0")] + [(TP / "mathlib", f"v4.{v}.0") for v in (18, 21, 24, 27, 30, 33, 36)]
raw = {}; count = collections.Counter()
for repo, rev in sources:
    for text in files(repo, rev):
        if "deprecated" not in text: continue
        for old, new, ns in notes(text): raw[full(old, ns)[0]] = full(new, ns); count[rev] += 1
def target(old, seen=()):
    for n in raw.get(old, ()):
        if n in today: return n
        if n not in seen and (t := target(n, (*seen, n))): return t
out = {o: t for o in raw if o not in today and (t := target(o)) and t != o}
(T.H / "renamed.json").write_text(json.dumps(dict(sorted(out.items())), indent=0, ensure_ascii=False))
print("notes per version:", dict(count)); print("names gone today with a known successor:", len(out))
for n in ("le_div_iff", "div_le_div_iff", "div_le_iff", "sub_nonneg_of_le", "lt_div_iff", "mul_le_mul_left"): print(" ", n, "->", out.get(n), "| exists today:", n in today)
if (TP / "names-4.15.txt").exists():
    old = {l[2:].strip() for l in open(TP / "names-4.15.txt") if l[0] == "T"}; gone = old - today
    print(f"theorems in 4.15: {len(old)}, gone today: {len(gone)}, of these with a known successor: {len(gone & set(out))}")
