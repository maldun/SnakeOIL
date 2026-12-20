### TR-A29-001 – A-29 isolation
- Applies to: TC-SRD-131, TC-SRD-132, TC-SRD-133, TC-SWR-069, TC-SWR-070, TC-SWR-071, TC-TRN-012
- Requirement: REQ-SRD-101
- Group: Isolation
- Kind: setup
- Text: The checks of A-29 shall run without network and without a container engine, build their models from source strings, and write no file outside a temporary folder.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003).
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft

### TR-A29-002 – A-29 known answers from the part definition
- Applies to: TC-SRD-131, TC-SWR-069
- Requirement: REQ-SRD-101
- Group: Known answers
- Kind: unit
- Text: The expected members and text of a context shall be those of the same class as a part definition, compared completely.
- Rationale: A list of expected substrings would miss a dropped member, which is the defect of A-29.
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Draft
