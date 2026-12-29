# Amendment A-90: relative imports are an error, not a warning (proposed)

Sign with: M-x requirement-sign

Status: approved. From Plan of G-IMPORT.PAIR. Kind: tighten.

## Today
REQ-SRD-093 (A-20) gives a warning for every foreign import, also for `from .engine import Engine`. It is from the time before models could import files. The approved REQ-IMP-014 makes a relative import an error that says "not supported yet", and REQ-IMP-008 makes a missing model file an error. The three contradict each other.

## Rule
| Import | Result |
|---|---|
| `import os`, `from os import path` (a module of Python itself) | warning, as today, until G-OVERLAY.PLAIN |
| `from typing import Literal`, `from __future__ import annotations` | no message, as today |
| `from .engine import Engine`, `from . import helper` | error "not supported yet" (REQ-IMP-014), until G-IMPORT.PACKAGES |
| `import numpy`, `from engine import Engine` without such a model file | error "not found" (REQ-IMP-008) |

The translate command behaves this way already since prototype round 04; only the words "not supported yet" are missing.

## Changed requirement (N-2.1)
**REQ-SRD-093 – Foreign import**
- Text, today: "If a model imports a module other than snakeoil, snakeoil.lib modules, typing and `__future__`, or imports relatively, then the StructureReader shall report a warning with the module and the line."
- Text, new: "If a model imports a module of Python itself other than typing and `__future__`, then the StructureReader shall report a warning with the module and the line."
- Rationale, added: "Relative imports and modules that are no part of Python: REQ-IMP-014 and REQ-IMP-008."

## Changed scenario and protected test
**TC-SRD-097** (`tests/acceptance/reader/test_read_structure_a20.py`)
- Given, new: `from __future__ import annotations`, `from typing import Literal` and `import os`
- Then, new: one warning, at `import os` naming os, and no error
- The test loses the line `from . import helper` and the second expected warning. TC-IMP-014 checks the relative import instead.

## Effect
- **Models:** none of the examples has a relative import.
- **Order:** installed together with the tests of G-IMPORT.PAIR, so that no case is unchecked in between.

## Install
After signing, the change is staged in `staging/a90/` with an install script that maldun runs.

Approved by: Mal'Dun Finsterschreck
Date: 2026-12-27
