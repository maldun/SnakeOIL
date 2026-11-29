#!/usr/bin/env bash
# Fixes the field order of ImportDecl and CommentDecl in the contract after patch-if-002-v6.sh (first version).
# A dataclass cannot put a field with a default before one without: ImportDecl is (package, name, line, public)
# and CommentDecl is (text, line, name, about). Run from the repository root:
#   bash specs/snakeoil/staging/slice8/patch-if-002-v6-fix.sh
# Safe to run twice; a backup is written next to the file.
set -euo pipefail
F=contracts/IF-002-structure-model.md
[ -f "$F" ] || { echo "run from the repository root" >&2; exit 2; }
cp "$F" "$F.bak-before-v6-fix"
python3 - "$F" <<'PY'
import sys
path = sys.argv[1]
text = open(path, encoding="utf-8").read()
pairs = [
    ("name: str (`TorqueValue`); public: bool (default False); line: int (from",
     "name: str (`TorqueValue`); line: int; public: bool (default False) (from"),
    ("text: list[str] (the lines); name: str or None (the variable of `Comment1 = comment(...)`); about: str or None (a definition name); line: int (a comment",
     "text: list[str] (the lines); line: int; name: str or None (default None; the variable of `Comment1 = comment(...)`); about: str or None (default None; a definition name) (a comment"),
]
for old, new in pairs:
    if new in text:
        continue
    if text.count(old) != 1:
        sys.exit(f"expected exactly one {old[:50]!r}; nothing changed")
    text = text.replace(old, new)
open(path, "w", encoding="utf-8").write(text)
print("patched", path)
PY
echo "done. Check: git diff $F ; delete $F.bak-before-v6-fix and commit."
