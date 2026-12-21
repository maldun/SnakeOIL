#!/usr/bin/env bash
# Amendment A-52: hashes for the lock file, the downloads and the base image; a bill of materials
# (REQ-ENV-009, REQ-ENV-010, REQ-CHK-013, REQ-CHK-014, REQ-REP-006; M-1 and M-7).
#  1. requirements.md, nodes/N-5 and N-6 requirements.md: the five blocks (status Draft), group rows, matrix rows.
#  2. test-spec.md: TC-ENV-009, TC-ENV-010, TC-CHK-013, TC-CHK-014, TC-REP-006 (rows and sections).
#  3. test-requirements.md: TR-A52-001 (protected).
#  4. decomposition.yaml (protected): step 1 of N-0 also decides REQ-REP-006.
#  5. architecture.sysml: satisfy links. goals/G-MVP/goal.md: REQ-CHK-013 and 014 in the Frozen table (GL5).
#  6. Protected checks: the two new files, and the patch of TC-ENV-002 and TC-REP-004 (tests-a52.patch).
#  7. Files of the product (not protected, staged so that all changes land together): requirements-dev.lock,
#     containers/Containerfile, tools/pins.toml, tools/make_sbom.py, sbom.cdx.json, src/snakeoil/refcheck/
#     (checksum.py new, pins.py, runner.py, fetch.py).
#  8. model_sync --write.
# Run from the repository root:  bash specs/snakeoil/staging/a52/install-a52.sh
# Safe to run twice.
set -euo pipefail
S=specs/snakeoil/staging/a52
SK="${SKILLS_DIR:-$HOME/.claude/skills}"
[ -f "$S/tests-a52.patch" ] && [ -f specs/snakeoil/requirements.md ] || { echo "run from the repository root" >&2; exit 2; }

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

def add_to_group(t, order_name, new_ids, what):
    pat = re.compile(rf"^(\| \d+ \| {re.escape(order_name)} \| [^|]* \| )([^|]*?)( \|)$", re.M)
    if not pat.search(t):
        sys.exit(f"{what}: group row '{order_name}' not found; nothing changed in this file")
    return pat.sub(lambda m: f"{m[1]}{m[2]}, {new_ids}{m[3]}", t, count=1)

def after_line(t, start, extra, what):
    rows = [l for l in t.split("\n") if l.startswith(start)]
    if len(rows) != 1:
        sys.exit(f"{what}: row '{start}' found {len(rows)} times; nothing changed in this file")
    return t.replace(rows[0], rows[0] + extra, 1)

COMMON = "- Priority: Must\n- Verification method: Test\n- Acceptance criterion: the scenario of the check passes with the stated values\n"
TAIL = "- Status: Draft\n- History: A-52 proposed 2026-12-21\n\n"

def block(rid, title, level, subject, group, text, why, parent, verified, extra=""):
    return (f"### {rid} – {title}\n- Level: {level}   Subject: {subject}\n- Group: {group}\n- Text: {text}\n"
            f"- Rationale: {why}\n- Parent: {parent}\n{COMMON}{extra}- Verified by: {verified}\n{TAIL}")

# 1. requirements ------------------------------------------------------------------------------
top = load(SP + "requirements.md")
if "### REQ-REP-006" not in top:
    top = add_to_group(top, "Reproducibility and environment", "REQ-REP-006", "requirements.md")
    blk = block("REQ-REP-006", "Bill of materials", "top", "SnakeOILSystem", "Reproducibility and environment",
        "The SnakeOILSystem shall carry the file `sbom.cdx.json`, a CycloneDX bill of materials written by `tools/make_sbom.py`, that lists each package of the lock file with its version and hashes, the two downloads of the OMG release with their hashes and the base image of the container recipe.",
        "HR-004; release_check S5 (report 4, M-7). A bill that is written by hand is stale after the next change of the lock file.",
        "HR-004", "TC-REP-006",
        "- Whole-node: the bill covers files of the repository (lock file, pin file, container recipe) that no one node owns; checked on the whole tree (A-52)\n")
    top = once(top, "### REQ-REF-001 – Run the pilot\n", blk + "### REQ-REF-001 – Run the pilot\n", "REQ-REP-006 block")
    top = after_line(top, "| REQ-REP-005 |", "\n| REQ-REP-006 | top | HR-004 | SnakeOILSystem | – | – | TC-REP-006 | Draft |", "matrix")
    save(SP + "requirements.md", top)
    print("patched requirements.md")

n6p = SP + "nodes/N-6-dev-environment/requirements.md"
n6 = load(n6p)
if "### REQ-ENV-009" not in n6:
    n6 = add_to_group(n6, "Container", "REQ-ENV-009, REQ-ENV-010", "N-6 groups")
    blks = block("REQ-ENV-009", "Hashes in the lock file", "high", "DevEnvironment", "Container",
        "The DevEnvironment shall list in the lock file every package that the tools need, each with the SHA-256 hashes of its files, and shall install from the lock file with hash checking switched on.",
        "M-1 of report 4: a lock file without hashes is not a lock, the installed tools differ with the day. HR-004, DEP-2 to DEP-4.",
        "REQ-REP-004", "TC-ENV-009") + block("REQ-ENV-010", "Base image by digest", "high", "DevEnvironment", "Container",
        "The DevEnvironment shall build the image from a base image that the container recipe names with its SHA-256 digest.",
        "M-1 of report 4: a tag moves (the tag of the Temurin image did between 2026-11-11 and 2026-12-21); all checks ran against one image.",
        "REQ-REP-004", "TC-ENV-010")
    n6 = once(n6, "## Assumptions\n", blks + "## Assumptions\n", "N-6 blocks")
    n6 = after_line(n6, "| REQ-ENV-008 |", "\n| REQ-ENV-009 | high | REQ-REP-004 | DevEnvironment | – | – | TC-ENV-009 | Draft |\n| REQ-ENV-010 | high | REQ-REP-004 | DevEnvironment | – | – | TC-ENV-010 | Draft |", "N-6 matrix")
    save(n6p, n6)
    print("patched N-6 requirements.md")

n5p = SP + "nodes/N-5-reference-check/requirements.md"
n5 = load(n5p)
if "### REQ-CHK-013" not in n5:
    n5 = add_to_group(n5, "Fetch the examples", "REQ-CHK-014", "N-5 groups")
    n5 = add_to_group(n5, "Environment", "REQ-CHK-013", "N-5 groups")
    blks = block("REQ-CHK-013", "The pilot archive is checked", "high", "ReferenceCheck", "Environment",
        "When the pilot archive is downloaded, the ReferenceCheck shall compare its SHA-256 with the value in the pin file and, if they differ, report both values and unpack nothing.",
        "M-1 of report 4: the pilot zip (126 MB) was downloaded by tag with no checksum and unpacked. ASM-003.",
        "REQ-REF-001", "TC-CHK-013", "- Frozen: G-MVP\n") + block("REQ-CHK-014", "The examples archive is checked", "high", "ReferenceCheck", "Fetch the examples",
        "When the examples archive is downloaded, the ReferenceCheck shall compare the SHA-256 of its uncompressed tar with the value in the pin file and, if they differ, report both values and write nothing into `third_party/`.",
        "M-1 of report 4. The tar and not the `.tar.gz` is hashed: the compression of a tag archive is GitHub's choice and has changed before.",
        "REQ-REF-002", "TC-CHK-014", "- Frozen: G-MVP\n")
    n5 = once(n5, "## Assumptions\n", blks + "## Assumptions\n", "N-5 blocks")
    n5 = after_line(n5, "| REQ-CHK-011 |", "\n| REQ-CHK-013 | high | REQ-REF-001 | ReferenceCheck | – | – | TC-CHK-013 | Draft |\n| REQ-CHK-014 | high | REQ-REF-002 | ReferenceCheck | – | – | TC-CHK-014 | Draft |", "N-5 matrix")
    save(n5p, n5)
    print("patched N-5 requirements.md")

# 2. test-spec ----------------------------------------------------------------------------------
ts = load(SP + "test-spec.md")
if "TC-ENV-009" not in ts:
    ts = after_line(ts, "| TC-ENV-008 |", "\n| TC-ENV-009 | REQ-ENV-009 | unit | requirements-dev.lock and Containerfile | every package has hashes, pip is told to require them; a lock entry without a hash or with a malformed one is reported | exact (stage 0) |\n| TC-ENV-010 | REQ-ENV-010 | unit | Containerfile | one FROM line with `@sha256:` and 64 hex digits; a line with a tag only is not accepted | exact (stage 0) |", "test-spec ENV rows")
    ts = after_line(ts, "| TC-CHK-011 |", "\n| TC-CHK-013 | REQ-CHK-013 | component | pin file with `kernel_sha256`, a downloader that serves the right or another zip | the other zip: PilotUnavailable naming both hashes and nothing unpacked; the right one unpacked; the committed pin file has a SHA-256 | exact (stage 1) |\n| TC-CHK-014 | REQ-CHK-014 | component | pin file with `examples_sha256`, a downloader that serves the tar compressed two ways, and another tar | both compressions are unpacked; the other tar: exit 2, both hashes named, `third_party/omg-examples` absent; the committed pin file has a SHA-256 | exact (stage 1) |", "test-spec CHK rows")
    ts = after_line(ts, "| TC-REP-005 |", "\n| TC-REP-006 | REQ-REP-006 | unit | 0 | `sbom.cdx.json`, `tools/make_sbom.py`, the lock file, the pin file and the recipe | the file equals what the program makes from the sources; every lock package is a component with version and hashes; the downloads and the image are listed; a changed lock file changes the components | exact (stage 0) |", "test-spec REP rows")
    start = ts.index("### TC-REP-005 –")
    nxt = ts.find("\n### ", start + 5)
    sections = """
### TC-ENV-009 – Every package of the lock file has hashes
- Verifies: REQ-ENV-009
- Given: the lock file `requirements-dev.lock` and the Containerfile
- When: both are read
- Then: every requirement is `name==version` followed by `--hash=sha256:` lines with 64 hex digits; pytest, ruff and mypy are listed
- And: the Containerfile installs from the lock file with `--require-hashes`
- And: a lock entry without a hash and one with another hash algorithm are reported

### TC-ENV-010 – The base image is fixed by digest
- Verifies: REQ-ENV-010
- Given: the Containerfile
- When: its `FROM` lines are read
- Then: there is one, it names `temurin:21-jdk-noble` and ends in `@sha256:` and 64 hex digits
- And: a name with a tag only does not match

### TC-CHK-013 – The pilot archive is checked
- Verifies: REQ-CHK-013
- Given: a pin file with the SHA-256 of an archive, and a downloader that serves that archive or another one
- When: the runner prepares the pilot
- Then: the other archive is refused (PilotUnavailable) with both hashes in the message and nothing unpacked
- And: the right archive is unpacked
- And: the committed `tools/pins.toml` has a SHA-256 for the pilot archive

### TC-CHK-014 – The examples archive is checked
- Verifies: REQ-CHK-014
- Given: a pin file with the SHA-256 of a tar, and a downloader that serves that tar compressed at level 1, at level 9, or another tar
- When: the examples are fetched
- Then: both compressions are unpacked and the exit code is 0
- And: the other tar gives exit code 2, a message with both hashes, and no `third_party/omg-examples` folder
- And: the committed `tools/pins.toml` has a SHA-256 for the examples

### TC-REP-006 – The bill of materials matches its sources
- Verifies: REQ-REP-006
- Given: `sbom.cdx.json`, `tools/make_sbom.py`, the lock file, `tools/pins.toml` and the Containerfile
- When: the bill is made again from the sources
- Then: it equals the committed file
- And: every package of the lock file is a component with its version and hashes; the two OMG downloads and the base image are listed
- And: a changed version in the lock file changes the components
"""
    ts = ts[:nxt] + "\n" + sections.rstrip("\n") + ts[nxt:]
    save(SP + "test-spec.md", ts)
    print("patched test-spec.md")

tr = load(SP + "test-requirements.md")
if "TR-A52-001" in tr:
    print("TR-A52 is already in test-requirements.md")
else:
    tr = add_to_group(tr, "Known answers", "TR-A52-001", "test-requirements.md")
    save(SP + "test-requirements.md", tr.rstrip("\n") + "\n\n" + load(S + "/test-requirements-a52.txt").strip("\n") + "\n")
    print("patched test-requirements.md")

# 4. decomposition ------------------------------------------------------------------------------
dec = load(SP + "decomposition.yaml")
if "REQ-REP-006" in dec:
    print("decomposition.yaml already lists REQ-REP-006")
else:
    dec = once(dec, "      decides: [REQ-REP-005]\n", "      decides: [REQ-REP-005, REQ-REP-006]\n", "step 1 of N-0")
    save(SP + "decomposition.yaml", dec)
    print("patched decomposition.yaml")

# 5. goal and architecture ----------------------------------------------------------------------
goal = load(SP + "goals/G-MVP/goal.md")
if "| REQ-CHK-013 |" in goal:
    print("goals/G-MVP/goal.md already lists REQ-CHK-013")
else:
    reason = "A-52: shared by two subgoals (GL5); changed only by joint amendment"
    goal = after_line(goal, "| REQ-CHK-012 |", f"\n| REQ-CHK-013 | CORE, CORPUS | {reason} |\n| REQ-CHK-014 | CORE, CORPUS | {reason} |", "Frozen table")
    save(SP + "goals/G-MVP/goal.md", goal)
    print("patched goals/G-MVP/goal.md")

arch = load(SP + "architecture.sysml")
if "reqRep006" in arch:
    print("architecture.sysml already has reqRep006")
else:
    def link(t, after, rid, node, part):
        base = rid.title().replace("-", "")
        mod = "Spec_snakeoil::requirements" if not node else f"Spec_snakeoil_nodes_{node}::requirements"
        var = base[0].lower() + base[1:] + ("Node" if node else "")
        anchor = f"    satisfy {after} by {part[0]};\n"
        return once(t, anchor, anchor + f"    requirement {var} : {mod}::{base};\n    satisfy {var} by {part[1]};\n", var)
    arch = link(arch, "reqRep005", "REQ-REP-006", None, ("system", "system"))
    arch = link(arch, "reqEnv008Node", "REQ-ENV-009", "N_6_dev_environment", ("system.devEnvironment",) * 2)
    arch = link(arch, "reqEnv009Node", "REQ-ENV-010", "N_6_dev_environment", ("system.devEnvironment",) * 2)
    arch = link(arch, "reqChk012Node", "REQ-CHK-013", "N_5_reference_check", ("system.referenceCheck",) * 2)
    arch = link(arch, "reqChk013Node", "REQ-CHK-014", "N_5_reference_check", ("system.referenceCheck",) * 2)
    save(SP + "architecture.sysml", arch)
    print("patched architecture.sysml")
PY

# 6. protected checks ----------------------------------------------------------------------------
for f in tests/acceptance/devenv/test_supply_chain_a52.py tests/acceptance/refcheck/test_pin_hashes_a52.py; do
  if [ -f "$f" ] && ! cmp -s "$S/tree/$f" "$f"; then echo "$f exists and differs; nothing changed there" >&2; exit 1; fi
  mkdir -p "$(dirname "$f")"; cp "$S/tree/$f" "$f"
done
if git apply --check --reverse "$S/tests-a52.patch" 2>/dev/null; then
  echo "the patch of TC-ENV-002 and TC-REP-004 is already applied"
else
  git apply "$S/tests-a52.patch"; echo "patched TC-ENV-002 and TC-REP-004"
fi

# 7. product files -------------------------------------------------------------------------------
for f in requirements-dev.lock containers/Containerfile tools/pins.toml tools/make_sbom.py sbom.cdx.json \
         src/snakeoil/refcheck/checksum.py src/snakeoil/refcheck/pins.py src/snakeoil/refcheck/runner.py src/snakeoil/refcheck/fetch.py; do
  cp "$S/tree/$f" "$f"
done
echo "copied the files of the product"
echo "--- model_sync --write"
python3 "$SK/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write | tail -3
echo "installed. Next: stage 0 and 1 (./dev test, style, types), the container build, and the large checks (stage accept-pilot)"
