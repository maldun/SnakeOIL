# Proposal: test requirements of slice 9 (TR-SL9-001..005)

For maldun: paste into the protected `specs/snakeoil/test-requirements.md` (the agent may not edit it), with `staging/slice9/patch-test-requirements-slice9.sh`. Written 2026-12-01. Scenarios: `test-spec.md` (TC-LIB-034, 035, TC-RDR-016, TC-SRD-100..112, TC-SWR-061..068, TC-WRT-011, TC-TRN-009, TC-REF-009, SMOKE-TRN-007).

## Groups table
Add to the Groups table (keep the other ids of each row):
- row 5 Isolation: TR-SL9-005
- row 6 Known answers: TR-SL9-002, TR-SL9-003
- row 8 Type check: TR-SL9-004
- row 11 Stand-in fidelity: TR-SL9-001

## New test requirements (append after the last one)

### TR-SL9-001 – Derivation example is a faithful stand-in credibility
- Applies to: TC-LIB-035, TC-RDR-016, TC-WRT-011, TC-TRN-009, SMOKE-TRN-007, TC-REF-009
- Requirement: REQ-REF-009
- Group: Stand-in fidelity
- Kind: setup
- Text: The example `examples/corpus_derivation.pyio` shall hold every form of REQ-SYN-038 to REQ-SYN-042 and the same kinds of elements as the OMG RequirementDerivationExample (requirement definitions, a derivation connection definition with one original and two derived ends, part definitions, a part usage with two nested usages, a context with a reference, three satisfy declarations and a derivation usage), with the deviations of `docs/deviations.md` only.
- Rationale: The example is the acceptance example of slice 9 (OC-1, OC-2 of G-MVP.CORPUS); a pass has to mean that the OMG forms work. The golden text and the target of the OMG file are accepted by the real pilot (spike of 2026-12-01, release 2026-09.1). The names are the original's own, the structure is the OMG one.
- Credibility aspect: stand-in fidelity
- Verified by: review of the example against `RequirementDerivationExample.sysml` in `third_party/omg-examples/` at the plan gate
- Status: Draft

### TR-SL9-002 – Located derivation form sources credibility
- Applies to: TC-SRD-100, TC-SRD-101, TC-SRD-102, TC-SRD-103, TC-SRD-104, TC-SRD-105, TC-SRD-106, TC-SRD-107, TC-SRD-108, TC-SRD-109, TC-SRD-110, TC-SRD-111, TC-SRD-112, TC-RDR-016
- Requirement: REQ-SRD-095
- Group: Known answers
- Kind: unit
- Text: The model sources of the derivation form reader checks shall be complete small files, and the expected line of every problem and element shall be the line of the statement as located in the source text (the check finds the line of a unique snippet), not a number copied from the reader's output.
- Rationale: The line numbers are the contract of IF-002 v8; reading them from the reader's own output would prove nothing (same as TR-SL8-002).
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-SL9-003 – Exact derivation form text credibility
- Applies to: TC-SWR-061, TC-SWR-062, TC-SWR-063, TC-SWR-064, TC-SWR-065, TC-SWR-066, TC-SWR-067, TC-SWR-068, TC-TRN-009, TC-WRT-011
- Requirement: REQ-SWR-055
- Group: Known answers
- Kind: unit
- Text: The expected SysML lines of the derivation form writer checks shall be asserted as exact strings, including indentation, the order of the blocks of a package, the metadata prefixes (`#derivation`, `#original`, `#derive`), the keywords (`ref :>>`, `satisfy requirement ... by`, `::>`) and the blank lines.
- Rationale: The text is the product; any difference matters (same as TR-SL8-003). The golden text of the whole example is covered by TR-SL9-001.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-SL9-004 – Derivation form type check credibility
- Applies to: TC-LIB-034, TC-LIB-035
- Requirement: REQ-LIB-034
- Group: Type check
- Kind: setup
- Text: The type checks of the derivation forms shall use strict mypy and ruff of the versions in the lock file on a copy of the committed example or snippet, with the rules of the project, and the names of `snakeoil` shall be found as in an installed package.
- Rationale: Models must pass the checkers people use (FR-1, OC-2). The forms to watch are a class body that reads a module-level name (`vehicle = ref(vehicle)`), a call statement for the anonymous derivation, and `Original[R]` and `Derived[R]` as annotations; the spike of 2026-12-01 settled them for a stand-in vocabulary, T-44 settles them for the package.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft

### TR-SL9-005 – Slice 9 isolation credibility
- Applies to: TC-LIB-034, TC-SRD-100, TC-SRD-101, TC-SRD-102, TC-SRD-103, TC-SRD-104, TC-SRD-105, TC-SRD-106, TC-SRD-107, TC-SRD-108, TC-SRD-109, TC-SRD-110, TC-SRD-111, TC-SRD-112, TC-SWR-061, TC-SWR-062, TC-SWR-063, TC-SWR-064, TC-SWR-065, TC-SWR-066, TC-SWR-067, TC-SWR-068
- Requirement: REQ-SRD-095
- Group: Isolation
- Kind: setup
- Text: The unit checks of slice 9 shall run without network and without a container engine, build their models in memory or from small source strings, and write no file outside a temporary folder.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003). The real pilot is used only by the checks of stage 3 and 4.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft
