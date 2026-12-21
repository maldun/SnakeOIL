#!/usr/bin/env bash
# Amendment A-60: the container of the reference check has no network and no extra rights
# (REQ-CHK-015, TC-CHK-015, TC-CHK-016, TR-A60-001; THR-006 and THR-008 of threat-model.md).
#  1. nodes/N-5 requirements.md: REQ-CHK-015 (Draft, with its Quality line), group and matrix rows.
#  2. test-spec.md: TC-CHK-015 and TC-CHK-016 (rows and sections).
#  3. test-requirements.md: TR-A60-001 (protected).
#  4. architecture.sysml: the satisfy link.
#  5. Protected check: tests/acceptance/refcheck/test_container_a60.py (one fast, one large).
#  6. Files of the product: src/snakeoil/refcheck/constants.py (CONTAINER_OPTIONS) and runner.py.
#  7. quality.md (Security row) and threat-model.md (THR-006, THR-008, open points).
#  8. model_sync --write.
# Run from the repository root:  bash specs/snakeoil/staging/a60/install-a60.sh
# Safe to run twice. Commits nothing.
set -euo pipefail
S=specs/snakeoil/staging/a60
SK="${SKILLS_DIR:-$HOME/.claude/skills}"
[ -f "$S/test-requirements-a60.txt" ] && [ -f specs/snakeoil/requirements.md ] || { echo "run from the repository root" >&2; exit 2; }

python3 - "$S" <<'PY'
import re, sys
S = sys.argv[1]
SP = "specs/snakeoil/"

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

n5p = SP + "nodes/N-5-reference-check/requirements.md"
n5 = load(n5p)
if "### REQ-CHK-015" in n5:
    print("N-5 requirements.md already has REQ-CHK-015")
else:
    n5 = add_to_group(n5, "Environment", "REQ-CHK-015", "N-5 groups")
    blk = (
        "### REQ-CHK-015 – Container without network and extra rights\n"
        "- Level: high   Subject: ReferenceCheck\n- Group: Environment\n"
        "- Text: The ReferenceCheck shall run every container command with no network, with all capabilities dropped, without a gain of privileges and with a read-only root file system and a writable `/tmp`, and shall mount the folder of the pilot read-write only to compile the checker.\n"
        "- Rationale: THR-006 and THR-008 of `threat-model.md`: the container ran with the network and the default capabilities while it read files of strangers and held the files of the user; the Java pilot needs neither (measured with the real pilot on 2026-12-21).\n"
        "- Parent: REQ-REF-001\n- Priority: Must\n- Verification method: Test\n"
        "- Acceptance criterion: the scenario of the check passes with the stated values\n- Verified by: TC-CHK-015, TC-CHK-016\n"
        "- Quality: security measure: container commands that can reach the network or hold a capability; target: none; context: the check of one file and of the corpus\n"
        "- Status: Draft\n- History: A-60 proposed 2026-12-21\n\n"
    )
    n5 = once(n5, "## Assumptions\n", blk + "## Assumptions\n", "N-5 block")
    n5 = after_line(n5, "| REQ-CHK-014 |", "\n| REQ-CHK-015 | high | REQ-REF-001 | ReferenceCheck | – | – | TC-CHK-015, TC-CHK-016 | Draft |", "N-5 matrix")
    save(n5p, n5)
    print("patched N-5 requirements.md")

ts = load(SP + "test-spec.md")
if "TC-CHK-015" in ts:
    print("test-spec.md already has TC-CHK-015")
else:
    ts = after_line(ts, "| TC-CHK-014 |", "\n| TC-CHK-015 | REQ-CHK-015 | component | a recording engine, a project with a pilot that is not compiled | the compile step and the check each have `--network none`, `--cap-drop all`, `--security-opt no-new-privileges`, `--read-only`, `--tmpfs /tmp` before the image name; the pilot folder is writable in the compile step only; a command without an option and a check with a writable pilot are reported | exact (stage 1) |\n| TC-CHK-016 | REQ-CHK-015 | large | the real engine and the image `snakeoil-dev` | from inside a container started by the runner no connection to `1.1.1.1:53` opens, `/` cannot be written and `/tmp` can | exact (stage 3) |", "test-spec rows")
    text = """
### TC-CHK-015 – Every container command has the five options
- Verifies: REQ-CHK-015
- Given: a recording engine and a project with a pilot that is not compiled
- When: the runner checks one file
- Then: the compile step and the check each carry `--network none`, `--cap-drop all`, `--security-opt no-new-privileges`, `--read-only` and `--tmpfs /tmp` before the image name
- And: the pilot folder is mounted writable in the compile step and read-only in the check
- And: a command without `--network none` and a check with a writable pilot are reported

### TC-CHK-016 – The real container is closed
- Verifies: REQ-CHK-015
- Given: the real engine and the image of the development environment
- When: a command is started the way the runner starts its commands
- Then: no connection to `1.1.1.1:53` opens, `/` cannot be written and `/tmp` can
"""
    start = ts.index("### TC-CHK-014 –")
    nxt = ts.find("\n### ", start + 5)
    ts = ts[:nxt] + "\n" + text.rstrip("\n") + ts[nxt:]
    save(SP + "test-spec.md", ts)
    print("patched test-spec.md")

tr = load(SP + "test-requirements.md")
if "TR-A60-001" in tr:
    print("TR-A60 is already in test-requirements.md")
else:
    tr = add_to_group(tr, "Known answers", "TR-A60-001", "test-requirements.md")
    save(SP + "test-requirements.md", tr.rstrip("\n") + "\n\n" + load(S + "/test-requirements-a60.txt").strip("\n") + "\n")
    print("patched test-requirements.md")

arch = load(SP + "architecture.sysml")
if "reqChk015Node" in arch:
    print("architecture.sysml already has reqChk015Node")
else:
    anchor = "    satisfy reqChk014Node by system.referenceCheck;\n"
    arch = once(arch, anchor, anchor + "    requirement reqChk015Node : Spec_snakeoil_nodes_N_5_reference_check::requirements::ReqChk015;\n    satisfy reqChk015Node by system.referenceCheck;\n", "reqChk015Node")
    save(SP + "architecture.sysml", arch)
    print("patched architecture.sysml")

q = load(SP + "quality.md")
if "REQ-CHK-015" in q:
    print("quality.md already names REQ-CHK-015")
else:
    q = once(q, "REQ-CHK-014, REQ-REP-006, REQ-REP-002 |", "REQ-CHK-014, REQ-CHK-015, REQ-REP-006, REQ-REP-002 |", "quality security row")
    save(SP + "quality.md", q)
    print("patched quality.md")

tm = load(SP + "threat-model.md")
if "REQ-CHK-015" in tm:
    print("threat-model.md already names REQ-CHK-015")
else:
    a = tm.index("### THR-006")
    b = tm.index("### THR-007")
    thr6 = tm[a:b]
    thr6 = once(thr6, "- Mitigation: the input is mounted read-only", "- Mitigation: REQ-CHK-015 (A-60): no network, all capabilities dropped, no gain of privileges, a read-only root file system; the input is mounted read-only", "THR-006 mitigation")
    thr6 = re.sub(r"- Negative tests: none\.[^\n]*\n", "- Negative tests: TC-CHK-015 (the command line), TC-CHK-016 (the real container: no connection, `/` not writable).\n", thr6, count=1)
    thr6 = re.sub(r"- Residual risk: \*\*medium\.\*\*[^\n]*\n", "- Residual risk: low. The pilot still runs on files of strangers and the pilot folder is writable once, to compile the checker; the engine itself (podman, docker) is trusted.\n", thr6, count=1)
    tm = tm[:a] + thr6 + tm[b:]
    tm = once(tm, "Models of third parties should be checked with the network off until THR-006 is closed.", "The container has no network (REQ-CHK-015, TC-CHK-016).", "THR-008 residual")
    tm = once(tm, "the reference check runs in a container with network (THR-006); the files it checks are mounted there. ", "the files that the reference check reads are mounted into a container. ", "THR-008 residual 2")
    tm = re.sub(r"- \*\*THR-006:\*\*[^\n]*\n", "- THR-006 is handled by A-60 (REQ-CHK-015).\n", tm, count=1)
    save(SP + "threat-model.md", tm)
    print("patched threat-model.md")
PY

# 5. protected check and files of the product ----------------------------------------------------
f=tests/acceptance/refcheck/test_container_a60.py
if [ -f "$f" ] && ! cmp -s "$S/tree/$f" "$f"; then echo "$f exists and differs; nothing changed there" >&2; exit 1; fi
cp "$S/tree/$f" "$f"
for f in src/snakeoil/refcheck/constants.py src/snakeoil/refcheck/runner.py; do cp "$S/tree/$f" "$f"; done
echo "copied the check and the files of the product"
echo "--- model_sync --write"
python3 "$SK/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write | tail -3
echo "--- checks"
.venv/bin/ruff format --check src tools tests | tail -1
.venv/bin/ruff check src tools tests | tail -1
.venv/bin/mypy src tools | tail -1
.venv/bin/pytest -q tests/acceptance/refcheck tests/unit/test_runner_mounts.py 2>&1 | tail -1
echo "installed. Next: the large checks (accept-pilot, integrate-pilot, smoke), approve REQ-CHK-015 in Emacs, model_sync --write, commit."
