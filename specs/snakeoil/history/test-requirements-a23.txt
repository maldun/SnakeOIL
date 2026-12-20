### TR-A23-001 – A-23 known answers
- Applies to: TC-SYN-001, TC-SYN-002, TC-SYN-003, TC-SYN-006, TC-SYN-007, TC-SYN-009, TC-SYN-010, TC-STR-001, TC-STR-002, TC-STR-003, TC-STR-004, TC-STR-005, TC-STR-006, TC-STR-007, TC-STR-008, TC-STR-009, TC-STR-010, TC-DGN-001, TC-DGN-002, TC-DGN-003, TC-DGN-004, TC-DGN-005, TC-REP-001, TC-REP-002, TC-REP-003, TC-REP-004, TC-REF-001, TC-REF-002, TC-REF-003, TC-SRD-023, TC-SRD-024, TC-SRD-025, TC-SRD-026, TC-SRD-027, TC-SRD-028, TC-SRD-029, TC-SWR-023
- Requirement: REQ-STR-001
- Group: Known answers
- Kind: unit
- Text: The expected SysML lines, messages and exit codes of these checks shall be written by hand in the check, from the scenario, and not taken from a run of the product.
- Rationale: An expected value copied from the product only repeats it.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-A23-002 – A-23 contract suites
- Applies to: TC-IFC-001, TC-IFC-003, TC-IFC-005, TC-IFC-007, TC-IFC-008
- Requirement: IF-001
- Group: Contracts
- Kind: setup
- Text: Each contract suite shall run the same checks against the stand-in and against the real provider, and each stand-in shall be built from hand-written or recorded data without calling the provider.
- Rationale: A stand-in that calls the provider cannot disagree with it.
- Credibility aspect: stand-in fidelity
- Verified by: inspection
- Status: Draft

### TR-A23-003 – A-23 integration steps
- Applies to: TC-INT-001, TC-INT-002, TC-INT-003, TC-INT-004, TC-INT-005, TC-INT-006, TC-INT-007, TC-INT-008, TC-INT-009, TC-INT-010, TC-INT-011, TC-INT-012, TC-INT-013, TC-INT-014, TC-INT-015
- Requirement: IF-002
- Group: Stand-in fidelity
- Kind: setup
- Text: An integration step shall use the real parts of its own and earlier steps and stand-ins for the later ones; where the code offers no way to swap a part, the step shall compare that part's share of the result with its stand-in's.
- Rationale: The readers and writers of one node call each other directly; a step cannot always replace one in a running translation. This limit is accepted rather than changing the code.
- Credibility aspect: stand-in fidelity
- Verified by: inspection
- Status: Draft

### TR-A23-004 – A-23 ability to fail
- Applies to: TC-SYN-001, TC-SYN-002, TC-SYN-003, TC-SYN-006, TC-SYN-007, TC-SYN-009, TC-SYN-010, TC-STR-001, TC-STR-002, TC-STR-003, TC-STR-004, TC-STR-005, TC-STR-006, TC-STR-007, TC-STR-008, TC-STR-009, TC-STR-010, TC-DGN-001, TC-DGN-002, TC-DGN-003, TC-DGN-004, TC-DGN-005, TC-REP-001, TC-REP-002, TC-REP-003, TC-REP-004, TC-REF-001, TC-REF-002, TC-REF-003, TC-SRD-023, TC-SRD-024, TC-SRD-025, TC-SRD-026, TC-SRD-027, TC-SRD-028, TC-SRD-029, TC-SWR-023, TC-IFC-001, TC-IFC-003, TC-IFC-005, TC-IFC-007, TC-IFC-008, TC-INT-001, TC-INT-002, TC-INT-003, TC-INT-004, TC-INT-005, TC-INT-006, TC-INT-007, TC-INT-008, TC-INT-009, TC-INT-010, TC-INT-011, TC-INT-012, TC-INT-013, TC-INT-014, TC-INT-015
- Requirement: REQ-DGN-001
- Group: Isolation
- Kind: setup
- Text: Because the product already exists, each new check shall be shown to fail once against a deliberately broken expected value, stand-in or copy of the product, and the run shall be recorded in the implementation log.
- Rationale: These checks cannot be red before the code; without this they could pass whatever the product does.
- Credibility aspect: power and false-alarm rate
- Verified by: mutation
- Status: Draft

### TR-A23-005 – A-23 isolation
- Applies to: TC-SYN-001, TC-SYN-002, TC-SYN-003, TC-SYN-006, TC-SYN-007, TC-SYN-009, TC-SYN-010, TC-STR-001, TC-STR-002, TC-STR-003, TC-STR-004, TC-STR-005, TC-STR-006, TC-STR-007, TC-STR-008, TC-STR-009, TC-STR-010, TC-DGN-001, TC-DGN-002, TC-DGN-003, TC-DGN-004, TC-DGN-005, TC-REP-001, TC-REP-002, TC-REP-003, TC-REP-004, TC-REF-001, TC-REF-002, TC-REF-003, TC-SRD-023, TC-SRD-024, TC-SRD-025, TC-SRD-026, TC-SRD-027, TC-SRD-028, TC-SRD-029, TC-SWR-023, TC-IFC-001, TC-IFC-003, TC-IFC-005, TC-IFC-007, TC-IFC-008, TC-INT-001, TC-INT-002, TC-INT-003, TC-INT-004, TC-INT-005, TC-INT-006, TC-INT-007, TC-INT-008, TC-INT-009, TC-INT-010, TC-INT-011, TC-INT-012, TC-INT-013, TC-INT-014, TC-INT-015
- Requirement: REQ-REP-002
- Group: Isolation
- Kind: setup
- Text: The stage 0 and 1 checks of A-23 shall run without network and without a container engine and write no file outside a temporary folder; only the pilot parts of TC-INT-007 and TC-INT-015 are marked large and use the pinned real pilot.
- Rationale: Stage 1 stays below 2 minutes (M27).
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft
