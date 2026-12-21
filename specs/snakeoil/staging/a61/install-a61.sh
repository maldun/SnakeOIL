#!/usr/bin/env bash
# Amendment A-61: Quality lines for the mitigations of the threat model.
#  1. requirements.md: a `Quality:` line on REQ-SYN-002, REQ-TRN-005, REQ-TRN-006, REQ-TRN-007,
#     REQ-DGN-006 (status stays Approved; the history says A-61).
#  2. quality.md: Security row + REQ-SYN-002, REQ-TRN-005, REQ-TRN-007; Reliability row + REQ-TRN-006;
#     Functional suitability row + REQ-DGN-006.
#  3. threat-model.md: THR-001, THR-003, THR-004 name the characteristic of each mitigation; the
#     open point on Quality lines is removed.
#  4. model_sync --write.
# No protected file changes. Run from the repository root:  bash specs/snakeoil/staging/a61/install-a61.sh
# Safe to run twice. Commits nothing.
set -euo pipefail
SK="${SKILLS_DIR:-$HOME/.claude/skills}"
[ -f specs/snakeoil/requirements.md ] || { echo "run from the repository root" >&2; exit 2; }

python3 <<'PY'
import re, sys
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

QUALITY = {
    "REQ-SYN-002": ("security", "statements of a model that run during a translation", "none", "model files from anybody, for instance a call to `open` at top level"),
    "REQ-TRN-005": ("security", "output files that lose owner, mode or link when they are written", "none", "an existing output file, a link, a device"),
    "REQ-TRN-007": ("security", "translations that overwrite their own model", "none", "the output path is the model or a link to it"),
    "REQ-TRN-006": ("reliability", "failed writes that leave the old output lost or damaged without a message", "none", "a full disk, a read-only file, a text that cannot be encoded"),
    "REQ-DGN-006": ("functional suitability", "integers outside the range of the pilot that give exit 0", "none", "attribute defaults, constraints, guards and triggers"),
}

p = SP + "requirements.md"
t = load(p)
added = []
for rid, (char, measure, target, context) in QUALITY.items():
    start = t.find(f"### {rid} – ")
    if start < 0:
        sys.exit(f"{rid}: block not found; nothing changed")
    end = t.find("\n### ", start + 5)
    end = len(t) if end < 0 else end
    block = t[start:end]
    if "\n- Quality:" in block:
        continue
    block = once(block, "\n- Status:", f"\n- Quality: {char} measure: {measure}; target: {target}; context: {context}\n- Status:", rid + " status line")
    hist = re.search(r"^- History: (.*)$", block, re.M)
    if not hist:
        sys.exit(f"{rid}: no History line; nothing changed")
    block = block.replace(hist.group(0), hist.group(0) + f"; A-61 Quality line added {DATE}", 1)
    t = t[:start] + block + t[end:]
    added.append(rid)
save(p, t)
print("Quality lines added:", ", ".join(added) if added else "none (already there)")

p = SP + "quality.md"
q = load(p)
if "REQ-TRN-007" in q:
    print("quality.md already names the A-61 requirements")
else:
    q = once(q, "| Functional suitability | REQ-REF-003 |", "| Functional suitability | REQ-REF-003, REQ-DGN-006 |", "functional row")
    q = once(q, "| Reliability | REQ-REP-001, REQ-DGN-005 |", "| Reliability | REQ-REP-001, REQ-DGN-005, REQ-TRN-006 |", "reliability row")
    q = once(q, "| Security | REQ-ENV-009,", "| Security | REQ-SYN-002, REQ-TRN-005, REQ-TRN-007, REQ-ENV-009,", "security row")
    save(p, q)
    print("patched quality.md")

p = SP + "threat-model.md"
m = load(p)
if "REQ-SYN-002 (security" in m:
    print("threat-model.md already patched")
else:
    m = once(m, "REQ-SYN-002 (read without executing; DR-5, the reader uses `ast` only)", "REQ-SYN-002 (security: read without executing; DR-5, the reader uses `ast` only)", "THR-001")
    m = once(m, "REQ-TRN-007 (never the model, also by a link), REQ-TRN-005 (write into, links stay), REQ-TRN-006 (old content back after a failed write, exit 2)", "REQ-TRN-007 (security: never the model, also by a link), REQ-TRN-005 (security: write into, links stay), REQ-TRN-006 (reliability: old content back after a failed write, exit 2)", "THR-003")
    m = once(m, "REQ-DGN-005 (no output on error), REQ-DGN-006 (integer range)", "REQ-DGN-005 (reliability: no output on error), REQ-DGN-006 (functional suitability: integer range)", "THR-004")
    m, n = re.subn(r"- \*\*No `Quality: security` line\*\*[^\n]*\n", "", m)
    if n != 1:
        sys.exit("open point not found exactly once; nothing changed in threat-model.md")
    save(p, m)
    print("patched threat-model.md")
PY
echo "--- model_sync --write"
python3 "$SK/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write | tail -3
echo "--- quality check"
python3 "$SK/plan-phase/scripts/quality_check.py" --quality specs/snakeoil/quality.md --requirements specs/snakeoil/requirements.md specs/snakeoil/nodes/*/requirements.md | sed -n 3p
echo "installed. Next: read 'git diff', run the fast checks, commit."
