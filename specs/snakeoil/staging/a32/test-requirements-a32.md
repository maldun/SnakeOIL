### TR-A32-001 – A-32 isolation
- Applies to: TC-SWR-074, TC-SWR-075, TC-SWR-076, TC-SWR-077, TC-SWR-078, TC-SWR-079, TC-SWR-080
- Requirement: REQ-SWR-066
- Group: Isolation
- Kind: setup
- Text: The checks of A-32 shall run without network and without a container engine and build their models from source strings.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003).
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft

### TR-A32-002 – A-32 every problem counted
- Applies to: TC-SWR-074, TC-SWR-075, TC-SWR-076
- Requirement: REQ-SWR-066
- Group: Known answers
- Kind: unit
- Text: Each check shall require exactly the expected problems, one error for a hiding member and none for the counter case.
- Rationale: A second error for one fault, or an error for a harmless name, must not pass.
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Draft
