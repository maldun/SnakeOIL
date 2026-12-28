"""List reader/demand.py under node N-2.2 (requirement-reader) in decomposition.yaml."""

import sys
from pathlib import Path

TARGET = Path("specs/snakeoil/decomposition.yaml")
OLD = "    - src/snakeoil/reader/requirements.py\n"
ENTRY = "    - src/snakeoil/reader/demand.py\n"

if not TARGET.is_file():
    sys.exit("run from the repository root")
text = TARGET.read_text(encoding="utf-8")
if ENTRY in text:
    print("already installed")
    sys.exit(0)
if text.count(OLD) != 1:
    sys.exit("expected exactly one entry for reader/requirements.py; nothing changed")
TARGET.write_text(text.replace(OLD, OLD + ENTRY), encoding="utf-8")
print("installed: reader/demand.py is part of node N-2.2")
