# Amendment A-68: three older reader requirements contradict the demand forms (G-BEHAVIOR.DEMAND)

Status: In review

Found while drafting the reader requirements. Until this amendment is decided, the approved texts stay in force.

## Proposed texts

### REQ-RDR-008 (Constraint expressions)
- Today: ... over attribute paths, literals, comparisons, logic, arithmetic, implication and always.
- Proposed: The Reader shall provide the constraint of a requirement as expression trees over attribute paths, requirement values, literals, comparisons, logic, arithmetic, implication, conditional expressions and always.

### REQ-RQR-018 (No constraint)
- Today: warns for every requirement class without a constraint, so also for a version that keeps its base's constraint.
- Proposed: If a requirement class has neither a constraint that the RequirementReader recognizes nor a base requirement, then the RequirementReader shall report a warning naming the class and its line.

### REQ-RQR-030 (Other member in a requirement class)
- Today: any statement besides subject, constraint, string, `pass` or `...` is an error, so also a value.
- Proposed: If a requirement class body holds a statement other than its subject, a value, its constraint, a string, `pass` or `...`, then the RequirementReader shall report an error naming the class and the statement.
- The second sentence about an annotated `constraint` stays.
