### TR-A25-001 – A-25 isolation
- Applies to: TC-SRD-124
- Requirement: REQ-SRD-119
- Group: Isolation
- Kind: setup
- Text: The checks of A-25 shall run without network and without a container engine, build their models from small source strings, and write no file.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003).
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft

### TR-A25-002 – A-25 known answers
- Applies to: TC-SRD-124
- Requirement: REQ-SRD-119
- Group: Known answers
- Kind: unit
- Text: Each check of an attribute form shall compare with the same source written with the plain mark, and assert the mark or the complete list of problems itself.
- Rationale: A comparison alone would pass if both forms were read wrongly.
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Draft
