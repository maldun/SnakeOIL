#!/usr/bin/env bash
# Amendment A-59: behaviour that only the code states gets requirements (M-6, L-7 of
# verification-report-g-mvp-4.md): REQ-TRN-004 to 008, REQ-DGN-006 and 007.
#  1. requirements.md: the seven blocks (status Draft), group rows, matrix rows.
#  2. test-spec.md: TC-TRN-014 to 008, TC-DGN-006 and 007 (rows and sections).
#  3. test-requirements.md: TR-A59-001 (protected).
#  4. decomposition.yaml (protected): step 6 of N-0 also decides the seven.
#  5. architecture.sysml: the satisfy links.
#  6. Protected checks (tests/acceptance): the moved unit checks (translate/test_output_a59.py,
#     translate/test_output_encoding_a59.py, diagnostics/test_numbers_a59.py) and the new ones
#     (translate/test_input_a59.py, diagnostics/test_long_names_a59.py). The three unit files they
#     replace are removed (git rm); the one check that did not belong (REQ-SRD-051) stays a unit
#     check in tests/unit/test_trigger_not_none_a59.py.
#  7. model_sync --write.
# Run from the repository root:  bash specs/snakeoil/staging/a59/install-a59.sh
# Safe to run twice. Commits nothing.
set -euo pipefail
S=specs/snakeoil/staging/a59
SK="${SKILLS_DIR:-$HOME/.claude/skills}"
[ -f "$S/test-requirements-a59.txt" ] && [ -f specs/snakeoil/requirements.md ] || { echo "run from the repository root" >&2; exit 2; }

python3 - "$S" <<'PY'
import re, sys
S = sys.argv[1]
SP = "specs/snakeoil/"
NEW = ["REQ-TRN-004", "REQ-TRN-005", "REQ-TRN-006", "REQ-TRN-007", "REQ-TRN-008", "REQ-DGN-006", "REQ-DGN-007"]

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

def tc(r):
    return f"TC-TRN-{int(r[-3:]) + 10:03d}" if r.startswith("REQ-TRN") else "TC-" + r[4:]

def block(rid, title, group, text, why, parent, priority, tc, whole):
    return (f"### {rid} – {title}\n- Level: top   Subject: SnakeOILSystem\n- Group: {group}\n- Text: {text}\n"
            f"- Rationale: {why}\n- Parent: {parent}\n- Priority: {priority}\n- Verification method: Test\n"
            f"- Acceptance criterion: the scenario of the check passes with the stated values\n"
            f"- Whole-node: {whole}\n- Verified by: {tc}\n- Status: Draft\n- History: A-59 proposed 2026-12-21\n\n")

WHOLE = "needs reader and writer together; decided on the whole translator at integration step 6 of N-0"
TRN = [
    ("REQ-TRN-004", "Output encoding", "The SnakeOILSystem shall write the SysML text as UTF-8, to a file and to standard output, whatever the locale, and shall name the package after the file name in the same way in every locale.",
     "M-6 of report 4 (H-1 of report 3): the output was written in the encoding of the locale, and `grün.pyoil` gave another package name in a Latin-1 locale. A model must give the same text on every machine (NFR-2)."),
    ("REQ-TRN-005", "Output written into", "When the output path names an existing file or a device, the SnakeOILSystem shall write into it and shall not replace it, so that its owner, mode and links stay.",
     "M-6 of report 4: a new file in place of the old one loses the owner, the mode and the access lists, turns a link into a file and breaks `-o /dev/stdout` in a log."),
    ("REQ-TRN-006", "Failed write", "If writing the output fails, then the SnakeOILSystem shall put the old content back, shall leave no new file, shall say so if the old content cannot be put back, and shall end with exit code 2.",
     "M-6 of report 4: a full disk or a text that cannot be encoded must not destroy the last good output; exit code 2 as in REQ-TRN-002."),
    ("REQ-TRN-007", "Output is not the model", "If the output path is the model file, then the SnakeOILSystem shall write nothing, name the file in a message and end with exit code 2.",
     "M-6 of report 4: `translate m.pyoil -o m.pyoil` would replace the model by its translation. A link to the model is the model."),
    ("REQ-TRN-008", "Model file encoding", "The SnakeOILSystem shall read the model file as UTF-8 with or without a byte order mark and, if it is not valid UTF-8, shall say so and end with exit code 2.",
     "M-6 of report 4: editors on some systems write the mark; a model with a byte that is no UTF-8 is a failure of the call, not an error of the model, and not a stack trace."),
]
DGN = [
    ("REQ-DGN-006", "Integer range", "If an integer in an attribute default, a constraint, a guard or a trigger is outside -2147483647 to 2147483647, then the SnakeOILSystem shall report an error that names the place and the range, and shall read the limits themselves.",
     "M-2 of report 3, M-6 of report 4: the pilot implementation cannot read a larger integer, so a translation with exit 0 would be a file the pilot rejects (NFR-3).", "Must"),
    ("REQ-DGN-007", "Long names in messages", "If a message names source text longer than 40 characters, then the SnakeOILSystem shall cut it to 37 characters and end it with `...`, and shall name an integer too long to print \"a very long number\".",
     "L-7 of report 4: a message that quotes a whole statement is unreadable; a literal of 5000 digits was once reported as `Constant`.", "Should"),
]

top = load(SP + "requirements.md")
if "### REQ-TRN-004" in top:
    print("requirements.md already has the A-59 requirements")
else:
    top = add_to_group(top, "Translation command", "REQ-TRN-004, REQ-TRN-005, REQ-TRN-006, REQ-TRN-007, REQ-TRN-008", "groups")
    top = add_to_group(top, "Problems and diagnostics", "REQ-DGN-006, REQ-DGN-007", "groups")
    trn = "".join(block(r, t, "Translation command", x, w, "FR-2", "Must", tc(r), WHOLE) for r, t, x, w in TRN)
    dgn = "".join(block(r, t, "Problems and diagnostics", x, w, "NFR-3, FR-13", p, tc(r), WHOLE) for r, t, x, w, p in DGN)
    top = once(top, "### REQ-REP-001 – Identical output\n", dgn + "### REQ-REP-001 – Identical output\n", "DGN blocks")
    nxt = re.search(r"^### REQ-TRN-003 – .*$", top, re.M)
    end = top.find("\n### ", nxt.end())
    if end < 0:
        sys.exit("REQ-TRN-003 has no successor; nothing changed in this file")
    top = top[:end + 1] + trn + top[end + 1:]
    top = after_line(top, "| REQ-DGN-005 |", "".join(f"\n| {r} | top | NFR-3, FR-13 | SnakeOILSystem | – | – | {tc(r)} | Draft |" for r, *_ in DGN), "matrix DGN")
    top = after_line(top, "| REQ-TRN-003 |", "".join(f"\n| {r} | top | FR-2 | SnakeOILSystem | – | – | {tc(r)} | Draft |" for r, *_ in TRN), "matrix TRN")
    save(SP + "requirements.md", top)
    print("patched requirements.md")

ts = load(SP + "test-spec.md")
if "TC-TRN-014" in ts:
    print("test-spec.md already has the A-59 cases")
else:
    ts = after_line(ts, "| TC-TRN-003 |", "\n".join([""] + [
        "| TC-TRN-014 | REQ-TRN-004 | component | a model with umlauts in the file name and in a docstring, an ASCII and a Latin-1 locale | the file and standard output are UTF-8 in both locales; the package is `Grün` | exact (stage 1) |",
        "| TC-TRN-015 | REQ-TRN-005 | component | an existing output file with a mode and a link, a device, a log behind `/dev/stdout` | the file keeps its mode, a link stays a link, a device and the log are written into and not replaced | exact (stage 1) |",
        "| TC-TRN-016 | REQ-TRN-006 | component | a write that fails (a size limit, a read-only file, a link loop, an unencodable text) | old content back, no new file, exit 2; if the old content cannot be put back the message says so | exact (stage 1) |",
        "| TC-TRN-017 | REQ-TRN-007 | component | the model as its own output, and a link to it | nothing written, the file named, exit 2, the model unchanged | exact (stage 1) |",
        "| TC-TRN-018 | REQ-TRN-008 | component | a model with and without `EF BB BF`, a model with the byte 0xff | the same text for the first two; for the third a message that the file is not valid UTF-8, exit 2, no output | exact (stage 1) |"]), "test-spec TRN rows")
    ts = after_line(ts, "| TC-DGN-005 |", "\n".join([""] + [
        "| TC-DGN-006 | REQ-DGN-006 | component | 1 | integer defaults, constraints, guards and triggers at 2147483647, 2147483648, -2147483647, -2147483648 and 10^26; a float 1e300 | the first and the third and the float are read; each of the others is one error naming the place and the range | exact (stage 1) |",
        "| TC-DGN-007 | REQ-DGN-007 | component | 1 | an unsupported statement of 41 and one of 40 characters; a hexadecimal literal of 5000 digits | the first is named with 37 characters and `...`, the second whole; the literal is named \"a very long number\" | exact (stage 1) |"]), "test-spec DGN rows")
    def section(t, heading_start, text):
        start = t.index(heading_start)
        nxt = t.find("\n### ", start + 5)
        return t[:nxt] + "\n" + text.rstrip("\n") + t[nxt:]
    trn_sections = """
### TC-TRN-014 – The output is UTF-8 in every locale
- Verifies: REQ-TRN-004
- Given: a model whose file name and docstring have umlauts, and a locale that cannot write them (ASCII, Latin-1)
- When: the model is translated into a file and to standard output
- Then: both are UTF-8; the package is named `Grün` in every locale

### TC-TRN-015 – An existing output is written into
- Verifies: REQ-TRN-005
- Given: an output file with a mode and a link to it, a device, and a log that `/dev/stdout` is redirected to
- When: a model is translated into each
- Then: the file keeps its mode; the link stays a link; the device and the log are written into and what follows in the log is kept

### TC-TRN-016 – A failed write leaves the old output
- Verifies: REQ-TRN-006
- Given: an output file with content, and a write that fails (a size limit, a read-only file, a link loop, a text that no encoding can write)
- When: the model is translated into it
- Then: the exit code is 2, the old content is back and no new file is left
- And: if the old content cannot be put back, the message says so

### TC-TRN-017 – The model is never the output
- Verifies: REQ-TRN-007
- Given: a model, and the model itself or a link to it as the output
- When: `translate m.pyoil -o m.pyoil` is run
- Then: the file is named, the exit code is 2 and the model is unchanged

### TC-TRN-018 – The model file is read as UTF-8
- Verifies: REQ-TRN-008
- Given: a model with and without a byte order mark, and a model with the byte 0xff
- When: each is translated
- Then: the first two give the same text; the third gives "the file is not valid UTF-8", exit code 2 and no output
"""
    dgn_sections = """
### TC-DGN-006 – An integer outside the range is an error
- Verifies: REQ-DGN-006
- Given: integers 2147483647, -2147483647, 2147483648, -2147483648 and 10^26 as attribute defaults and in a constraint, a guard and a trigger
- When: the model is read
- Then: the first two are read; each of the others is one error that names the place and the range
- And: a float of 1e300 is read

### TC-DGN-007 – Long names are cut
- Verifies: REQ-DGN-007
- Given: an unsupported statement of 41 characters, one of 40 characters and a hexadecimal literal of 5000 digits in a constraint
- When: the model is read
- Then: the first is named with its first 37 characters and `...`, the second whole, the literal as "a very long number"
"""
    ts = section(ts, "### TC-TRN-003 –", trn_sections)
    ts = section(ts, "### TC-DGN-005 –", dgn_sections)
    save(SP + "test-spec.md", ts)
    print("patched test-spec.md")

tr = load(SP + "test-requirements.md")
if "TR-A59-001" in tr:
    print("TR-A59 is already in test-requirements.md")
else:
    tr = add_to_group(tr, "Known answers", "TR-A59-001", "test-requirements.md")
    save(SP + "test-requirements.md", tr.rstrip("\n") + "\n\n" + load(S + "/test-requirements-a59.txt").strip("\n") + "\n")
    print("patched test-requirements.md")

dec = load(SP + "decomposition.yaml")
if "REQ-TRN-004" in dec:
    print("decomposition.yaml already lists the A-59 requirements")
else:
    dec = once(dec, "REQ-TRN-001, REQ-TRN-002, REQ-TRN-003, ", "REQ-TRN-001, REQ-TRN-002, REQ-TRN-003, " + ", ".join(NEW) + ", ", "step 6 of N-0")
    save(SP + "decomposition.yaml", dec)
    print("patched decomposition.yaml")

arch = load(SP + "architecture.sysml")
if "reqTrn004" in arch:
    print("architecture.sysml already has the links")
else:
    def link(t, after, rid, part):
        var = "req" + rid[4:].title().replace("-", "")
        mod = "Spec_snakeoil::requirements::Req" + rid[4:].title().replace("-", "")
        anchor = f"    satisfy {after} by {part};\n"
        return once(t, anchor, anchor + f"    requirement {var} : {mod};\n    satisfy {var} by {part};\n", var)
    prev = "reqTrn003"
    for rid in NEW[:5]:
        arch = link(arch, prev, rid, "system")
        prev = "req" + rid[4:].title().replace("-", "")
    arch = link(arch, "reqDgn005", "REQ-DGN-006", "system.diagnostics")
    arch = link(arch, "reqDgn006", "REQ-DGN-007", "system.diagnostics")
    save(SP + "architecture.sysml", arch)
    print("patched architecture.sysml")
PY

# 6. checks ---------------------------------------------------------------------------------------
for f in $(cd "$S/tree" && find tests -name '*.py' | sort); do
  if [ -f "$f" ] && ! cmp -s "$S/tree/$f" "$f"; then echo "$f exists and differs; nothing changed there" >&2; exit 1; fi
  mkdir -p "$(dirname "$f")"; cp "$S/tree/$f" "$f"
done
for f in test_output_findings.py test_output_encoding.py test_number_limits.py; do
  if [ -f "tests/unit/$f" ]; then git rm -q "tests/unit/$f"; echo "moved $f"; else echo "$f already moved"; fi
done
echo "--- model_sync --write"
python3 "$SK/dev-workflow/scripts/model_sync.py" --spec-dir specs/snakeoil --write | tail -3
echo "--- checks"
.venv/bin/ruff format --check tests | tail -1
.venv/bin/ruff check tests | tail -1
.venv/bin/pytest -q tests/acceptance/translate tests/acceptance/diagnostics tests/unit/test_trigger_not_none_a59.py 2>&1 | tail -1
echo "installed. Next: read 'git status', approve the seven requirements in Emacs, model_sync --write, commit."
