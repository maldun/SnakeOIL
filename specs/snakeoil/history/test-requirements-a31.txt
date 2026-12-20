### TR-A31-001 – A-31 reference files independent
- Applies to: TC-REF-011
- Requirement: REQ-REF-011
- Group: Known answers
- Kind: setup
- Text: A reference file shall be written without sight of the translator or its output and shall not be changed to make a check pass without the decision of maldun.
- Rationale: A reference taken from the output shows only that nothing changed.
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Draft

### TR-A31-002 – A-31 real pilot, no shared folder
- Applies to: TC-REF-011, TC-REF-012, TC-REF-013, TC-REF-014
- Requirement: REQ-REF-012
- Group: Isolation
- Kind: setup
- Text: The checks of A-31 shall resolve their files with the pinned pilot in the development container, mount only the pilot folder and a temporary folder, and write no file elsewhere.
- Rationale: A recorded transcript would not notice a change of the translator.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft
