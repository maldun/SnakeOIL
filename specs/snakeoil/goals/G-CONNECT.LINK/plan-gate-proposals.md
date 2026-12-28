# Plan gate proposals: G-CONNECT.LINK

Sign with: M-x requirement-sign

A draft of the agent for maldun to decide. Nothing here is in force. After signing, the agent copies the waivers into `prototype-tests.yaml`. The validation criterion VAL-007 was decided in the chat (2026-12-28) and is already in `test-spec.md` and the goal record; it is signed with the goal.

## Waivers of prototype tests

No prototype was built for this goal. What was tried, without a recorded prototype test:

- **T1** (goal record of G-CONNECT, 2026-12-24 and 2026-12-25): the pinned pilot accepts the SysML of variants 4 to 9 (`#|` lines of the sketch), and also reversed flows and interfaces and out to out without a warning.
- **T2** (Plan of LINK, 2026-12-28, scratch, not kept): two libraries tried against ruff, mypy --strict, pyright, ty and Python with the models of variants 4 to 9 and a model with formulas over a directed attribute (question 7). With the chosen one every model passes; the three type checkers report an unknown, missing or ill-typed end of a `Connection` or `Interface` call; `examples/lamp_actions.pyoil` keeps its findings unchanged. With it, the staged checks TC-CON-050 to 052 and the existing TC-CON-001 to 010, TC-LIB-016, 019, 020 pass.
- **T3** (Plan of LINK, 2026-12-28): today's translator on the variants: each refused for the missing form; a keyword given twice is accepted by `ast.parse`.

| Requirements | Proposed reason |
|---|---|
| REQ-LIB-044, 045, 046, 047, REQ-SYN-081, 089, 090 | tried: T2 |
| REQ-STR-051 to 058, REQ-SWR-073 to 078 | tried: T1 (the pilot accepts the target SysML) |
| REQ-DGN-056, 058 | tried: T1 (the pilot does not report them, so the translator checks) |
| REQ-DGN-062 | tried: T3 (the parser does not refuse a doubled keyword) |
| REQ-SYN-080, 082 to 088, REQ-SRD-139 to 145, REQ-DGN-057, 059 to 061, 063 to 070 | no prototype: forms and diagnostics read from the syntax tree, as the reader does for `bind` and `connect` (VALUE); nothing new technically |

The part nothing has tried is the reading itself (REQ-SRD-139 to 145); it is the content of T-96 to T-101, so a fault shows in the first slice.

Decided by: Mal'Dun Finsterschreck
Date: 2026-12-28
