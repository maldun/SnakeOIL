# Amendment A-69: REQ-RQR-030 split into two requirements

Status: In review

Wish of maldun: the text is too long and holds two sentences. The behavior does not change. Until this amendment is decided, the approved text stays in force.

## Proposed texts

### REQ-RQR-030 (Other member in a requirement class)
- Proposed: If a requirement class body holds anything but its subject, values, constraint, strings, `pass` or `...`, then the RequirementReader shall report an error naming the class and the statement.

### REQ-RQR-054 (Annotated constraint), new
- Proposed: If a requirement class writes `constraint` with an annotation, then the RequirementReader shall report only an error naming the class and saying to write the constraint without one.
- "Only" keeps the rule that the warning of REQ-RQR-018 does not come on top.
- Parent and check as for REQ-RQR-030 (REQ-RDR-009, TC-RQR-030).
