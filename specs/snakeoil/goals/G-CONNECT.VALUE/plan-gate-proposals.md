# Plan gate proposals: G-CONNECT.VALUE

Sign with: M-x requirement-sign

Two drafts of the agent for maldun to decide. Nothing here is in force. After signing, the agent copies the waivers into `prototype-tests.yaml` and the criterion into `test-spec.md` and the goal record.

## 1. Waivers of prototype tests

No prototype was built for this goal. `req_prototype_tests.py` lists all 31 requirements as neither tested nor waived (warnings). What was tried was tried without a recorded prototype test:

- **T1** (goal record and HR-007, 2026-12-25): the forms against ruff, `mypy --strict`, pyright, ty and Python; the pilot on the SysML of the variants and on `bind` between ports.
- **T2** (session of the red tests, 2026-12-25, scratch files that are not kept): with a throwaway `bind`, the four example models ran and passed the four checkers; the pilot accepted hand-written SysML with both `bind` forms, the bound attribute and `connect` through a part member without a warning.

| Requirements | Proposed reason |
|---|---|
| REQ-SYN-070, 071, 073, 074 | tried: T1, T2 (runs and passes the checkers with the values) |
| REQ-STR-044, 045, 046, REQ-SWR-068, 069 | tried: T2 (the pilot accepts the target SysML); REQ-STR-046 changes only the written name |
| REQ-SYN-072 | tried: T2 (`connect` through a part member) |
| REQ-DGN-035, 036, 037 | tried: T1 (the pilot warns only for unrelated types and accepts opposite directions, so the translator checks); the checks themselves are untried |
| REQ-SYN-065, 066, 067, 068, 069, REQ-LIB-041, 042, REQ-SRD-131, 132, 133, 134 | no prototype: forms read from the syntax tree, as the reader does for `connect` and `perform`; T2 covers running them |
| REQ-DGN-031, 032, 033, 034, 038, 039, 040 | no prototype: diagnostics of the reader, as for REQ-SRD-020; nothing new technically |

The one part nothing has tried is the reading itself (REQ-SRD-131 to 133). It is the content of T-65, so a fault shows in the second task.

The two general assumptions ASM-001 and ASM-002 are also listed by the check. They are older than this goal and are not proposed here.

## 2. Validation criterion

Replaces `VAL-nnn` in the exit criterion of the goal, and is added to the table in `test-spec.md`.

| ID | Criterion | How we check | Who | Agreement |
|---|---|---|---|---|
| VAL-005 | A person can state in a model of their own that values are equal or that a part hands its port on, and the result says what they meant | maldun writes a model that is not one of the examples: a reused closed part used twice, equal values, a shown value, a port handed on and a `connect` to one of the two; reads the SysML and judges each statement; then makes two mistakes on purpose and judges whether each message is enough to correct them without reading the documentation | maldun | descriptive |

Variant 3 (formulas) is not covered; the criterion is extended when variant 3 is planned.

Decided by: Mal'Dun Finsterschreck
Date: 2026-12-25
