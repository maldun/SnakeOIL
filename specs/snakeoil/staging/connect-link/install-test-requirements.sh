#!/usr/bin/env bash
# G-CONNECT.LINK: add TR-CON-015 to 025 and their group to the protected test-requirements.md.
# Run from the repository root (worktree of the goal), after maldun has read the blocks.
set -euo pipefail
here=specs/snakeoil/staging/connect-link
target=specs/snakeoil/test-requirements.md
[ -f "$here/test-requirements-add.md" ] || { echo "run from the repository root" >&2; exit 2; }
if grep -q '^### TR-CON-015 ' "$target"; then
    echo "refused: TR-CON-015 is already in $target" >&2
    exit 1
fi
python3 - "$target" "$here/test-requirements-add.md" <<'PY'
import re
import sys
from pathlib import Path

target, add = Path(sys.argv[1]), Path(sys.argv[2]).read_text()
text = target.read_text()
ids = re.findall(r"^### (TR-CON-\d+)", add, flags=re.M)
rows = [l for l in text.splitlines() if re.match(r"^\| \d+ \| ", l)]
last = rows[-1]
number = int(last.split("|")[1]) + 1
row = f"| {number} | Link checks | The checks of G-CONNECT.LINK | {', '.join(ids)} |"
text = text.replace(last + "\n", last + "\n" + row + "\n", 1)
text = text.rstrip("\n") + "\n\n" + add.rstrip("\n") + "\n"
target.write_text(text)
print(f"added {len(ids)} test requirements and group {number}")
PY
