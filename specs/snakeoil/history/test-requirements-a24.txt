### TR-A24-001 – A-24 isolation credibility
- Applies to: TC-SRD-114, TC-SRD-115, TC-SRD-116, TC-SRD-117, TC-SRD-118, TC-SRD-119, TC-SRD-120, TC-SRD-121, TC-SRD-122, TC-SRD-123, TC-RQR-032, TC-RQR-033, TC-RQR-034, TC-RQR-035, TC-TRN-011
- Requirement: REQ-SRD-109
- Group: Isolation
- Kind: setup
- Text: The checks of A-24 shall run without network and without a container engine, build their models from small source strings, and write no file outside a temporary folder.
- Rationale: Stage 1 checks stay fast and independent (TR-GEN-001, TR-GEN-003).
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft

### TR-A24-002 – A-24 known answers
- Applies to: TC-SRD-114, TC-SRD-115, TC-SRD-116, TC-SRD-117, TC-SRD-118, TC-SRD-119, TC-SRD-120, TC-SRD-121, TC-SRD-122, TC-SRD-123, TC-RQR-032, TC-RQR-033, TC-RQR-034, TC-RQR-035, TC-TRN-011
- Requirement: REQ-SRD-109
- Group: Known answers
- Kind: unit
- Text: Each check shall compare the complete list of problems, by kind and line, with the expected one, and look for the named elements in the message, not for its wording.
- Rationale: A check that only finds one expected problem would pass with a second, misleading one.
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Draft

### TR-A24-003 – Large acceptance checks in the stages
- Applies to: TC-REF-004, TC-REF-010
- Requirement: REQ-REF-010
- Group: Reference data
- Kind: setup
- Text: Stage 3 of stages.yaml, which the merge requires, shall run every check marked large under tests/acceptance.
- Rationale: Verification of G-MVP (second), G-2: no stage ran them, so the evidence for the OMG examples came only from runs by hand.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft
