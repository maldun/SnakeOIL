# Requirements: Requirement reader N-2.2 (node)

**Top-level spec:** specs/snakeoil/top-level-spec.md   **High-level spec:** specs/snakeoil/high-level-spec.md   **Status:** Draft   **Plan baseline:** plan-baseline-slice3

<!-- Slice 3 of G-MVP.CORE (requirements translation). Draft of 2026-11-16. -->

## Groups
| Order | Group | What it covers | Requirements |
|---|---|---|---|
| 1 | Requirement classes | What a requirement class holds | REQ-RQR-001, REQ-RQR-002, REQ-RQR-003, REQ-RQR-004, REQ-RQR-005, REQ-RQR-006 |
| 2 | Constraint expressions | What a constraint may say | REQ-RQR-007, REQ-RQR-008, REQ-RQR-009, REQ-RQR-010, REQ-RQR-011, REQ-RQR-012, REQ-RQR-013 |
| 3 | Problems | What is reported | REQ-RQR-014, REQ-RQR-015, REQ-RQR-016, REQ-RQR-017, REQ-RQR-018, REQ-RQR-019, REQ-RQR-020, REQ-RQR-021, REQ-RQR-022, REQ-RQR-023, REQ-RQR-024, REQ-RQR-025, REQ-RQR-026, REQ-RQR-027, REQ-RQR-028, REQ-RQR-029 |
| 4 | Lost member problems | Constructs of requirement classes that would be lost | REQ-RQR-030, REQ-RQR-031, REQ-RQR-032, REQ-RQR-033, REQ-RQR-034, REQ-RQR-035, REQ-RQR-054, REQ-RQR-062 |
| 5 | Demand reading | What is read from the new forms. Suggestion: accept – internal, follows the approved top-level texts | REQ-RQR-036, REQ-RQR-037, REQ-RQR-038, REQ-RQR-039, REQ-RQR-040, REQ-RQR-041, REQ-RQR-042, REQ-RQR-043, REQ-RQR-044, REQ-RQR-056 |
| 6 | Demand problems | The demand messages, at the reader. Suggestion: accept – repeats the approved messages | REQ-RQR-045, REQ-RQR-046, REQ-RQR-047, REQ-RQR-048, REQ-RQR-049, REQ-RQR-050, REQ-RQR-051, REQ-RQR-052, REQ-RQR-053, REQ-RQR-055, REQ-RQR-063 |
| 7 | Demand value types | The type of a value. Suggestion: accept – internal | REQ-RQR-057 |
| 8 | Value problems | The value messages, at the reader. Suggestion: accept – repeats the approved messages | REQ-RQR-058, REQ-RQR-059, REQ-RQR-060, REQ-RQR-061 |
| 9 | Limits of the translator | The part limit, at the reader. Suggestion: accept – repeats the approved message | REQ-RQR-064 |

## Requirements

### REQ-RQR-001 – Requirement class
- Level: low   Subject: RequirementReader
- Group: Requirement classes
- Text: The RequirementReader shall read each class decorated with `requirement` or `snakeoil.requirement` as a requirement with its id, its name and its line.
- Rationale: Example: `@requirement(id="REQ-T-001") class TargetBelowLimit:` gives id REQ-T-001, name TargetBelowLimit. A-09 (A-07 verification F-2): the attribute form `@snakeoil.requirement(id=..)` is read the same way; before, it was silently ignored.
- Parent: REQ-RDR-007
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-001, TC-RQR-031
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RQR-002 – Subject part
- Level: low   Subject: RequirementReader
- Group: Requirement classes
- Text: The RequirementReader shall read the part named by the class attribute subject as the subject of the requirement.
- Rationale: Example: `subject = Thermostat`.
- Parent: REQ-RDR-007
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-002
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RQR-003 – Prose
- Level: low   Subject: RequirementReader
- Group: Requirement classes
- Text: The RequirementReader shall read the docstring of a requirement class as the prose of the requirement.
- Rationale: Prose is documentation and is not verified (REQ-RQT-003, REQ-RQT-004). A docstring of only blank lines is no prose (A-07, amendments verification F-2).
- Parent: REQ-RDR-007
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-003
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RQR-004 – Constraint function
- Level: low   Subject: RequirementReader
- Group: Requirement classes
- Text: The RequirementReader shall read the constraint from a method named constraint, static or with self, that has one subject parameter and consists of an optional docstring followed by one return statement or by the statements of SYN-047 to SYN-049 and a final return.
- Rationale: Owner decisions: functions (OQ-3); a docstring in the function is allowed and ignored, the class docstring is the prose. Example: `@staticmethod def constraint(t: Thermostat) -> bool: return t.hysteresis > 0.0`.
- Parent: REQ-RDR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-004
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20; 2026-12-23 changed by amendment A-67 (signed by maldun)

### REQ-RQR-005 – Constraint lambda
- Level: low   Subject: RequirementReader
- Group: Requirement classes
- Text: The RequirementReader shall read the constraint from a class attribute constraint that is a lambda with one parameter and one expression.
- Rationale: Owner decision OQ-3: the lambda is the shorthand for one-liners. Example: `constraint = lambda t: t.hysteresis > 0.0`.
- Parent: REQ-RDR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-005
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RQR-006 – Parameter annotation
- Level: low   Subject: RequirementReader
- Group: Requirement classes
- Text: If the parameter of a constraint function has no type annotation or one that is not the subject part, then the RequirementReader shall report an error naming the parameter.
- Rationale: REQ-SYN-003: type hints everywhere. A lambda has no annotation and takes the subject part.
- Parent: REQ-RDR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-006
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RQR-007 – Comparisons
- Level: low   Subject: RequirementReader
- Group: Constraint expressions
- Text: The RequirementReader shall read the comparisons <, <=, ==, !=, >= and >, and a chain such as a < b < c as a < b and b < c.
- Rationale: Owner decision 2026-11-16: chained comparisons are translated. Example: `t.low < t.target < t.high` gives `t.low < t.target and t.target < t.high`.
- Parent: REQ-RDR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-007
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RQR-008 – Logic
- Level: low   Subject: RequirementReader
- Group: Constraint expressions
- Text: The RequirementReader shall read and, or and not of boolean expressions.
- Rationale: Plain Python logic stays plain (ASM-8). Example: `not (a and b) or c`.
- Parent: REQ-RDR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-008
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RQR-009 – Arithmetic
- Level: low   Subject: RequirementReader
- Group: Constraint expressions
- Text: The RequirementReader shall read the operations +, -, * and / and the negation of numeric expressions.
- Rationale: Example: `(t.count + 1) * 2`. Other operators are unsupported.
- Parent: REQ-RDR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-009
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RQR-010 – Literals
- Level: low   Subject: RequirementReader
- Group: Constraint expressions
- Text: The RequirementReader shall read int, float, bool and str literals.
- Rationale: Example: `0.5`, `True`, `"x"`. A minus directly before a numeric literal is part of the literal; `- -2` is read as the negation of the literal -2 and written `-(-2)` (A-05, F-8).
- Parent: REQ-RDR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-010
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RQR-011 – Attribute paths
- Level: low   Subject: RequirementReader
- Group: Constraint expressions
- Text: The RequirementReader shall read an attribute path starting at the parameter and following part usages to an attribute.
- Rationale: Example: `t.sensor.limit` where sensor is a part usage of Thermostat and limit an attribute of its part. Ports are not allowed in a path yet (owner decision).
- Parent: REQ-RDR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-011
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RQR-012 – Implication
- Level: low   Subject: RequirementReader
- Group: Constraint expressions
- Text: The RequirementReader shall read implies(a, b) as the implication of b by a.
- Rationale: REQ-SYN-008.
- Parent: REQ-RDR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-012
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RQR-013 – Always
- Level: low   Subject: RequirementReader
- Group: Constraint expressions
- Text: The RequirementReader shall read always(p) around the whole constraint as the property that p always holds.
- Rationale: REQ-SYN-011. Only the outermost expression may be always(...); inside an expression it is unsupported.
- Parent: REQ-RDR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-013
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RQR-014 – Unknown member
- Level: low   Subject: RequirementReader
- Group: Problems
- Text: If an attribute path names a member that the part neither has nor inherits, then the RequirementReader shall report an error naming the member.
- Rationale: Example: `t.speed` where Thermostat has no member speed.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-014
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20; text changed by A-87

### REQ-RQR-015 – Unsupported expression
- Level: low   Subject: RequirementReader
- Group: Problems
- Text: If a constraint uses a construct outside the supported expressions, then the RequirementReader shall report it as unsupported with its line.
- Rationale: Examples: a call other than implies and always, a local variable, a port path, a conditional expression, a comprehension.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-015
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RQR-016 – Missing id or subject
- Level: low   Subject: RequirementReader
- Group: Problems
- Text: If a requirement class has no id, or gets a subject from no `subject` assignment, constraint parameter or base requirement, then the RequirementReader shall report an error naming the class.
- Rationale: Both are needed for the SysML result (short name and subject).
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-016
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20; 2026-12-23 changed by amendment A-67 (signed by maldun)

### REQ-RQR-017 – Unique and non-empty id
- Level: low   Subject: RequirementReader
- Group: Problems
- Text: If a requirement has an empty id or the same id as an earlier requirement or as an earlier class with a requirement decorator, then the RequirementReader shall report an error naming the id and the lines involved.
- Rationale: Found by the slice 3 verification (F-1, F-3): the id is the traceability key and a repeat breaks it silently. A-09 (A-07 verification F-5): every class with a requirement decorator reserves its id, also when it is dropped (nested, two decorators, unknown decorator form, errors), so a later repeat is always an error. Owner decision 2026-11-19: only ids are checked; equal requirement names are allowed (two requirements may differ in one detail) and stay pilot warnings. Example: `R1` at lines 10 and 20 gives an error at line 20 naming line 10; an empty id gives an error at its own line.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-017, TC-RQR-030
- Status: Approved
- History: A-04 (found by the slice 3 verification, F-1, F-3), 2026-11-19; Approved in batch in Emacs on 2026-12-20

### REQ-RQR-018 – No constraint
- Level: low   Subject: RequirementReader
- Group: Problems
- Text: If a requirement class has neither a constraint that the RequirementReader recognizes nor a base requirement, then the RequirementReader shall report a warning naming the class and its line.
- Rationale: Found by the slice 3 verification (F-2): a misspelled `constrant` gave an empty requirement without a message. Owner decision 2026-11-19: a warning, so requirements that are prose only stay possible. A-24 (owner decision 2026-12-05) replaces this for the misspelled line itself: it is also an error (REQ-RQR-030); a requirement class without any constraint still gets only this warning. The requirement stays in the model without a constraint. Example: class `T` at line 12 without constraint gives a warning naming `T` at line 12, exit code 0.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-018
- Status: Approved
- History: A-04 (found by the slice 3 verification, F-2), 2026-11-19; A-24 proposed 2026-12-05: rationale (the misspelled line is an error); Approved in batch in Emacs on 2026-12-11; 2026-12-23 changed by amendment A-68 (signed by maldun)

### REQ-RQR-019 – One constraint only
- Level: low   Subject: RequirementReader
- Group: Problems
- Text: If a requirement class has more than one member named constraint, then the RequirementReader shall report an error naming the class and the line of the second one.
- Rationale: Found by the slice 3 verification (F-2): the first constraint won silently and the second was lost. Example: two lambdas named `constraint` at lines 14 and 15 give an error at line 15.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-019
- Status: Approved
- History: A-04 (found by the slice 3 verification, F-2), 2026-11-19; Approved in batch in Emacs on 2026-12-20

### REQ-RQR-020 – Name without constraint
- Level: low   Subject: RequirementReader
- Group: Problems
- Text: When a requirement has neither a constraint nor a base requirement, the RequirementReader shall name its subject parameter after the subject part as written, with the suffix _unconstrained.
- Rationale: Owner decision 2026-11-19 (F-8): a reader of the SysML text must see that no constraint was given; a bare `t` says nothing. A-58: the name of the part stays as written. Example: subject `Thermostat` gives `Thermostat_unconstrained`.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-020
- Status: Approved
- History: A-05 (slice 3 verification F-7, F-8), 2026-11-19; Approved in batch in Emacs on 2026-12-20; A-57 and A-58 proposed 2026-12-21 (maldun signed A-57); 2026-12-23 changed by amendment A-70 (signed by maldun)

### REQ-RQR-021 – Negated bool
- Level: low   Subject: RequirementReader
- Group: Problems
- Text: If arithmetic negation is applied to a bool literal, then the RequirementReader shall report it as unsupported.
- Rationale: Owner decision 2026-11-19 (F-8): Python allows `-True` because True is 1, but the model should not depend on that. `not True` is the logical negation and stays supported. Example: `-True` at line 24 gives an unsupported error at line 24.
- Parent: REQ-RDR-008
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-021
- Status: Approved
- History: A-05 (slice 3 verification F-7, F-8), 2026-11-19; Approved in batch in Emacs on 2026-12-20

### REQ-RQR-022 – Requirement at the top level
- Level: low   Subject: RequirementReader
- Group: Problems
- Text: If a class decorated with requirement is not at the top level of the file, then the RequirementReader shall report an error naming the class.
- Rationale: Found by the slice 3 verification (F-4): a requirement class inside a function or a class was ignored without a message. Owner decision 2026-11-19: report each silently ignored form. Example: class `X` in a function at line 23 gives an error at line 23.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-022
- Status: Approved
- History: A-06 (slice 3 verification F-4), 2026-11-19; Approved in batch in Emacs on 2026-12-20

### REQ-RQR-023 – Form of the subject
- Level: low   Subject: RequirementReader
- Group: Problems
- Text: If a requirement has a subject that is not written as the assignment subject = Part, then the RequirementReader shall report an error that shows this form.
- Rationale: Found by the slice 3 verification (F-4): `subject: type[T] = T` was reported only as "no subject". The message for a missing subject also shows the form. Example: error at line 22 naming `X` and `subject = Part`.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-023
- Status: Approved
- History: A-06 (slice 3 verification F-4), 2026-11-19; Approved in batch in Emacs on 2026-12-20

### REQ-RQR-024 – Static method constraint
- Level: low   Subject: RequirementReader
- Group: Problems
- Text: If a constraint method is not a static method and its first parameter is not self, then the RequirementReader shall report an error naming the class and the function line.
- Rationale: Found by the slice 3 verification (F-4): REQ-RQR-004 asks for a static method, but a plain function with one parameter was accepted. Example: `def constraint(t: T)` without `@staticmethod` at line 24 gives an error at line 24.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-024
- Status: Approved
- History: A-06 (slice 3 verification F-4), 2026-11-19; Approved in batch in Emacs on 2026-12-20; 2026-12-23 changed by amendment A-67 (signed by maldun)

### REQ-RQR-025 – One subject
- Level: low   Subject: RequirementReader
- Group: Problems
- Text: If a requirement class declares its subject more than once, then the RequirementReader shall report an error naming the class and the line of the second declaration.
- Rationale: Found by the verification of A-04 to A-06 (F-3): the first subject won silently. Owner decision 2026-11-19: report it. Example: `subject = T` at lines 23 and 24 gives an error at line 24.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-025
- Status: Approved
- History: A-07 (amendments verification F-3), 2026-11-19; Approved in batch in Emacs on 2026-12-20

### REQ-RQR-026 – One requirement decorator
- Level: low   Subject: RequirementReader
- Group: Problems
- Text: If a class has more than one requirement decorator (in either form), then the RequirementReader shall report an error naming the class.
- Rationale: Found by the verification of A-04 to A-06 (F-3): the first decorator won silently and the second id was lost. Example: `@requirement(id="R1")` and `@requirement(id="R2")` on class `X`.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-026, TC-RQR-031
- Status: Approved
- History: A-07 (amendments verification F-3), 2026-11-19; Approved in batch in Emacs on 2026-12-20

### REQ-RQR-027 – Plain static method
- Level: low   Subject: RequirementReader
- Group: Problems
- Text: If a constraint function is asynchronous or has a decorator other than staticmethod, then the RequirementReader shall report an error naming the class and the function line.
- Rationale: Found by the verification of A-04 to A-06 (F-3): an extra decorator was accepted unseen, and `async def constraint` was ignored with the misleading warning "has no constraint". Example: `@staticmethod` and `@cache` on `def constraint` at line 26.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-027
- Status: Approved
- History: A-07 (amendments verification F-3), 2026-11-19; Approved in batch in Emacs on 2026-12-20

### REQ-RQR-028 – Problems in line order
- Level: low   Subject: RequirementReader
- Group: Problems
- Text: The RequirementReader shall report the problems of the requirement classes of one file in the order of their lines.
- Rationale: Found by the verification of A-04 to A-06 (F-4): errors for nested requirement classes came before all others. Owner decision 2026-11-19: file order. Example: errors at lines 22, 29 (nested class) and 35 are reported in this order.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-028
- Status: Approved
- History: A-07 (amendments verification F-4), 2026-11-19; Approved in batch in Emacs on 2026-12-20

### REQ-RQR-029 – Unknown decorator form
- Level: low   Subject: RequirementReader
- Group: Problems
- Text: If a class or top-level function has a decorator that ends in `requirement` after a dot but is not `snakeoil.requirement`, then the RequirementReader shall report an error naming it, with the two accepted forms, and shall not read it.
- Rationale: Found by the A-07 verification (F-2): a requirement written as `@sn.requirement(id=..)` vanished without a message. Owner decision 2026-11-19: report it. Replaced since: any other decorator on a requirement class is an error (REQ-RQR-031, A-24, owner decision 2026-12-05; before, `@dataclass` was left alone), and a class without a base and without requirement decorator is an error (REQ-SRD-108, A-22). Example: `@sn.requirement(id="R1")` on class `X` gives an error at the class line.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-029
- Status: Approved
- History: A-09, 2026-11-19; A-24 proposed 2026-12-05: rationale (other decorators and plain classes are no longer left alone); Approved in batch in Emacs on 2026-12-20; 2026-12-24 changed by amendment A-75 (signed by maldun)

### REQ-RQR-030 – Other member in a requirement class
- Level: low   Subject: RequirementReader
- Group: Lost member problems
- Text: If a requirement class body holds anything but its subject, values, constraint, strings, `pass` or `...`, then the RequirementReader shall report an error naming the class and the statement.
- Rationale: Verification of G-MVP (second), G-1: a second condition under another name (`def upper`, `constraint2 = ...`), other assignments and nested classes were dropped. An annotated `constraint: T = ...` is not read and is such a statement. The error is at the line of the statement; where another requirement already reports the statement (subject forms, nested requirement class), that stays the one error.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-032, TC-TRN-011
- Status: Approved
- History: A-24 proposed 2026-12-05; Approved in batch in Emacs on 2026-12-11; 2026-12-23 changed by amendment A-68 (signed by maldun); 2026-12-23 changed by amendment A-69 (signed by maldun)

### REQ-RQR-031 – Extra decorator on a requirement
- Level: low   Subject: RequirementReader
- Group: Lost member problems
- Text: If a requirement class or requirement function has a decorator besides its requirement decorator, then the RequirementReader shall report an error naming the class or function and the decorator at the decorator's line. `abstract`, `private` and `public` on a class are reported by the structure reader and not twice.
- Rationale: Verification of G-MVP (second), G-1: `@final` was ignored. Where a requirement already reports the decorator (REQ-RQR-029, a second requirement decorator, a visibility mark), that stays the one error.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-033
- Status: Approved
- History: A-24 proposed 2026-12-05; Approved in batch in Emacs on 2026-12-11; 2026-12-24 changed by amendment A-75 (signed by maldun)

### REQ-RQR-032 – Class keyword on a requirement class
- Level: low   Subject: RequirementReader
- Group: Lost member problems
- Text: If a requirement class has a class keyword, then the RequirementReader shall report an error naming the class and the keyword at the line of the class.
- Rationale: Verification of G-MVP (second), G-1: the keyword was ignored.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-034
- Status: Approved
- History: A-24 proposed 2026-12-05; Approved in batch in Emacs on 2026-12-11

### REQ-RQR-033 – Late string in a requirement class
- Level: low   Subject: RequirementReader
- Group: Lost member problems
- Text: If a string statement is not the first statement of a requirement class body, then the RequirementReader shall report a warning with its line that the string is ignored.
- Rationale: Added while drafting A-24: such a string is dropped without a message today. A warning, not an error, as for every other late string (REQ-SRD-089).
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-035
- Status: Approved
- History: A-24 proposed 2026-12-05; Approved in batch in Emacs on 2026-12-11

### REQ-RQR-034 – Extra argument of a requirement decorator
- Level: low   Subject: RequirementReader
- Group: Lost member problems
- Text: If a requirement decorator has an argument besides `id`, then the RequirementReader shall report an error naming the argument.
- Rationale: Verification of A-24/A-25, F-2a: extra arguments of `@requirement(...)` were dropped. This holds for requirement functions too.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-036
- Status: Approved
- History: A-26 proposed 2026-12-06, wording approved by maldun 2026-12-11; Approved in batch in Emacs on 2026-12-11; 2026-12-24 changed by amendment A-75 (signed by maldun)

### REQ-RQR-035 – Form of a constraint method
- Level: low   Subject: RequirementReader
- Group: Lost member problems
- Text: If a `def constraint` of a requirement class has a parameter with a default, a return annotation other than `bool`, or a parameter other than self that is not annotated with the subject, then the RequirementReader shall report an error naming the method.
- Rationale: Behavior of the code since slice 3 that no requirement stated (F-A4 (c) of the A-26 verification); `-> 'bool'` and `-> None` are errors too. The lambda form has no annotations.
- Parent: REQ-RDR-006
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-037
- Status: Approved
- History: A-27 proposed 2026-12-11, owner decisions of 2026-12-11 (split of REQ-SRD-122, F-A7); Approved in batch in Emacs on 2026-12-11; 2026-12-23 changed by amendment A-67 (signed by maldun)

### REQ-RQR-036 – Requirement function
- Level: low   Subject: RequirementReader
- Group: Demand reading
- Text: The RequirementReader shall read each top-level function decorated with `requirement` as a requirement with its id, name, docstring as prose and the subject that its only parameter names.
- Rationale: Example: `def positive(c: Clock)` gives name positive, subject Clock.
- Parent: REQ-RDR-017
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-RQR-037 – Subject after self
- Level: low   Subject: RequirementReader
- Group: Demand reading
- Text: The RequirementReader shall take the subject of a constraint method with self from the annotation of its second parameter.
- Rationale: Example: `def constraint(self, u: Usage)` gives subject Usage.
- Parent: REQ-RDR-017
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-RQR-038 – Requirement values
- Level: low   Subject: RequirementReader
- Group: Demand reading
- Text: The RequirementReader shall read each assignment in a requirement class, other than subject and constraint, as a value with its name and literal, calculating a constant expression.
- Rationale: Example: `longest = 60.0`.
- Parent: REQ-RDR-017
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23; 2026-12-23 changed by amendment A-71 (signed by maldun)

### REQ-RQR-039 – Version of a requirement
- Level: low   Subject: RequirementReader
- Group: Demand reading
- Text: The RequirementReader shall read a requirement class derived from a requirement class with the name of the base and only the values given anew.
- Rationale: The writer redefines only these (RQT-008). Example: `class Short(Long): longest = 5.0`.
- Parent: REQ-RDR-017
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-RQR-040 – Assert conditions
- Level: low   Subject: RequirementReader
- Group: Demand reading
- Text: The RequirementReader shall read each assert statement of a constraint function as one condition, in source order.
- Rationale: A checker can then name the demand that fails.
- Parent: REQ-RDR-017
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-RQR-041 – Conditions under if
- Level: low   Subject: RequirementReader
- Group: Demand reading
- Text: The RequirementReader shall read an assert inside if statements as an implication from the conditions of those statements, each negated under else.
- Rationale: Example: `if a: assert b` gives implies(a, b).
- Parent: REQ-RDR-017
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-RQR-042 – Conditional expression
- Level: low   Subject: RequirementReader
- Group: Demand reading
- Text: The RequirementReader shall read `b if a else c` in a constraint as a conditional expression with its three parts.
- Rationale: The writer needs all three (RQT-007).
- Parent: REQ-RDR-017
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-RQR-043 – Local names
- Level: low   Subject: RequirementReader
- Group: Demand reading
- Text: The RequirementReader shall replace each use of a local name of a constraint function by the expression assigned to it.
- Rationale: The model has no local names.
- Parent: REQ-RDR-017
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-RQR-044 – Value references
- Level: low   Subject: RequirementReader
- Group: Demand reading
- Text: The RequirementReader shall read `self.<name>` in a constraint as a reference to the requirement value of that name.
- Rationale: The writer writes it as the attribute.
- Parent: REQ-RDR-017
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-RQR-045 – Return True missing
- Level: low   Subject: RequirementReader
- Group: Demand problems
- Text: If a constraint function with assert statements does not end with `return True` outside every if statement, then the RequirementReader shall report an error naming the requirement and the line of the function.
- Rationale: DGN-008.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23; 2026-12-23 changed by amendment A-74 (signed by maldun)

### REQ-RQR-046 – Other statement
- Level: low   Subject: RequirementReader
- Group: Demand problems
- Text: If a constraint function holds a statement outside assert, if, early local names and a final return, then the RequirementReader shall report an error naming the statement and its line.
- Rationale: DGN-009. Also a name assigned twice.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-RQR-047 – Nothing demanded
- Level: low   Subject: RequirementReader
- Group: Demand problems
- Text: If a constraint function demands nothing or an assert statement tests a tuple, then the RequirementReader shall report an error naming the line.
- Rationale: DGN-010.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-RQR-048 – Two subjects
- Level: low   Subject: RequirementReader
- Group: Demand problems
- Text: If the subject assignment of a requirement class names another type than its constraint parameter or than the subject of its base, then the RequirementReader shall report an error naming both.
- Rationale: DGN-011.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23; 2026-12-24 changed by amendment A-75 (signed by maldun)

### REQ-RQR-049 – Unknown value
- Level: low   Subject: RequirementReader
- Group: Demand problems
- Text: If a constraint uses `self.<name>` that neither the requirement nor its bases define, then the RequirementReader shall report an error naming the name and the line.
- Rationale: DGN-012.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-RQR-050 – Written False
- Level: low   Subject: RequirementReader
- Group: Demand problems
- Text: If a constraint of an error-free requirement has the constant False as a possible result, then the RequirementReader shall report a warning naming the requirement and the line.
- Rationale: DGN-017.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23; 2026-12-25 changed by amendment A-80 (signed by maldun)

### REQ-RQR-051 – Version without id
- Level: low   Subject: RequirementReader
- Group: Demand problems
- Text: If a class derived from a requirement class has no requirement decorator, then the RequirementReader shall report an error naming the class.
- Rationale: DGN-018.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-RQR-052 – Version with constraint
- Level: low   Subject: RequirementReader
- Group: Demand problems
- Text: If a class derived from a requirement class defines `constraint`, then the RequirementReader shall report an error naming the class and the line.
- Rationale: DGN-019.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-RQR-053 – Assert with message
- Level: low   Subject: RequirementReader
- Group: Demand problems
- Text: If an assert statement in a constraint function has a message, then the RequirementReader shall report an error naming the line.
- Rationale: DGN-021.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-RQR-054 – Annotated constraint
- Level: low   Subject: RequirementReader
- Group: Lost member problems
- Text: If a requirement class writes `constraint` with an annotation, then the RequirementReader shall report only an error naming the class and saying to write the constraint without one.
- Rationale: Split off REQ-RQR-030 (A-69). "Only": the warning of REQ-RQR-018 does not come on top.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQR-030
- Status: Approved
- History: 2026-12-23 added by amendment A-69 (signed by maldun); Approved confirmed in Emacs on 2026-12-23

### REQ-RQR-055 – Form of a requirement function
- Level: low   Subject: RequirementReader
- Group: Demand problems
- Text: If a requirement function lacks exactly one parameter annotated with a part, or has a default, type parameters or a return annotation other than `bool`, then the RequirementReader shall report an error naming it.
- Rationale: Found in the check of 2026-12-23: REQ-RQR-035 covers only the method of a class.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Binding: fixed
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23; 2026-12-24 changed by amendment A-77 (signed by maldun)

### REQ-RQR-056 – Value that is not constant
- Level: low   Subject: RequirementReader
- Group: Demand reading
- Text: If a value is neither a literal nor a constant expression that has a result, then the RequirementReader shall report an error naming the value and its line.
- Rationale: DGN-022. Only the first value problem of a requirement is reported; the next one shows after it is fixed. Nothing is written in the meantime.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 added by amendment A-71 (signed by maldun); Approved confirmed in Emacs on 2026-12-23; 2026-12-24 changed by amendment A-75 (signed by maldun)

### REQ-RQR-057 – Float values
- Level: low   Subject: RequirementReader
- Group: Demand value types
- Text: The RequirementReader shall read a whole number as a float where the value's annotation or the value of its base is a float.
- Rationale: Found while drafting the writer: `longest: float = 24 * 60 * 60` would otherwise be written as Integer.
- Parent: REQ-RDR-017
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Binding: fixed
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; Approved confirmed in Emacs on 2026-12-23

### REQ-RQR-058 – Value named like the parameter
- Level: low   Subject: RequirementReader
- Group: Value problems
- Text: If a value has the name of the constraint parameter of its requirement or of its base, then the RequirementReader shall report an error naming the value and its line.
- Rationale: DGN-023.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 added by amendment A-74 (signed by maldun); Approved confirmed in Emacs on 2026-12-23

### REQ-RQR-059 – Value of another type in a version
- Level: low   Subject: RequirementReader
- Group: Value problems
- Text: If a version gives a value a type other than the type it has in the base, then the RequirementReader shall report an error naming the value and its line.
- Rationale: DGN-024.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 added by amendment A-74 (signed by maldun); Approved confirmed in Emacs on 2026-12-23

### REQ-RQR-060 – Value given twice
- Level: low   Subject: RequirementReader
- Group: Value problems
- Text: If a requirement class gives a value twice, then the RequirementReader shall report an error naming the value and the line of the second one.
- Rationale: DGN-025.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-24 added by amendment A-75 (signed by maldun)

### REQ-RQR-061 – New value in a version
- Level: low   Subject: RequirementReader
- Group: Value problems
- Text: If an error-free version gives a value that no requirement it derives from has, then the RequirementReader shall report a warning that no constraint uses the value, naming the value and its line.
- Rationale: DGN-026.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-24 added by amendment A-75 (signed by maldun); 2026-12-25 changed by amendment A-81 (signed by maldun)

### REQ-RQR-062 – Version with a further base
- Level: low   Subject: RequirementReader
- Group: Lost member problems
- Text: If a class derived from a requirement class has a further base class, then the RequirementReader shall report an error naming the class and the further base.
- Rationale: DGN-027.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-24 added by amendment A-75 (signed by maldun)

### REQ-RQR-063 – Local name that is not used
- Level: low   Subject: RequirementReader
- Group: Demand problems
- Text: If a constraint function assigns a local name that nothing reads, then the RequirementReader shall report a warning that the name is not used, naming the name and its line.
- Rationale: DGN-028.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-24 added by amendment A-77 (signed by maldun)

### REQ-RQR-064 – Constraint that is too large
- Level: low   Subject: RequirementReader
- Group: Limits of the translator
- Text: If a written-out constraint has more parts than the part limit, then the RequirementReader shall report an error naming the requirement, the limit, how to change it and the line of the constraint.
- Rationale: DGN-029. The size is counted without writing the constraint out.
- Parent: REQ-RDR-009
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-DGN-029
- Status: Approved
- History: 2026-12-25 added by amendment A-78 (signed by maldun)

## Assumptions

none

## Traceability
| Requirement | Level | Parent | Subject (part) | Functions | Interfaces | Verified by | Status |
|---|---|---|---|---|---|---|---|
| REQ-RQR-001 | low | REQ-RDR-007 | RequirementReader | – | – | TC-RQR-001, TC-RQR-031 | Draft |
| REQ-RQR-002 | low | REQ-RDR-007 | RequirementReader | – | – | TC-RQR-002 | Draft |
| REQ-RQR-003 | low | REQ-RDR-007 | RequirementReader | – | – | TC-RQR-003 | Draft |
| REQ-RQR-004 | low | REQ-RDR-008 | RequirementReader | – | – | TC-RQR-004 | Draft |
| REQ-RQR-005 | low | REQ-RDR-008 | RequirementReader | – | – | TC-RQR-005 | Draft |
| REQ-RQR-006 | low | REQ-RDR-008 | RequirementReader | – | – | TC-RQR-006 | Draft |
| REQ-RQR-007 | low | REQ-RDR-008 | RequirementReader | – | – | TC-RQR-007 | Draft |
| REQ-RQR-008 | low | REQ-RDR-008 | RequirementReader | – | – | TC-RQR-008 | Draft |
| REQ-RQR-009 | low | REQ-RDR-008 | RequirementReader | – | – | TC-RQR-009 | Draft |
| REQ-RQR-010 | low | REQ-RDR-008 | RequirementReader | – | – | TC-RQR-010 | Draft |
| REQ-RQR-011 | low | REQ-RDR-008 | RequirementReader | – | – | TC-RQR-011 | Draft |
| REQ-RQR-012 | low | REQ-RDR-008 | RequirementReader | – | – | TC-RQR-012 | Draft |
| REQ-RQR-013 | low | REQ-RDR-008 | RequirementReader | – | – | TC-RQR-013 | Draft |
| REQ-RQR-014 | low | REQ-RDR-009 | RequirementReader | – | – | TC-RQR-014 | Draft |
| REQ-RQR-015 | low | REQ-RDR-009 | RequirementReader | – | – | TC-RQR-015 | Draft |
| REQ-RQR-016 | low | REQ-RDR-009 | RequirementReader | – | – | TC-RQR-016 | Draft |
| REQ-RQR-017 | low | REQ-RDR-009 | RequirementReader | – | – | TC-RQR-017, TC-RQR-030 | Draft |
| REQ-RQR-018 | low | REQ-RDR-009 | RequirementReader | – | – | TC-RQR-018 | Draft |
| REQ-RQR-019 | low | REQ-RDR-009 | RequirementReader | – | – | TC-RQR-019 | Draft |
| REQ-RQR-020 | low | REQ-RDR-009 | RequirementReader | – | – | TC-RQR-020 | Draft |
| REQ-RQR-021 | low | REQ-RDR-008 | RequirementReader | – | – | TC-RQR-021 | Draft |
| REQ-RQR-022 | low | REQ-RDR-009 | RequirementReader | – | – | TC-RQR-022 | Draft |
| REQ-RQR-023 | low | REQ-RDR-009 | RequirementReader | – | – | TC-RQR-023 | Draft |
| REQ-RQR-024 | low | REQ-RDR-009 | RequirementReader | – | – | TC-RQR-024 | Draft |
| REQ-RQR-025 | low | REQ-RDR-009 | RequirementReader | – | – | TC-RQR-025 | Draft |
| REQ-RQR-026 | low | REQ-RDR-009 | RequirementReader | – | – | TC-RQR-026, TC-RQR-031 | Draft |
| REQ-RQR-027 | low | REQ-RDR-009 | RequirementReader | – | – | TC-RQR-027 | Draft |
| REQ-RQR-028 | low | REQ-RDR-009 | RequirementReader | – | – | TC-RQR-028 | Draft |
| REQ-RQR-029 | low | REQ-RDR-009 | RequirementReader | – | – | TC-RQR-029 | Draft |
| REQ-RQR-030 | low | REQ-RDR-006 | RequirementReader | – | – | TC-RQR-032, TC-TRN-011 | Draft |
| REQ-RQR-031 | low | REQ-RDR-006 | RequirementReader | – | – | TC-RQR-033 | Draft |
| REQ-RQR-032 | low | REQ-RDR-006 | RequirementReader | – | – | TC-RQR-034 | Draft |
| REQ-RQR-033 | low | REQ-RDR-009 | RequirementReader | – | – | TC-RQR-035 | Draft |
| REQ-RQR-036 | low | REQ-RDR-017 | RequirementReader | – | – | – | Approved |
| REQ-RQR-037 | low | REQ-RDR-017 | RequirementReader | – | – | – | Approved |
| REQ-RQR-038 | low | REQ-RDR-017 | RequirementReader | – | – | – | Approved |
| REQ-RQR-039 | low | REQ-RDR-017 | RequirementReader | – | – | – | Approved |
| REQ-RQR-040 | low | REQ-RDR-017 | RequirementReader | – | – | – | Approved |
| REQ-RQR-041 | low | REQ-RDR-017 | RequirementReader | – | – | – | Approved |
| REQ-RQR-042 | low | REQ-RDR-017 | RequirementReader | – | – | – | Approved |
| REQ-RQR-043 | low | REQ-RDR-017 | RequirementReader | – | – | – | Approved |
| REQ-RQR-044 | low | REQ-RDR-017 | RequirementReader | – | – | – | Approved |
| REQ-RQR-045 | low | REQ-RDR-009 | RequirementReader | – | – | – | Approved |
| REQ-RQR-046 | low | REQ-RDR-009 | RequirementReader | – | – | – | Approved |
| REQ-RQR-047 | low | REQ-RDR-009 | RequirementReader | – | – | – | Approved |
| REQ-RQR-048 | low | REQ-RDR-009 | RequirementReader | – | – | – | Approved |
| REQ-RQR-049 | low | REQ-RDR-009 | RequirementReader | – | – | – | Approved |
| REQ-RQR-050 | low | REQ-RDR-009 | RequirementReader | – | – | – | Approved |
| REQ-RQR-051 | low | REQ-RDR-009 | RequirementReader | – | – | – | Approved |
| REQ-RQR-052 | low | REQ-RDR-009 | RequirementReader | – | – | – | Approved |
| REQ-RQR-053 | low | REQ-RDR-009 | RequirementReader | – | – | – | Approved |
| REQ-RQR-054 | low | REQ-RDR-009 | RequirementReader | – | – | TC-RQR-030 | Approved |
| REQ-RQR-055 | low | REQ-RDR-009 | RequirementReader | – | – | – | Approved |
| REQ-RQR-056 | low | REQ-RDR-009 | RequirementReader | – | – | – | Approved |
| REQ-RQR-057 | low | REQ-RDR-017 | RequirementReader | – | – | – | Approved |
| REQ-RQR-058 | low | REQ-RDR-009 | RequirementReader | – | – | – | Approved |
| REQ-RQR-059 | low | REQ-RDR-009 | RequirementReader | – | – | – | Approved |
| REQ-RQR-060 | low | REQ-RDR-009 | RequirementReader | – | – | – | Approved |
| REQ-RQR-061 | low | REQ-RDR-009 | RequirementReader | – | – | – | Approved |
| REQ-RQR-062 | low | REQ-RDR-009 | RequirementReader | – | – | – | Approved |
| REQ-RQR-063 | low | REQ-RDR-009 | RequirementReader | – | – | – | Approved |
| REQ-RQR-064 | low | REQ-RDR-009 | RequirementReader | – | – | TC-DGN-029 | Approved |
