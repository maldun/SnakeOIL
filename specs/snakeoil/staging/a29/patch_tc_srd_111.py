"""A-29: TC-SRD-111 expects an error instead of a warning. `--check` changes nothing."""

import sys
from pathlib import Path

PATH = Path("tests/acceptance/reader/test_read_structure_slice9.py")
CHANGES = [
    ("def test_tc_srd_111_unreadable_context_content_is_a_warning() -> None:",
     "def test_tc_srd_111_unsupported_context_content_is_an_error() -> None:"),
    ('    """TC-SRD-111: a statement the reader cannot read is a warning, the rest stays.\n',
     '    """TC-SRD-111: a statement the reader cannot read is an error.\n'),
    ("    # Then one warning at that line, no error, and both declarations\n"
     "    assert errors(diagnostics) == []\n"
     '    (warning,) = [p for p in diagnostics.problems if p.kind == "warning"]\n'
     '    assert warning.line == line_of(source, "    x = 3")\n',
     "    # Then one error at that line, no other problem, and both declarations\n"
     "    (error,) = diagnostics.problems\n"
     '    assert error.kind == "error"\n'
     '    assert error.line == line_of(source, "    x = 3")\n'),
]

text = PATH.read_text()
for old, new in CHANGES:
    if new in text:
        continue
    if text.count(old) != 1:
        sys.exit(f"{PATH} is not as expected; nothing changed")
    print(f"--- {old}+++ {new}")
    text = text.replace(old, new)
if "--check" not in sys.argv:
    PATH.write_text(text)
