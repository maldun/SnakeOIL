# Amendment A-70: the reader-writer interface and versions (G-BEHAVIOR.DEMAND)

Status: In review

Until this amendment is decided, the approved texts stay in force.

## Proposed texts

### IF-006 (Requirement model interface)
- Today: ... each with id, name, prose, subject, parameter, constraint expression and line, in source order.
- Proposed: The Reader shall provide the requirement model as contract IF-006 v2 describes, listing the requirements in source order.

### REQ-RQR-020 (Name without constraint)
- Today: names the parameter `<subject>_unconstrained` for every requirement without a constraint, so also for a version.
- Proposed: When a requirement has neither a constraint nor a base requirement, the RequirementReader shall name its subject parameter after the subject part as written, with the suffix _unconstrained.

## Contract
`if-006-v2-proposal.md` is applied with this amendment.
