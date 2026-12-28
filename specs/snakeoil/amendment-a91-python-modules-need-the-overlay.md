# Amendment A-91: a dotted module of Python needs the overlay (proposed)

Sign with: M-x requirement-sign

Status: proposed. From T-84 of G-IMPORT.PAIR. Kind: tighten.

## Today
`import os.path` and `from collections.abc import Sequence` name dotted modules of Python itself. Two approved requirements disagree about them:
- REQ-IMP-014 makes every import from a dotted module an error that says "not supported yet".
- REQ-SRD-093 (as changed by A-90) wants a warning for every module of Python.

The translate command gives the error, with a text that does not fit: "the import of 'os.path' from a folder is not supported yet: only files of the same folder can be imported".

## Direction (maldun, 2026-12-27, chat)
Such imports are for the overlay; in the core they stay errors. This is FR-27, which wants it for every Python module.

**The overlay needs no change.** Tried on 2026-12-27 at `548b3a6`: it runs models with `import os`, `import os.path`, `from collections.abc import Sequence` and `from math import *`, and leaves these imports out of the plain model (looked at for the first two).

## Rule in the core
| Import | Result |
|---|---|
| `import os.path`, `from collections.abc import Sequence` | error: a module of Python, needs the overlay (new) |
| `import os`, `from math import pi` | warning, as today, until G-OVERLAY.PLAIN makes it the same error (TC-SYN-002 changes there) |
| `from parts.engine import Engine` | error "not supported yet", until G-IMPORT.PACKAGES, as today |

## New requirement
**REQ-IMP-026 – Dotted module of Python** (group "Import faults", parent HR-016, Must, `Frozen: G-IMPORT`, `Binding: fixed`)
- Text: "If a model file imports from a dotted module of Python itself, then the SnakeOILSystem shall report an error saying that this import needs the overlay."
- Rationale: "The core runs nothing, so it cannot use such a module (FR-27). Example: `from collections.abc import Sequence`."

## Changed requirements
- **REQ-IMP-014**, text: "from a dotted module" becomes "from a dotted module that is not Python's own". Nothing else changes.
- **REQ-SRD-093**, text: "a module of Python itself" becomes "a module of Python itself without a dot in its name". Rationale, added: "Dotted modules: REQ-IMP-026." It is frozen for G-MVP, so the joint amendments of `goals/G-MVP/goal.md` get a row.

## New scenario and test
**TC-IMP-028** – Dotted module of Python (end-to-end, stage 1; TR-IMP-001 and 002 apply)
- Given: one model each with `import os.path` and `from collections.abc import Sequence`, in line 3
- When: each is translated
- Then: exit code 1, one error at line 3 that names the module and the overlay, and no result file

## Not decided here
`import os` could become the error now instead of with G-OVERLAY.PLAIN. That would also change TC-SYN-002 and TC-SRD-097, and maldun decided on 2026-12-27 to keep the warning until then.

For model files (`from engine import *`, `import Engine as E`) the overlay cannot help yet: it keeps the statement in the plain model, and the core refuses it there. It could write the names out one by one. That is a question for the goal G-IMPORT.HIDING or G-OVERLAY.PLAIN.

## Effect
- **Models:** none of the examples has such an import.
- **Code:** one branch in `model_set.py`.

## Install
After signing, the change is staged in `staging/a91/` with an install script that maldun runs; the test is red until the code is written.

Approved by: Mal'Dun Finsterschreck
Date: 2026-12-27
