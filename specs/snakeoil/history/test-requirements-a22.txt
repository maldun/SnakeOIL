### TR-A22-001 – OMG ports reference data credibility
- Applies to: TC-REF-010
- Requirement: REQ-REF-010
- Group: Reference data
- Kind: setup
- Text: The check of the OMG examples shall use the ports in `third_party/omg-ports/` of the examples of the pinned release and the pilot of that release, shall be skipped, not passed, for a port that is absent, and shall allow no difference to the example except the deviations recorded in docs/deviations.md.
- Rationale: The OMG files and their ports are EPL-2.0 and never committed (owner decision 2026-11-16); a pass must not claim a file that was not read. The listed names show that the example's own declarations are there; whether the structure is the same is confirmed by a person.
- Credibility aspect: reference accuracy
- Verified by: review of each port and its translation against the OMG file by a SysML-literate person
- Status: Draft

### TR-A22-002 – A-22 isolation credibility
- Applies to: TC-SRD-113, TC-TRN-010, TC-SWR-014
- Requirement: REQ-SRD-108
- Group: Isolation
- Kind: setup
- Text: The unit checks of A-22 shall run without network and without a container engine, build their models in memory or from small source strings, and write no file outside a temporary folder.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003).
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft
