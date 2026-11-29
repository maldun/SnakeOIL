#!/usr/bin/env bash
# Patches contracts/IF-002-structure-model.md from v5 to v6 (package forms of slice 8).
# Run from the repository root:  bash specs/snakeoil/staging/slice8/patch-if-002-v6.sh
# Safe to run twice (stops if the title already says v6); a backup is written next to the file.
set -euo pipefail
F=contracts/IF-002-structure-model.md
[ -f "$F" ] || { echo "run from the repository root" >&2; exit 2; }
if head -1 "$F" | grep -q "v6"; then echo "$F is already v6; nothing to do"; exit 0; fi
cp "$F" "$F.bak-before-v6"
python3 - "$F" <<'PY'
import sys
path = sys.argv[1]
lines = open(path, encoding="utf-8").read().split("\n")

def edit_row(prefix, addition):
    idx = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    if len(idx) != 1:
        sys.exit(f"expected exactly one row starting with {prefix!r}; nothing changed")
    row = lines[idx[0]].rstrip()
    if not row.endswith("|"):
        sys.exit(f"row {prefix!r} does not end with a pipe; nothing changed")
    lines[idx[0]] = row[:-1].rstrip() + "; " + addition + " |"

def insert_after(prefix, new_rows):
    idx = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    if len(idx) != 1:
        sys.exit(f"expected exactly one row starting with {prefix!r}; nothing changed")
    lines[idx[0] + 1:idx[0] + 1] = new_rows

if lines[0] != "# IF-002 – structure model, v5":
    sys.exit("the title is not 'v5'; nothing changed")
lines[0] = "# IF-002 – structure model, v6"
edit_row("| StructureModel |", "doc: list[str] (default empty, v6; the lines of the module docstring); imports: list[ImportDecl]; aliases: list[AliasDecl]; comments: list[CommentDecl] (all three default empty, v6)")
common = "doc: list[str] (default empty, v6; the lines of the class docstring); visibility: \"private\", \"public\" or None (default None, v6)"
edit_row("| PartDef |", common)
edit_row("| AttributeType (v2) |", common)
edit_row("| PortDefinition (v2) |", common)
insert_after("| PortDefinition (v2) |", [
    "| ImportDecl (v6) | package: str (the SysML library package, `ISQ`); name: str (`TorqueValue`); line: int; public: bool (default False) (from `from snakeoil.lib.isq import TorqueValue`, public by `public_import`) |",
    "| AliasDecl (v6) | name: str; target: str (a definition name as written, or the qualified library name `ISQ::TorqueValue`); line: int; doc: list[str] (default empty); comments: list[list[str]] (default empty; the lines of each comment about the alias) |",
    "| CommentDecl (v6) | text: list[str] (the lines); line: int; name: str or None (default None; the variable of `Comment1 = comment(...)`); about: str or None (default None; a definition name) (a comment about an alias is in the alias, not here) |",
])
text = "\n".join(lines)
old = "Versions 2 to 5 only add: version 1 to 4 models stay valid."
if text.count(old) != 1:
    sys.exit("the v5 closing sentence was not found; nothing changed")
new = ("Version 6 adds the package forms: imports, aliases, comments and documentation; imports, aliases and comments keep the source order; "
       "an alias target names a definition of the model or a library member; a comment `about` names a definition of the model; "
       "a module alias (`import snakeoil.lib.isq as isq`) adds no ImportDecl; the type of an AttributeDef may be a qualified library name. "
       "Versions 2 to 6 only add: version 1 to 5 models stay valid.")
text = text.replace(old, new)
open(path, "w", encoding="utf-8").write(text)
print("patched", path)
PY
echo "done. Check:  git diff $F  and  PYTHONPATH=src .venv/bin/python -m pytest -q tests/acceptance/contract"
echo "Delete $F.bak-before-v6 after the check, then commit."
