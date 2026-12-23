# Amendment A-67: approved reader requirements make room for the demand forms (G-BEHAVIOR.DEMAND)

Status: In review

Source: `draft-rule-forms.md` section 5 and the decisions of maldun in chat (2026-12-22, 2026-12-23). Until this amendment is decided, the approved texts stay in force.

## Proposed texts

### REQ-RQR-004 (Constraint function)
- Today: The RequirementReader shall read the constraint from a static method named constraint that has one parameter and consists of an optional docstring and one return statement.
- Proposed: The RequirementReader shall read the constraint from a method named constraint, static or with self, that has one subject parameter and consists of an optional docstring followed by one return statement or by the statements of SYN-047 to SYN-049 and a final return.

### REQ-RQR-016 (Missing id or subject)
- Today: If a requirement class has no id or no subject, then the RequirementReader shall report an error naming the class.
- Proposed: If a requirement class has no id, or gets a subject from no `subject` assignment, constraint parameter or base requirement, then the RequirementReader shall report an error naming the class.

### REQ-RQR-024 (Static method constraint)
- Today: If a constraint function is not a static method, then the RequirementReader shall report an error naming the class and the function line.
- Proposed: If a constraint method is not a static method and its first parameter is not self, then the RequirementReader shall report an error naming the class and the function line.

### REQ-RQR-035 (Form of a constraint method)
- Today: ... or a parameter that is not annotated with the subject ...
- Proposed: If a `def constraint` of a requirement class has a parameter with a default, a return annotation other than `bool`, or a parameter other than self that is not annotated with the subject, then the RequirementReader shall report an error naming the method.

### REQ-SRD-127 (Example run)
- Today: If a function at the top level of a file has a parameter whose type names a part class or a state machine of that file, then the StructureReader shall report an error ...
- Proposed: If a function at the top level of a file without the `requirement` decorator has a parameter whose type names a part class or a state machine of that file, then the StructureReader shall report an error at the line of the function, naming the function and saying that example runs are not supported yet.

### REQ-SRD-027 (Ignored top-level statements)
- Text unchanged.
- Rationale, proposed: a function that takes nothing of the model is no longer silent; it is warned about unless marked (REQ-DGN-020).
- Protected check TC-SRD-028 changes with it (staged for maldun to install).

## Not changed
- REQ-RQR-023: it concerns a subject that is written in a wrong form. A subject taken from the parameter type is not written, so the text stays.
- REQ-RQR-002 (subject is a part): only group B needs a state machine; not this goal.
