# Amendment A-93: a requirement may not hide an import (proposed)

Sign with: M-x requirement-sign

Status: proposed. From finding F-2 of the Verify of G-IMPORT.PAIR. Kind: tighten. Joint amendment: both requirements are `Frozen: G-IMPORT`.

## Today
With `from engine import Engine` in a file, each of these translated without a message, and the pilot rejected the result:
- `@requirement(id="R-1")` on `def Engine(c: Car)`
- `@requirement(id="Engine")` or `id="engine"` on any requirement

SysML looks for `Engine` and `engine` in the requirement then, not in the other file. REQ-IMP-013 and REQ-IMP-017 speak of classes and usages only.

## Changed requirements
- **REQ-IMP-013**, text, new: "If a model file gives a class, a usage, a requirement or the id of a requirement the name of a module that the file imports, then the SnakeOILSystem shall report an error naming that name and its line."
- **REQ-IMP-017**, text, new: "If a model file defines a class or a requirement with a name that it also imports, or gives a requirement such a name as id, then the SnakeOILSystem shall report an error naming the name, the module and the line of the definition."

## Scenarios
TC-IMP-013 and TC-IMP-017 each get the cases of the list above that belong to them. Until then `tests/unit/test_import_pair_verify.py` protects them.

## Effect
- **Models:** none in the repository changes.
- **Code:** done before this amendment, at maldun's order (2026-12-28).
- `goals/G-IMPORT/goal.md` gets a row in the joint amendments.

## Install
After signing, the change is staged in `staging/a93/` with an install script that maldun runs.

Approved by: Mal'Dun Finsterschreck
Date: 2026-12-28
