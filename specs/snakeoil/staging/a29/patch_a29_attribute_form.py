"""A-29 test fix: a scalar member is written `attribute[int]`. `--check` changes nothing."""

import sys
from pathlib import Path

PATH = Path("tests/acceptance/writer/test_write_structure_a29.py")
CHANGES = [
    ("    Requirement, connect, flow, perform, ref, satisfy, usage,\\n",
     "    Requirement, attribute, connect, flow, perform, ref, satisfy, usage,\\n"),
    ('    "    count: int\\n"\n', '    "    count: attribute[int]\\n"\n'),
    ("    max_safe: int\\n    maxSafe: int\\n",
     "    max_safe: attribute[int]\\n    maxSafe: attribute[int]\\n"),
]

text = PATH.read_text()
for old, new in CHANGES:
    if new in text:
        continue
    if text.count(old) != 1:
        sys.exit(f"{PATH} is not as expected ({old!r}); nothing changed")
    print(f"- {old!r}\n+ {new!r}")
    text = text.replace(old, new)
if "--check" not in sys.argv:
    PATH.write_text(text)
