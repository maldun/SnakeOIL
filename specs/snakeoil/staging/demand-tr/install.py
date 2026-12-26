"""Add the test requirements of G-BEHAVIOR.DEMAND to test-requirements.md."""

import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
TARGET = Path("specs/snakeoil/test-requirements.md")
ROW = "| {n} | Demand checks | – | TR-DEM-001, TR-DEM-002, TR-DEM-003, TR-DEM-004, TR-DEM-005 |\n"

if not TARGET.is_file():
    sys.exit("run from the repository root")
text = TARGET.read_text(encoding="utf-8")
if "TR-DEM-001" in text:
    print("already installed")
    sys.exit(0)
rows = list(re.finditer(r"^\| (\d+) \|[^\n]*\n", text, re.M))
if not rows:
    sys.exit("no group table found")
last = rows[-1]
text = text[: last.end()] + ROW.format(n=int(last.group(1)) + 1) + text[last.end() :]
new = (HERE / "test-requirements-demand.md").read_text(encoding="utf-8")
TARGET.write_text(text.rstrip("\n") + "\n" + new, encoding="utf-8")
print("installed: TR-DEM-001 to 005")
