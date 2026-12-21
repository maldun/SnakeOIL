### TR-A34-001 – A-34 one error per hidden name
- Applies to: TC-SWR-081, TC-SWR-082, TC-SWR-083, TC-SWR-084, TC-SWR-085
- Requirement: REQ-SWR-066
- Group: Known answers
- Kind: unit
- Text: Each check shall require exactly one error naming the member for a hiding name, and no error for the counter case.
- Rationale: A second error for one fault, or an error for a harmless name, must not pass.
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Draft

### TR-A34-002 – A-34 real pilot, no shared folder
- Applies to: TC-REF-017, TC-REF-018
- Requirement: REQ-REF-012
- Group: Isolation
- Kind: setup
- Text: The checks of A-34 shall resolve their files with the pinned pilot in the development container and write only into a temporary folder.
- Rationale: A recorded transcript would not notice a change of the comparison.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft
