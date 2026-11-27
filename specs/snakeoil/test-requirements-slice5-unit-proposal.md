# Proposal: test requirements for the unit and component checks of slice 5 (finding F-6a, A-13)

Draft by the agent, 2026-11-28, for maldun to paste into the protected `test-requirements.md`. Modelled on TR-SL2-001, TR-SL2-002 and TR-SL2-003. It gives every slice 5 check that `trace_check.py` reports as "no test requirement applies" an `Applies to:` line: TC-LIB-018, TC-SRD-030..046, TC-SWR-024..033. Delete this file after pasting.

## 1. In the Groups table, REPLACE these two rows
```
| 5 | Isolation | – | TR-GEN-003, TR-SL2-001, TR-SL2-008, TR-SL5-006 |
| 6 | Known answers | – | TR-SL2-002, TR-SL2-003, TR-SL5-004, TR-SL5-005 |
```

## 2. APPEND at the end of the file
```
### TR-SL5-004 – Located model sources credibility
- Applies to: TC-SRD-030, TC-SRD-031, TC-SRD-032, TC-SRD-033, TC-SRD-034, TC-SRD-035, TC-SRD-036, TC-SRD-037, TC-SRD-038, TC-SRD-039, TC-SRD-040, TC-SRD-041, TC-SRD-042, TC-SRD-043, TC-SRD-044, TC-SRD-045, TC-SRD-046, TC-RDR-012
- Requirement: REQ-SRD-029
- Group: Known answers
- Kind: unit
- Text: The model sources of the action reader checks shall be complete small files, and the expected line of every problem and element shall be the line of the statement as located in the source text (the check finds the line of a unique snippet), not a number copied from the reader's output.
- Rationale: The line numbers are the contract of IF-002 v3; reading them from the reader's own output would prove nothing. Locating the snippet in the source is an independent count that does not break when the sources change.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-SL5-005 – Exact action text credibility
- Applies to: TC-SWR-024, TC-SWR-025, TC-SWR-026, TC-SWR-027, TC-SWR-028, TC-SWR-029, TC-SWR-030, TC-SWR-031, TC-SWR-032, TC-SWR-033
- Requirement: REQ-SWR-022
- Group: Known answers
- Kind: unit
- Text: The expected SysML lines of the action writer checks shall be asserted as exact strings, including indentation, and the problems of the collision and reserved-name checks by kind, name and line.
- Rationale: The text is the product; any difference matters (same as TR-SL2-003). The golden text of the whole look-alike is covered by TR-SL5-001.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-SL5-006 – Slice 5 isolation credibility
- Applies to: TC-LIB-018, TC-SRD-030, TC-SRD-031, TC-SRD-032, TC-SRD-033, TC-SRD-034, TC-SRD-035, TC-SRD-036, TC-SRD-037, TC-SRD-038, TC-SRD-039, TC-SRD-040, TC-SRD-041, TC-SRD-042, TC-SRD-043, TC-SRD-044, TC-SRD-045, TC-SRD-046, TC-SWR-024, TC-SWR-025, TC-SWR-026, TC-SWR-027, TC-SWR-028, TC-SWR-029, TC-SWR-030, TC-SWR-031, TC-SWR-032, TC-SWR-033
- Requirement: REQ-SRD-029
- Group: Isolation
- Kind: setup
- Text: The unit checks of slice 5 shall run without network and without a container engine, build their models in memory or from small source strings, and write no file outside a temporary folder.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003). The real pilot is used only by the checks of stage 3 and 4.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft
```
