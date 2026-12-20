# Proposal: test requirements of slice 7 (TR-SL7-001..005)

For maldun: paste into the protected `specs/snakeoil/test-requirements.md` (the agent may not edit it). Written 2026-11-29. Scenarios: `test-spec.md` (TC-LIB-025..029, TC-SRD-059..070, TC-RDR-014, TC-SWR-041..047, TC-WRT-009, TC-TRN-007, TC-REF-007, SMOKE-TRN-005). The IDs TC-SWR-037..043 of the first draft were renumbered to TC-SWR-041..047, because slice 6 already holds TC-SWR-037..040.

## Groups table
Add to the Groups table (keep the other ids of each row):
- row 5 Isolation: TR-SL7-005
- row 6 Known answers: TR-SL7-002, TR-SL7-003
- row 8 Type check: TR-SL7-004
- row 11 Stand-in fidelity: TR-SL7-001

## New test requirements (append after TR-SL6-005)

### TR-SL7-001 – Corpus examples are faithful stand-ins credibility
- Applies to: TC-LIB-029, TC-RDR-014, TC-WRT-009, TC-TRN-007, SMOKE-TRN-005, TC-REF-007
- Requirement: REQ-REF-007
- Group: Stand-in fidelity
- Kind: setup
- Text: The four examples `examples/corpus_parts.pyio`, `corpus_generalization.pyio`, `corpus_subsetting.pyio` and `corpus_redefinition.pyio` shall hold every structure form of REQ-SYN-023 to REQ-SYN-029 and the same elements as OMG training lessons 02 to 05, with the deviations of `docs/deviations.md` (the named redefinition instead of the anonymous one, D-11) as the only differences, and no other construct.
- Rationale: The examples are the acceptance examples of slice 7 (OC-1, OC-2 of G-MVP.CORPUS); a pass has to mean that the OMG forms work. The golden texts are the target forms accepted by the real pilot (PRT-13 to PRT-17, release 2026-09.1).
- Credibility aspect: stand-in fidelity
- Verified by: review of the examples against the OMG files in `third_party/omg-examples/` at the plan gate
- Status: Draft

### TR-SL7-002 – Located structure form sources credibility
- Applies to: TC-SRD-059, TC-SRD-060, TC-SRD-061, TC-SRD-062, TC-SRD-063, TC-SRD-064, TC-SRD-065, TC-SRD-066, TC-SRD-067, TC-SRD-068, TC-SRD-069, TC-SRD-070, TC-RDR-014
- Requirement: REQ-SRD-059
- Group: Known answers
- Kind: unit
- Text: The model sources of the structure form reader checks shall be complete small files, and the expected line of every problem and element shall be the line of the statement as located in the source text (the check finds the line of a unique snippet), not a number copied from the reader's output.
- Rationale: The line numbers are the contract of IF-002 v5; reading them from the reader's own output would prove nothing (same as TR-SL5-004 and TR-SL6-002).
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-SL7-003 – Exact structure form text credibility
- Applies to: TC-SWR-041, TC-SWR-042, TC-SWR-043, TC-SWR-044, TC-SWR-045, TC-SWR-046, TC-SWR-047, TC-TRN-007
- Requirement: REQ-SWR-037
- Group: Known answers
- Kind: unit
- Text: The expected SysML lines of the structure form writer checks shall be asserted as exact strings, including indentation, the order of keywords (`ref part`, `abstract part def`, `:>`, the multiplicity directly after the type, then `subsets` or `redefines`) and the separators.
- Rationale: The text is the product; any difference matters (same as TR-SL2-003, TR-SL5-005 and TR-SL6-003). The golden texts of the whole examples are covered by TR-SL7-001.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-SL7-004 – Structure form type check credibility
- Applies to: TC-LIB-025, TC-LIB-026, TC-LIB-027, TC-LIB-028, TC-LIB-029
- Requirement: REQ-LIB-028
- Group: Type check
- Kind: setup
- Text: The type checks of the structure forms shall use strict mypy and ruff of the versions in the lock file on a copy of the committed example or snippet, with the rules of the project.
- Rationale: Models must pass the checkers people use (FR-1, OC-2). The forms to watch are the literal bounds of Many, the string argument of subsets, the argument `Vehicle.eng` of redefines, a redefinition with a more special type and several part bases; the spike of 2026-11-28 settled the first two, T-34 settles the rest.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft

### TR-SL7-005 – Slice 7 isolation credibility
- Applies to: TC-LIB-025, TC-LIB-026, TC-LIB-027, TC-SRD-059, TC-SRD-060, TC-SRD-061, TC-SRD-062, TC-SRD-063, TC-SRD-064, TC-SRD-065, TC-SRD-066, TC-SRD-067, TC-SRD-068, TC-SRD-069, TC-SRD-070, TC-SWR-041, TC-SWR-042, TC-SWR-043, TC-SWR-044, TC-SWR-045, TC-SWR-046, TC-SWR-047
- Requirement: REQ-SRD-059
- Group: Isolation
- Kind: setup
- Text: The unit checks of slice 7 shall run without network and without a container engine, build their models in memory or from small source strings, and write no file outside a temporary folder.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003). The real pilot is used only by the checks of stage 3 and 4.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft
