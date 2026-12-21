#!/usr/bin/env bash
# Patches contracts/IF-002-structure-model.md from v4 to v5 (structure forms of slice 7).
# Run from the repository root:  bash specs/snakeoil/staging/slice7/patch-if-002-v5.sh
# Safe to run twice (stops if the title already says v5); a backup is written next to the file.
set -euo pipefail
F=contracts/IF-002-structure-model.md
[ -f "$F" ] || { echo "run from the repository root" >&2; exit 2; }
if head -1 "$F" | grep -q "v5"; then echo "$F is already v5; nothing to do"; exit 0; fi
cp "$F" "$F.bak-before-v5"
python3 - "$F" <<'PY'
import sys
path = sys.argv[1]
text = open(path, encoding="utf-8").read()

def replace_once(old, new):
    global text
    if text.count(old) != 1:
        sys.exit(f"expected exactly one occurrence of: {old[:70]!r}; nothing changed")
    text = text.replace(old, new)

replace_once("# IF-002 – structure model, v4", "# IF-002 – structure model, v5")
replace_once(
    "| PartDef | name: str; line: int; members: list[AttributeDef, PartUsage, PortDecl, SignaturePort, PortUsage, NestedPart, Interface or Perform (Perform: v3)] |",
    "| PartDef | name: str; line: int; members: list[AttributeDef, PartUsage, PortDecl, SignaturePort, PortUsage, NestedPart, Interface or Perform (Perform: v3)]; abstract: bool (default False, v5); general_types: list[str] (default empty, v5; part class names in source order) |",
)
replace_once(
    "| PartUsage | name: str; type: str; line: int |",
    "| PartUsage | name: str; type: str; line: int; reference: bool (default False, v5); lower: int and upper: int or None (v5; the multiplicity, default 1 and 1 meaning none written; `Many[P]` is 0 and None, written `[*]`); subsets: str or None (v5; the member name as written in the source); redefines: str or None (v5; the member name as written in the source) |",
)
replace_once(
    "| AttributeType (v2) | name: str; line: int (an attribute definition, `class X(Attribute)`) |",
    "| AttributeType (v2) | name: str; line: int; members: list[AttributeDef] (default empty, v5; the attribute usages of the attribute definition; a `default` is kept as in a part) (an attribute definition, `class X(Attribute)`) |",
)
marker = "\nProvider functions:"
add = (
    " Version 5 adds the structure forms: a general type names a part class of the model; `subsets` names a part member of the same class, "
    "`redefines` a part member of a general type (the reader checks both, REQ-SRD-068, REQ-SRD-070); `lower <= upper`; "
    "the type of an AttributeDef may be an attribute definition of the model (REQ-SRD-060); the writer camel-cases the member names. "
    "Versions 2 to 5 only add: version 1 to 4 models stay valid."
)
if text.count(marker) != 1:
    sys.exit("'Provider functions:' line not found; nothing changed")
head, tail = text.split(marker)
head = head.rstrip("\n")
if "Versions 2, 3 and 4 only add: version 1 to 3 models stay valid." in head:
    head = head.replace(" Versions 2, 3 and 4 only add: version 1 to 3 models stay valid.", "")
else:
    sys.exit("the v4 closing sentence of the Rules line was not found; nothing changed")
text = head + add + "\n" + marker.lstrip("\n") + tail
open(path, "w", encoding="utf-8").write(text)
print("patched", path)
PY
echo "done. Check:  git diff $F  and  PYTHONPATH=src .venv/bin/python -m pytest -q tests/acceptance/contract"
echo "Delete $F.bak-before-v5 after the check, then commit."
