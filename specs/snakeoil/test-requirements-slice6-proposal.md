# Proposal: test requirements for the checks of slice 6 (Snake, G-MVP.SNAKE)

Draft by the agent, 2026-11-28, for maldun to paste into the protected `test-requirements.md`. Modelled on TR-SL5-001..006 (the slice 5 proposal `test-requirements-slice5-unit-proposal.md` is pasted first or together with this one). It gives every slice 6 check an `Applies to:` line: TC-LIB-022..024, TC-RDR-013, TC-WRT-008, TC-SRD-047..056, TC-SWR-034..039, TC-TRN-006, SMOKE-TRN-004. Delete this file after pasting.

## 1. In the Groups table, REPLACE these rows (they include the rows of the slice 5 proposal)
```
| 5 | Isolation | – | TR-GEN-003, TR-SL2-001, TR-SL2-008, TR-SL5-006, TR-SL6-005 |
| 6 | Known answers | – | TR-SL2-002, TR-SL2-003, TR-SL5-004, TR-SL5-005, TR-SL6-002, TR-SL6-003 |
| 8 | Type check | – | TR-SL2-005, TR-SL5-003, TR-SL6-004 |
| 11 | Stand-in fidelity | – | TR-SL4-001, TR-SL5-001, TR-SL6-001 |
```

## 2. APPEND at the end of the file
```
### TR-SL6-001 – Snake model is a faithful stand-in credibility
- Applies to: TC-LIB-024, TC-RDR-013, TC-WRT-008, TC-TRN-006, SMOKE-TRN-004
- Requirement: REQ-REF-006
- Group: Stand-in fidelity
- Kind: setup
- Text: The Snake model `examples/snake.pyio` shall use every state machine construct of REQ-BEH-001 to REQ-BEH-006 (a machine with a subject, an initial state, states with entry and exit actions, transitions with a guard; the trigger lambda is covered by the unit checks TC-SRD-051, TC-SWR-037 and TC-LIB-023) and the structure forms of the Snake sketch of round 01, and no other construct.
- Rationale: The Snake model is the acceptance example of G-MVP.SNAKE (OC-1, OC-2); it must stand for the whole state machine vocabulary, so that a pass means all forms work. Its golden text is accepted by the real pilot (PRT-12, release 2026-09.1).
- Credibility aspect: stand-in fidelity
- Verified by: review of the example against `prototype/rounds/01/snake_sketch.pyio` at the plan gate
- Status: Draft

### TR-SL6-002 – Located state machine sources credibility
- Applies to: TC-SRD-047, TC-SRD-048, TC-SRD-049, TC-SRD-050, TC-SRD-051, TC-SRD-052, TC-SRD-053, TC-SRD-054, TC-SRD-055, TC-SRD-056, TC-RDR-013
- Requirement: REQ-SRD-047
- Group: Known answers
- Kind: unit
- Text: The model sources of the state machine reader checks shall be complete small files, and the expected line of every problem and element shall be the line of the statement as located in the source text (the check finds the line of a unique snippet), not a number copied from the reader's output.
- Rationale: The line numbers are the contract of IF-002 v4; reading them from the reader's own output would prove nothing (same as TR-SL5-004).
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-SL6-003 – Exact state text credibility
- Applies to: TC-SWR-034, TC-SWR-035, TC-SWR-036, TC-SWR-037, TC-SWR-038, TC-SWR-039
- Requirement: REQ-SWR-030
- Group: Known answers
- Kind: unit
- Text: The expected SysML lines of the state machine writer checks shall be asserted as exact strings, including indentation and the comment of an action, and the problems of the name checks by kind, name and line.
- Rationale: The text is the product; any difference matters (same as TR-SL2-003 and TR-SL5-005). The golden text of the whole Snake model is covered by TR-SL6-001.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-SL6-004 – State machine type check credibility
- Applies to: TC-LIB-023, TC-LIB-024
- Requirement: REQ-LIB-024
- Group: Type check
- Kind: setup
- Text: The type checks of the state machine forms shall use strict mypy and ruff of the versions in the lock file on a copy of the committed example or snippet, with the rules of the project.
- Rationale: Models must pass the checkers people use (FR-1, OC-2). The forms to watch are a lambda trigger that reads a feature of the subject (`g.key_in`), a guard function whose parameter has no annotation, and the class attributes `subject` and `initial`; the spike of T-29 settles them.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft

### TR-SL6-005 – Slice 6 isolation credibility
- Applies to: TC-LIB-022, TC-SRD-047, TC-SRD-048, TC-SRD-049, TC-SRD-050, TC-SRD-051, TC-SRD-052, TC-SRD-053, TC-SRD-054, TC-SRD-055, TC-SRD-056, TC-SWR-034, TC-SWR-035, TC-SWR-036, TC-SWR-037, TC-SWR-038, TC-SWR-039
- Requirement: REQ-SRD-047
- Group: Isolation
- Kind: setup
- Text: The unit checks of slice 6 shall run without network and without a container engine, build their models in memory or from small source strings, and write no file outside a temporary folder.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003). The real pilot is used only by the checks of stage 3 and 4.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft
```
