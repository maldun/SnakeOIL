#!/usr/bin/env bash
# Amendment A-56: Quality lines for the quality model, and a requirement for the code standard
# (REQ-REP-007, TC-REP-007, TR-A56-001; M-7, F-12, decision 2 of maldun on 2026-12-21).
#  1. requirements.md, nodes/N-5 and N-6 requirements.md: a `Quality:` line on 12 approved
#     requirements (status stays Approved; the history says A-56); REQ-REP-007 (Draft, with its
#     Quality line), group row and matrix row.
#  2. test-spec.md: TC-REP-007 (row and section).
#  3. test-requirements.md: TR-A56-001 (protected).
#  4. decomposition.yaml (protected): step 1 of N-0 also decides REQ-REP-007.
#  5. architecture.sysml: the satisfy link of REQ-REP-007.
#  6. Protected check: tests/acceptance/devenv/test_code_standard_a56.py.
#  7. quality.md: Maintainability names REQ-REP-007; REQ-REF-001 moves from functional suitability
#     to compatibility only; the open point on Quality lines is closed.
#  8. model_sync --write.
# Run from the repository root:  bash specs/snakeoil/staging/a56/install-a56.sh
# Safe to run twice. Commits nothing.
set -euo pipefail
S=specs/snakeoil/staging/a56
SK="${SKILLS_DIR:-$HOME/.claude/skills}"
[ -f "$S/test-requirements-a56.txt" ] && [ -f specs/snakeoil/requirements.md ] || { echo "run from the repository root" >&2; exit 2; }

python3 - "$S" <<'PY'
import re, sys
S = sys.argv[1]
SP = "specs/snakeoil/"
DATE = "2026-12-21"

def load(p):
    return open(p, encoding="utf-8").read()

def save(p, t):
    open(p, "w", encoding="utf-8").write(t)

def once(t, old, new, what):
    if t.count(old) != 1:
        sys.exit(f"{what}: anchor not found exactly once ({t.count(old)}); nothing changed in this file")
    return t.replace(old, new)

def after_line(t, start, extra, what):
    rows = [l for l in t.split("\n") if l.startswith(start)]
    if len(rows) != 1:
        sys.exit(f"{what}: row '{start}' found {len(rows)} times; nothing changed in this file")
    return t.replace(rows[0], rows[0] + extra, 1)

def add_to_group(t, order_name, new_ids, what):
    pat = re.compile(rf"^(\| \d+ \| {re.escape(order_name)} \| [^|]* \| )([^|]*?)( \|)$", re.M)
    if not pat.search(t):
        sys.exit(f"{what}: group row '{order_name}' not found; nothing changed in this file")
    return pat.sub(lambda m: f"{m[1]}{m[2]}, {new_ids}{m[3]}", t, count=1)

QUALITY = {
    "REQ-REF-001": ("compatibility", "translated models that the pilot implementation accepts", "all models of the nine OMG ports", "the pilot release pinned in tools/pins.toml, run in the container"),
    "REQ-REF-003": ("functional suitability", "example files of the corpus that get a verdict, accepted or rejected", "every file of the corpus", "the OMG examples archive pinned in tools/pins.toml"),
    "REQ-DGN-001": ("interaction capability", "errors of the diagnostic test set that name file, line and element", "every error", "an author reading the message in the terminal or the editor"),
    "REQ-TRN-002": ("interaction capability", "runs whose exit code (0, 1, 2) matches the outcome", "every run of the test set", "scripts and coding agents that read the exit code"),
    "REQ-REP-001": ("reliability", "pairs of translations of one model whose output differs by one byte", "none", "two runs, two machines, different Python patch versions"),
    "REQ-DGN-005": ("reliability", "SysML files written for a model that has an error", "none", "every model of the diagnostic test set"),
    "REQ-REP-002": ("security", "network accesses during a translation", "none; the translation works with the network off", "the translator on a developer machine (NFR-7)"),
    "REQ-ENV-009": ("security", "packages of the lock file without a SHA-256 hash", "none", "installation of the tools and of the image"),
    "REQ-ENV-010": ("security", "base images of the container recipe named without a digest", "none", "building the image"),
    "REQ-CHK-013": ("security", "pilot archives unpacked whose SHA-256 differs from the pin", "none", "the first run of the pilot check on a machine"),
    "REQ-CHK-014": ("security", "examples archives unpacked whose SHA-256 differs from the pin", "none", "the fetch of the OMG examples"),
    "REQ-REP-006": ("security", "packages, downloads and images missing from sbom.cdx.json", "none", "every commit (`make_sbom.py --check`)"),
    "REQ-REP-007": ("maintainability", "gates of the code standard in the stage ladder that fail it on a finding", "all seven gates (format, lint, types, pyright, ty, constants, complexity), limit 8, no `type: ignore`", "src and tools, every run of the ladder"),
}
FILES = {
    "REQ-ENV": SP + "nodes/N-6-dev-environment/requirements.md",
    "REQ-CHK": SP + "nodes/N-5-reference-check/requirements.md",
}

def where(rid):
    return FILES.get(rid[:7], SP + "requirements.md")

def add_quality(path, rid, spec):
    t = load(path)
    start = t.find(f"### {rid} – ")
    if start < 0:
        sys.exit(f"{rid}: block not found in {path}; nothing changed in this file")
    end = t.find("\n### ", start + 5)
    end = len(t) if end < 0 else end
    block = t[start:end]
    if "\n- Quality:" in block:
        return False
    char, measure, target, context = spec
    line = f"- Quality: {char} measure: {measure}; target: {target}; context: {context}\n"
    block = once(block, "\n- Status:", "\n" + line.rstrip("\n") + "\n- Status:", rid + " status line")
    if rid != "REQ-REP-007":
        hist = re.search(r"^- History: (.*)$", block, re.M)
        if not hist:
            sys.exit(f"{rid}: no History line; nothing changed in this file")
        block = block.replace(hist.group(0), hist.group(0) + f"; A-56 Quality line added {DATE}", 1)
    save(path, t[:start] + block + t[end:])
    return True

# 1. requirements -------------------------------------------------------------------------------
top = load(SP + "requirements.md")
if "### REQ-REP-007" not in top:
    top = add_to_group(top, "Reproducibility and environment", "REQ-REP-007", "requirements.md")
    blk = (
        "### REQ-REP-007 – Code standard gates\n"
        "- Level: top   Subject: SnakeOILSystem\n"
        "- Group: Reproducibility and environment\n"
        "- Text: The SnakeOILSystem shall check its code in the stage ladder with a formatter check, ruff with the complexity limit 8 and the security rules, mypy, pyright, ty, the constants check and `complexipy` with the limit 8, over `src` and `tools`, and shall leave no `type: ignore` in them.\n"
        "- Rationale: NFR-6 and A-54: the code follows the standard of its language and the tools enforce it; a failed check is fixed in the code, not by loosening the configuration.\n"
        "- Parent: NFR-6\n"
        "- Priority: Must\n"
        "- Verification method: Test\n"
        "- Acceptance criterion: the scenario of the check passes with the stated values\n"
        "- Whole-node: the ladder and the configuration are files of the repository root that no one node owns; checked on the whole tree (A-56)\n"
        "- Verified by: TC-REP-007\n"
        "- Status: Draft\n"
        "- History: A-56 proposed 2026-12-21\n\n"
    )
    top = once(top, "### REQ-REF-001 – Run the pilot\n", blk + "### REQ-REF-001 – Run the pilot\n", "REQ-REP-007 block")
    top = after_line(top, "| REQ-REP-006 |", "\n| REQ-REP-007 | top | NFR-6 | SnakeOILSystem | – | – | TC-REP-007 | Draft |", "matrix")
    save(SP + "requirements.md", top)
    print("patched requirements.md (REQ-REP-007)")
changed = [rid for rid, spec in QUALITY.items() if add_quality(where(rid), rid, spec)]
print("Quality lines added:", ", ".join(changed) if changed else "none (already there)")

# 2. test-spec ----------------------------------------------------------------------------------
ts = load(SP + "test-spec.md")
if "TC-REP-007" not in ts:
    ts = after_line(ts, "| TC-REP-006 |", "\n| TC-REP-007 | REQ-REP-007 | unit | 0 | `stages.yaml`, `ruff.toml`, `pyrightconfig.json`, `src` and `tools` | the ladder has the seven gates over src and tools with the limit 8; ruff.toml has complexity 8 and the rules C901 and S; no `type: ignore`; a ladder with limit 12, one without `ty` and a file with `type: ignore` are reported | exact (stage 0) |", "test-spec rows")
    start = ts.index("### TC-REP-006 –")
    nxt = ts.find("\n### ", start + 5)
    section = """
### TC-REP-007 – The code standard is a gate of the ladder
- Verifies: REQ-REP-007
- Given: `stages.yaml`, `ruff.toml`, `pyrightconfig.json`, `src` and `tools`
- When: they are read
- Then: the steps format, lint, types, pyright, ty, constants and complexity are there and name src and tools, and complexity has `--max-complexity-allowed 8`
- And: ruff.toml has `max-complexity = 8` and selects C901 and S; pyright includes src and tools; no file has `type: ignore`
- And: a ladder with the limit 12, a ladder without the step `ty` and a file with `type: ignore` are reported
"""
    ts = ts[:nxt] + "\n" + section.rstrip("\n") + ts[nxt:]
    save(SP + "test-spec.md", ts)
    print("patched test-spec.md")

# 3. test-requirements --------------------------------------------------------------------------
tr = load(SP + "test-requirements.md")
if "TR-A56-001" in tr:
    print("TR-A56 is already in test-requirements.md")
else:
    tr = add_to_group(tr, "Known answers", "TR-A56-001", "test-requirements.md")
    save(SP + "test-requirements.md", tr.rstrip("\n") + "\n\n" + load(S + "/test-requirements-a56.txt").strip("\n") + "\n")
    print("patched test-requirements.md")

# 4. decomposition ------------------------------------------------------------------------------
dec = load(SP + "decomposition.yaml")
if "REQ-REP-007" in dec:
    print("decomposition.yaml already lists REQ-REP-007")
else:
    dec = once(dec, "      decides: [REQ-REP-005, REQ-REP-006]\n", "      decides: [REQ-REP-005, REQ-REP-006, REQ-REP-007]\n", "step 1 of N-0")
    save(SP + "decomposition.yaml", dec)
    print("patched decomposition.yaml")

# 5. architecture -------------------------------------------------------------------------------
arch = load(SP + "architecture.sysml")
if "reqRep007" in arch:
    print("architecture.sysml already has reqRep007")
else:
    anchor = "    satisfy reqRep006 by system;\n"
    arch = once(arch, anchor, anchor + "    requirement reqRep007 : Spec_snakeoil::requirements::ReqRep007;\n    satisfy reqRep007 by system;\n", "reqRep007")
    save(SP + "architecture.sysml", arch)
    print("patched architecture.sysml")

# 7. quality.md ---------------------------------------------------------------------------------
q = load(SP + "quality.md")
if "REQ-REP-007" in q:
    print("quality.md already names REQ-REP-007")
else:
    q = once(q, "| Functional suitability | REQ-REF-001, REQ-REF-003 | | |", "| Functional suitability | REQ-REF-003 | | |", "quality row 1")
    q = re.sub(r"\| Maintainability \| not now \|[^\n]*\n", "| Maintainability | REQ-REP-007 | | |\n", q, count=1)
    q = once(q, "A requirement named in the table must carry a `Quality:` line in `requirements.md`; none does yet, so the checker reports them (see \"Open points\").", "A requirement named in the table carries a `Quality:` line in `requirements.md` (A-56).", "quality intro")
    cut = q.index("## Open points")
    q = q[:cut] + "## Open points\n- Targets of quality in use are maldun's to set in Validate.\n- The four `not now` reasons and the satisfaction target are accepted for now (maldun, 2026-12-21).\n"
    save(SP + "quality.md", q)
    print("patched quality.md")
PY

# 6. protected check -----------------------------------------------------------------------------
f=tests/acceptance/devenv/test_code_standard_a56.py
if [ -f "$f" ] && ! cmp -s "$S/tree/$f" "$f"; then echo "$f exists and differs; nothing changed there" >&2; exit 1; fi
mkdir -p "$(dirname "$f")"; cp "$S/tree/$f" "$f"
echo "copied the protected check"
echo "--- model_sync --write"
python3 "$SK/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write | tail -3
echo "--- quality check"
python3 "$SK/plan-phase/scripts/quality_check.py" --quality specs/snakeoil/quality.md --requirements specs/snakeoil/requirements.md specs/snakeoil/nodes/*/requirements.md | sed -n 3p
echo "installed. Next: read 'git diff', run the fast checks, approve REQ-REP-007 in Emacs, model_sync --write, commit."
