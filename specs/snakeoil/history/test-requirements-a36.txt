### TR-A36-001 – A-36 each place has its own names, apart from the table
- Applies to: TC-SWR-088, TC-SWR-089
- Requirement: REQ-SWR-067
- Group: Known answers
- Kind: unit
- Text: The check shall use names written out in the test, one that means a library feature and one that means the model in each place, and require an error for the first and none for the second.
- Rationale: A check that takes its names from the table cannot find a wrong or a missing name (verification of A-35, M-4).
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Draft

### TR-A36-002 – A-36 the table equals the pilot
- Applies to: TC-SWR-090
- Requirement: REQ-SWR-067
- Group: Isolation
- Kind: setup
- Text: The check shall probe every feature name of the kernel and systems libraries of the pinned pilot release in every place, in the development container and a temporary folder, and require the sets of the module to equal the names the pilot reads as a library feature.
- Rationale: A table that is too short misses a name and one that is too long rejects a harmless name; the probe is the independent reference.
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Draft

### TR-A36-003 – A-36 unnamed elements are told apart
- Applies to: TC-REF-021, TC-REF-022
- Requirement: REQ-REF-012
- Group: Isolation
- Kind: setup
- Text: The check shall compare pairs of files with the pinned pilot in the development container, one pair for each kind of unnamed element that differs and for each form that means the same, and require a difference for the first and none for the second.
- Rationale: The comparison named unnamed elements by a content hash without their references, parameter order or place (verification of A-35, M-1, M-2).
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Draft
