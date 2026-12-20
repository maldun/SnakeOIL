# Proposal: test requirements of slice 8 (TR-SL8-001..006)

For maldun: paste into the protected `specs/snakeoil/test-requirements.md` (the agent may not edit it), with `staging/slice8/patch-test-requirements-slice8.sh`. Written 2026-11-29. Scenarios: `test-spec.md` (TC-LIB-030..033, TC-RDR-015, TC-SRD-071..085, TC-SWR-048..057, TC-WRT-010, TC-TRN-008, TC-REF-008, SMOKE-TRN-006).

## Groups table
Add to the Groups table (keep the other ids of each row):
- row 5 Isolation: TR-SL8-005
- row 6 Known answers: TR-SL8-002, TR-SL8-003, TR-SL8-006
- row 8 Type check: TR-SL8-004
- row 11 Stand-in fidelity: TR-SL8-001

## New test requirements (append after TR-SL7-005)

### TR-SL8-001 – Package examples are faithful stand-ins credibility
- Applies to: TC-LIB-033, TC-RDR-015, TC-WRT-010, TC-TRN-008, SMOKE-TRN-006, TC-REF-008
- Requirement: REQ-REF-008
- Group: Stand-in fidelity
- Kind: setup
- Text: The three examples `examples/corpus_packages.pyio`, `corpus_comments.pyio` and `corpus_documentation.pyio` shall hold every package form of REQ-SYN-030 to REQ-SYN-037 and the same elements as the three files of OMG training lesson 01, with the deviation of `docs/deviations.md` (no keyword on an alias, D-13) as the only difference, and no other construct.
- Rationale: The examples are the acceptance examples of slice 8 (OC-1, OC-2 of G-MVP.CORPUS); a pass has to mean that the OMG forms work. The golden texts are accepted by the real pilot (spike of 2026-11-29, release 2026-09.1). The library names of the stubs `snakeoil.lib.isq` and `scalar_values` exist in the pilot's library, so that the stubs do not invent names.
- Credibility aspect: stand-in fidelity
- Verified by: review of the examples against the OMG files in `third_party/omg-examples/` at the plan gate
- Status: Draft

### TR-SL8-002 – Located package form sources credibility
- Applies to: TC-SRD-071, TC-SRD-072, TC-SRD-073, TC-SRD-074, TC-SRD-075, TC-SRD-076, TC-SRD-077, TC-SRD-078, TC-SRD-079, TC-SRD-080, TC-SRD-081, TC-SRD-082, TC-SRD-083, TC-SRD-084, TC-SRD-085, TC-RDR-015
- Requirement: REQ-SRD-071
- Group: Known answers
- Kind: unit
- Text: The model sources of the package form reader checks shall be complete small files, and the expected line of every problem and element shall be the line of the statement as located in the source text (the check finds the line of a unique snippet), not a number copied from the reader's output.
- Rationale: The line numbers are the contract of IF-002 v6; reading them from the reader's own output would prove nothing (same as TR-SL7-002).
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-SL8-003 – Exact package form text credibility
- Applies to: TC-SWR-048, TC-SWR-049, TC-SWR-050, TC-SWR-051, TC-SWR-052, TC-SWR-053, TC-SWR-054, TC-SWR-055, TC-SWR-056, TC-SWR-057, TC-TRN-008, TC-WRT-010
- Requirement: REQ-SWR-044
- Group: Known answers
- Kind: unit
- Text: The expected SysML lines of the package form writer checks shall be asserted as exact strings, including indentation, the order of the elements of a package (documentation, imports, definitions, aliases, comments), the keywords (`private`, `public`, `alias ... for`, `comment about`) and the blank lines.
- Rationale: The text is the product; any difference matters (same as TR-SL7-003). The golden texts of the whole examples are covered by TR-SL8-001.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-SL8-004 – Package form type check credibility
- Applies to: TC-LIB-030, TC-LIB-031, TC-LIB-032, TC-LIB-033
- Requirement: REQ-LIB-033
- Group: Type check
- Kind: setup
- Text: The type checks of the package forms shall use strict mypy and ruff of the versions in the lock file on a copy of the committed example or snippet, with the rules of the project, and the stubs of `snakeoil.lib` shall be found as in an installed package.
- Rationale: Models must pass the checkers people use (FR-1, OC-2). The forms to watch are the module alias `isq.TorqueValue` as a type, an alias assignment as a type, `public_import` and a `comment` call as a statement; the spike of 2026-11-29 settled them for a stub, T-39 settles them for the package.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft

### TR-SL8-005 – Slice 8 isolation credibility
- Applies to: TC-LIB-030, TC-LIB-031, TC-LIB-032, TC-LIB-033, TC-SRD-071, TC-SRD-072, TC-SRD-073, TC-SRD-074, TC-SRD-075, TC-SRD-076, TC-SRD-077, TC-SRD-078, TC-SRD-079, TC-SRD-080, TC-SRD-081, TC-SRD-082, TC-SRD-083, TC-SRD-084, TC-SRD-085, TC-SWR-048, TC-SWR-049, TC-SWR-050, TC-SWR-051, TC-SWR-052, TC-SWR-053, TC-SWR-054, TC-SWR-055, TC-SWR-056, TC-SWR-057
- Requirement: REQ-SRD-071
- Group: Isolation
- Kind: setup
- Text: The unit checks of slice 8 shall run without network and without a container engine, build their models in memory or from small source strings, and write no file outside a temporary folder.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003). The real pilot is used only by the checks of stage 3 and 4.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft

### TR-SL8-006 – Golden files changed by the documentation amendment credibility
- Applies to: TC-TRN-007, TC-TRN-008, TC-WRT-009, TC-WRT-010
- Requirement: REQ-SYN-035
- Group: Known answers
- Kind: setup
- Text: Every golden text of an earlier slice that the amendment for REQ-SYN-035 changes shall differ from its previous version by added `doc` blocks only, and each added block shall repeat the docstring of the source class or module word for word.
- Rationale: The change of the goldens is a consequence of the decision of maldun of 2026-11-29 (docstrings are documentation); it must not hide any other change of the expected output. Checked by a diff of the old and the new golden file with the `doc` blocks removed.
- Credibility aspect: reference accuracy
- Verified by: diff of each changed golden file at the plan gate
- Status: Draft
