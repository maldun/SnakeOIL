#!/usr/bin/env bash
# Patches contracts/IF-002-structure-model.md from v7 to v8 (derivation forms of slice 9).
# Run from the repository root:  bash specs/snakeoil/staging/slice9/patch-if-002-v8.sh
# Safe to run twice (stops if the title already says v8); a backup is written next to the file.
set -euo pipefail
F=contracts/IF-002-structure-model.md
[ -f "$F" ] || { echo "run from the repository root" >&2; exit 2; }
if head -1 "$F" | grep -q "v8"; then echo "$F is already v8; nothing to do"; exit 0; fi
cp "$F" "$F.bak-before-v8"
python3 - "$F" <<'PY'
import sys
path = sys.argv[1]
lines = open(path, encoding="utf-8").read().split("\n")

def index(prefix):
    idx = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    if len(idx) != 1:
        sys.exit(f"expected exactly one row starting with {prefix!r}; nothing changed")
    return idx[0]

if lines[0] != "# IF-002 – structure model, v7":
    sys.exit("the title is not 'v7'; nothing changed")
lines[0] = "# IF-002 – structure model, v8"
i = index("| StructureModel |")
row = lines[i].rstrip()
assert row.endswith("|")
lines[i] = row[:-1].rstrip() + "; requirement_defs: list[RequirementDecl]; derivation_defs: list[DerivationDef]; usages: list[UsageDecl]; contexts: list[UsageContext] (all four default empty, v8) |"
j = index("| TransitionDef (v4) |")
lines[j + 1:j + 1] = [
    "| RequirementDecl (v8) | name: str; line: int; doc: list[str] (default empty) (a class derived from Requirement without a member besides its docstring) |",
    "| DerivationEnd (v8) | name: str; kind: \"original\" or \"derived\"; type: str (a requirement definition of the model); line: int |",
    "| DerivationDef (v8) | name: str; ends: list[DerivationEnd] (source order; exactly one original and at least one derived); line: int; doc: list[str] (default empty) (a class derived from Derivation) |",
    "| UsageDecl (v8) | name: str; type: str (a part class of the model); line: int; usages: list[UsageDecl] (default empty; the nested usages in source order) (a module-level `x = T(a=A())`) |",
    "| ContextRef (v8) | name: str (a module-level usage); line: int (`x = ref(x)` in a context) |",
    "| SatisfyDecl (v8) | name: str; requirement: str (a requirement definition of the model); path: list[str] (a module-level usage and nested usages, from `by=\"a.b\"`); line: int |",
    "| DerivationUse (v8) | definition: str (a derivation definition of the model); bindings: list[tuple[str, str]] (end name, SatisfyDecl name, in the order of the definition's ends); line: int; name: str or None (default None; the variable of an assigned call) |",
    "| UsageContext (v8) | name: str (the class name as written); line: int; members: list[ContextRef, SatisfyDecl or DerivationUse] (source order); doc: list[str] (default empty) (a class marked `@usage`) |",
]
text = "\n".join(lines)
old = "Versions 2 to 7 only add: version 1 to 6 models stay valid."
if text.count(old) != 1:
    sys.exit("the v7 closing sentence was not found; nothing changed")
new = ("Version 8 adds the derivation forms: requirement definitions, derivation definitions, module-level part usages and usage contexts, each list in source order; "
       "a derivation end names a requirement definition, a SatisfyDecl names one too and a path that starts with a module-level usage and follows nested usages (REQ-SRD-099 to REQ-SRD-105). "
       "Versions 2 to 8 only add: version 1 to 7 models stay valid.")
text = text.replace(old, new)
open(path, "w", encoding="utf-8").write(text)
print("patched", path)
PY
echo "done. Check:  git diff $F  and  PYTHONPATH=src .venv/bin/python -m pytest -q tests/acceptance/contract"
echo "Delete $F.bak-before-v8 after the check, then commit."
