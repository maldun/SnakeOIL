### TR-A30-001 – A-30 isolation
- Applies to: TC-SWR-072, TC-SWR-073, TC-TRN-013
- Requirement: REQ-SWR-065
- Group: Isolation
- Kind: setup
- Text: The checks of A-30 shall run without network and without a container engine, build their models from source strings, and write no file outside a temporary folder.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003).
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft

### TR-A30-002 – A-30 order compared completely
- Applies to: TC-SWR-072, TC-SWR-073, TC-TRN-013
- Requirement: REQ-SWR-065
- Group: Known answers
- Kind: unit
- Text: Each check shall take the expected order from the order of the statements in its source, require every mark exactly once or find its first place, and compare the whole list of places.
- Rationale: A check of one pair of elements would pass while another kind is still grouped.
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Draft
