# Amendment A-79: connect to a port of a part member (proposed)

Status: approved. Raised in Plan of G-CONNECT.VALUE (2026-12-25).

## Why
REQ-SYN-072 (HR-006, OC-7) accepts `connect(..., verifier.reader)` with `verifier: VerificationSkill`. The approved REQ-SRD-020 makes this an error, because `verifier` is a part member, not a nested part.

## Change of REQ-SRD-020
- Old: "If an end of connect is not a port of a nested part that is a direct member of the same part class and comes before the connect assignment, then the StructureReader shall report an error naming the end and its line."
- New: "If an end of connect is not a port of a nested part or of a single part member that is declared in the same part class before the connect assignment, then the StructureReader shall report an error naming the end and its line."

A part member with `Ref` or `Many` is still not an end.

## Effect on checks
Searched 2026-12-25: TC-SRD-020, TC-SRD-023 and the two F-6 tests (`test_f6_decisions_slice4.py`) stay valid; none expects an error for a port of a part member. No protected file changes.

Approved by: maldun (in chat, 2026-12-25; recorded by the agent)
