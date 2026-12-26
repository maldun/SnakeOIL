# Reuse map: G-BEHAVIOR.DEMAND

Sign with: M-x requirement-sign

Mode: review as usual
Reviewed by: Mal'Dun Finsterschreck
Date: 2026-12-23
Prototype branch: prototype/demand at `2c8bbac` · Foundation: to be merged into `goal/behavior.demand` after this map is signed
Share kept: 8 of 8 modules (3 as they are, 5 adapted, none rewritten or dropped), all of the code · Split re-evaluated: kept as is (`reader/demand.py` stays its own module; no new node)

Evidence from the validated commit: all seven outcomes met (`rounds/07/validation.md`); 1338 tests pass and 11 expect the old behaviour; `ruff format`, mypy `--strict`, pyright and ty pass. No tests exist yet for the new behaviour.

The task numbers are provisional until `plan.md` is written: T-52 foundation slice (adopt the parts, run the fixed tests), T-53 reading, T-54 writing.

| Module / file group | Requirement IDs | Decision | Task | Reason and evidence | Stand-in for |
|---|---|---|---|---|---|
| `vocabulary.py`, `__init__.py` | REQ-LIB-036, REQ-LIB-037, REQ-LIB-038, REQ-LIB-039 | keep+tests | T-52 | meets the requirements; mypy and ruff pass on the example forms | – |
| `model.py` | IF-006 | keep+tests | T-52 | the new fields match IF-006 version 2 | – |
| `reader/structure.py` | REQ-SRD-128, REQ-SRD-129, REQ-SRD-130, REQ-RDR-018 | keep+tests | T-52 | behaves as the amendments say (carry-over: adopt). Holds a second copy of the search for version classes; the copy goes with the adaption of `reader/requirements.py` | – |
| `reader/demand.py` | REQ-RQR-040 to REQ-RQR-043, REQ-RQR-045 to REQ-RQR-047, REQ-RQR-050, REQ-RQR-053, REQ-RQR-056 | adapt | T-53 | constants to a constants module; `_fold` and `BodyReader.read` over the complexity limit; `not 5` still folds (REQ-SYN-063); the missing `return True` must name the requirement (REQ-DGN-008) | – |
| `reader/requirements.py` | REQ-RQR-036 to REQ-RQR-039, REQ-RQR-048, REQ-RQR-051, REQ-RQR-052, REQ-RQR-054, REQ-RQR-055, REQ-RQR-057 to REQ-RQR-059 | adapt | T-53 | two new errors (REQ-RQR-058, 059); `requirement`, `function` and `values` over the complexity limit; 693 lines, so constraint reading may move to `reader/demand.py` | – |
| `support/expressions.py` | REQ-RQR-042, REQ-RQR-044, REQ-RQR-049 | adapt | T-53 | `tree` over the complexity limit | – |
| `support/rendering.py` | REQ-RQW-018, REQ-RQW-019, REQ-RQW-023 | adapt | T-54 | `level` and `render` over the complexity limit; the pilot rejects the result without the parentheses (probe in the binding map) | – |
| `writer/requirements.py` | REQ-RQW-016, REQ-RQW-017, REQ-RQW-020 to REQ-RQW-022, REQ-RQW-024, REQ-WRT-015 | adapt | T-54 | the scalar type names to a constants module; the pilot accepts the output. `always` on one condition among several and a value name of the library were not tried | – |
| `rounds/07/try/` (example models and `check.sh`) | – | keep | T-52 | used as inputs for the acceptance tests (carry-over: adopt); never protected checks themselves | – |
