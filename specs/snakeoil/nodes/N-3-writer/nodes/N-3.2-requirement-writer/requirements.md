# Requirements: Requirement writer N-3.2 (node)

**Top-level spec:** specs/snakeoil/top-level-spec.md   **High-level spec:** specs/snakeoil/high-level-spec.md   **Status:** Draft   **Plan baseline:** plan-baseline-slice3

<!-- Slice 3 of G-MVP.CORE (requirements translation). Draft of 2026-11-16. -->

## Groups
| Order | Group | What it covers | Requirements |
|---|---|---|---|
| 1 | Requirement definitions | The requirement as SysML | REQ-RQW-001, REQ-RQW-002, REQ-RQW-003, REQ-RQW-004, REQ-RQW-005 |
| 2 | Expressions | Writing constraint expressions | REQ-RQW-006, REQ-RQW-007, REQ-RQW-008, REQ-RQW-009, REQ-RQW-010, REQ-RQW-011 |
| 3 | Prose | Prose and its warning | REQ-RQW-012, REQ-RQW-013, REQ-RQW-014, REQ-RQW-015 |
| 4 | Demand writing | Conditions, values and versions as SysML. Suggestion: discuss – other tools read this output | REQ-RQW-016, REQ-RQW-017, REQ-RQW-018, REQ-RQW-019, REQ-RQW-020, REQ-RQW-021, REQ-RQW-022, REQ-RQW-023, REQ-RQW-024 |

## Requirements

### REQ-RQW-001 – Requirement definition
- Level: low   Subject: RequirementWriter
- Group: Requirement definitions
- Text: The RequirementWriter shall write each requirement as a SysML requirement definition with its id in angle brackets as its identifier and its class name.
- Rationale: Example: `requirement def <'REQ-T-001'> TargetBelowLimit {`.
- Parent: REQ-WRT-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQW-001
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RQW-002 – Subject
- Level: low   Subject: RequirementWriter
- Group: Requirement definitions
- Text: The RequirementWriter shall write the subject of a requirement without a base as a subject usage typed by the subject part.
- Rationale: Example: `subject t : Thermostat;` where t is the name of the constraint parameter.
- Parent: REQ-WRT-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQW-002
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20; 2026-12-23 changed by amendment A-73 (signed by maldun)

### REQ-RQW-003 – Constraint block
- Level: low   Subject: RequirementWriter
- Group: Requirement definitions
- Text: The RequirementWriter shall write the constraint of a requirement as a require constraint block.
- Rationale: Example: `require constraint { t.target < t.limit }` on separate lines.
- Parent: REQ-WRT-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQW-003
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RQW-004 – Always marker
- Level: low   Subject: RequirementWriter
- Group: Requirement definitions
- Text: Where the constraint is always(p), the RequirementWriter shall write the comment line // always above the constraint block and the expression p inside it.
- Rationale: REQ-RQT-005: the pilot sees the plain expression; later checkers read the marker.
- Parent: REQ-WRT-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQW-004
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RQW-005 – Position and layout
- Level: low   Subject: RequirementWriter
- Group: Requirement definitions
- Text: The RequirementWriter shall return the requirement definitions in source order, one block each.
- Rationale: Same layout rules as the structure writer (REQ-SWR-011).
- Parent: REQ-WRT-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQW-005
- Status: Approved
- History: –; A-30 proposed 2026-12-15; Approved in batch in Emacs on 2026-12-20

### REQ-RQW-006 – Comparison and logic
- Level: low   Subject: RequirementWriter
- Group: Expressions
- Text: The RequirementWriter shall write comparisons as in the source and and, or and not as and, or and not.
- Rationale: Example: `not (a and b)`.
- Parent: REQ-WRT-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQW-006
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RQW-007 – Arithmetic and negation
- Level: low   Subject: RequirementWriter
- Group: Expressions
- Text: The RequirementWriter shall write +, -, * and / and the negation as in the source.
- Rationale: Example: `(t.count + 1) * 2`.
- Parent: REQ-WRT-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQW-007
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RQW-008 – Literals
- Level: low   Subject: RequirementWriter
- Group: Expressions
- Text: The RequirementWriter shall write numbers as in the source, bool as true or false and str in double quotes.
- Rationale: Same rules as the defaults of attributes (REQ-SWR-006).
- Parent: REQ-WRT-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQW-008
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RQW-009 – Implication
- Level: low   Subject: RequirementWriter
- Group: Expressions
- Text: The RequirementWriter shall write the implication of b by a as a implies b.
- Rationale: Pilot form confirmed in round 03: `implies`; the operands follow REQ-RQW-010. Example: `t.hysteresis > 1.0 implies t.target < 20.0`.
- Parent: REQ-WRT-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQW-009
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RQW-010 – Parentheses
- Level: low   Subject: RequirementWriter
- Group: Expressions
- Text: The RequirementWriter shall parenthesize an operand only if its operator binds looser than the surrounding operator, binds equally and stands on the right, or is the operand of not or a negation.
- Rationale: Owner decision: minimal parentheses. Binding, loosest first, from the KerML grammar: implies, or, and, equality (== !=), relational (< <= > >=), additive, multiplicative, unary. Python's `not` binds looser than a comparison, SysML's tighter, so `not (a == b)` keeps its parentheses. Examples: `a and b or c`, `(a or b) and c`, `a - (b - c)`, `-(a + b)`.
- Parent: REQ-WRT-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQW-010
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RQW-011 – Attribute paths
- Level: low   Subject: RequirementWriter
- Group: Expressions
- Text: The RequirementWriter shall write an attribute path as the parameter name followed by the member names as written, separated by dots.
- Rationale: Example: `t.max_safe`, `t.sensor.limit`.
- Parent: REQ-WRT-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQW-011
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20; A-57 and A-58 proposed 2026-12-21 (maldun signed A-57)

### REQ-RQW-012 – Prose as documentation
- Level: low   Subject: RequirementWriter
- Group: Prose
- Text: The RequirementWriter shall write the prose of a requirement as a doc comment of the requirement definition.
- Rationale: REQ-RQT-003. Prose of one line is written as `doc /* text */`; longer prose follows REQ-RQW-014. Wording changed by A-05 (the lines are no longer joined).
- Parent: REQ-WRT-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQW-012
- Status: Approved
- History: A-05, 2026-11-19: rationale and check changed; line handling moved to REQ-RQW-014, the comment end to REQ-RQW-015; Approved in batch in Emacs on 2026-12-20

### REQ-RQW-013 – Prose warning
- Level: low   Subject: RequirementWriter
- Group: Prose
- Text: When a requirement has prose, the RequirementWriter shall report a warning that the prose is not verified.
- Rationale: REQ-RQT-004. The warning names the requirement id.
- Parent: REQ-WRT-005
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQW-013
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### REQ-RQW-014 – Prose lines
- Level: low   Subject: RequirementWriter
- Group: Prose
- Text: When the prose has more than one line, the RequirementWriter shall write one doc comment line per prose line, each starting with an asterisk, and the comment end on its own line.
- Rationale: Owner decision 2026-11-19 (F-7): line breaks of the prose are kept; `//` lines were rejected because the pilot drops them, so the prose would no longer be model data (`doc //` is a syntax error). A blank prose line is written as a line with only the asterisk. Example: `doc /*`, ` * First line.`, ` *`, ` * More text.`, ` */`.
- Parent: REQ-WRT-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQW-014
- Status: Approved
- History: A-05 (slice 3 verification F-7, F-8), 2026-11-19; Approved in batch in Emacs on 2026-12-20

### REQ-RQW-015 – Comment marks in prose
- Level: low   Subject: RequirementWriter
- Group: Prose
- Text: The RequirementWriter shall write each comment start or comment end inside the prose with a space between its two characters.
- Rationale: Moved here from the rationale of REQ-RQW-012 (F-7). Owner decision 2026-11-19: both marks are broken, so the rule is the same for both and nothing in the prose looks like a comment mark to a reader or a tool (the pilot would accept `/*`, because the KerML comment does not nest). Example: `ends */ here` gives `ends * / here`, `a /* b` gives `a / * b`.
- Parent: REQ-WRT-004
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Verified by: TC-RQW-015
- Status: Approved
- History: A-05 (slice 3 verification F-7, F-8), 2026-11-19; Approved in batch in Emacs on 2026-12-20

### REQ-RQW-016 – One block for each condition
- Level: low   Subject: RequirementWriter
- Group: Demand writing
- Text: The RequirementWriter shall write each condition of a requirement as a require constraint block of its own, in source order.
- Rationale: RQT-006.
- Parent: REQ-WRT-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; approved by maldun in chat on 2026-12-23 (`review-log.md`), status set with A-75

### REQ-RQW-017 – Always on a condition
- Level: low   Subject: RequirementWriter
- Group: Demand writing
- Text: Where a condition is marked always, the RequirementWriter shall write the comment line // always above the block of that condition.
- Rationale: RQT-005, for one condition among several.
- Parent: REQ-WRT-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; approved by maldun in chat on 2026-12-23 (`review-log.md`), status set with A-75

### REQ-RQW-018 – Conditional expression
- Level: low   Subject: RequirementWriter
- Group: Demand writing
- Text: The RequirementWriter shall write a conditional expression as `if a ? b else c`.
- Rationale: RQT-007. Pilot: accepted (PRT-20).
- Parent: REQ-WRT-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; approved by maldun in chat on 2026-12-23 (`review-log.md`), status set with A-75

### REQ-RQW-019 – Conditional as an operand
- Level: low   Subject: RequirementWriter
- Group: Demand writing
- Text: The RequirementWriter shall parenthesize a conditional expression that is an operand of another operator.
- Rationale: It binds loosest. Pilot: accepted (PRT-20).
- Parent: REQ-WRT-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; approved by maldun in chat on 2026-12-23 (`review-log.md`), status set with A-75

### REQ-RQW-020 – Values
- Level: low   Subject: RequirementWriter
- Group: Demand writing
- Text: The RequirementWriter shall write each value of a requirement without a base as an attribute typed by its literal, with `default =` and the literal.
- Rationale: bool Boolean, int Integer, float Real, str String. Example: `attribute longest : Real default = 60.0;`.
- Parent: REQ-WRT-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; approved by maldun in chat on 2026-12-23 (`review-log.md`), status set with A-75

### REQ-RQW-021 – Version
- Level: low   Subject: RequirementWriter
- Group: Demand writing
- Text: The RequirementWriter shall write a version as a requirement definition that specializes its base, without a subject and without a constraint of its own.
- Rationale: It inherits both. Example: `requirement def <'R2'> Short :> Long`.
- Parent: REQ-WRT-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; approved by maldun in chat on 2026-12-23 (`review-log.md`), status set with A-75

### REQ-RQW-022 – Values of a version
- Level: low   Subject: RequirementWriter
- Group: Demand writing
- Text: The RequirementWriter shall write a version's value that a base has as a redefinition with `default =`, and a new one as a typed attribute.
- Rationale: With `=` a further version is refused: PRT-21, "Cannot override a binding feature value"; PRT-20 accepted.
- Parent: REQ-WRT-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; approved by maldun in chat on 2026-12-23 (`review-log.md`), status set with A-75

### REQ-RQW-023 – Value reference
- Level: low   Subject: RequirementWriter
- Group: Demand writing
- Text: The RequirementWriter shall write a reference to a requirement value as the name of the value.
- Rationale: Example: `c.elapsed <= longest`.
- Parent: REQ-WRT-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; approved by maldun in chat on 2026-12-23 (`review-log.md`), status set with A-75

### REQ-RQW-024 – Value name of the library
- Level: low   Subject: RequirementWriter
- Group: Demand writing
- Text: If a value name is that of a feature a requirement inherits from the library, then the RequirementWriter shall report an error naming it.
- Rationale: REQ-WRT-014 for the new names.
- Parent: REQ-WRT-015
- Priority: Must
- Verification method: Test
- Acceptance criterion: the scenario of the check passes with the stated values
- Binding: fixed
- Status: Approved
- History: 2026-12-23 drafted by the agent in Plan of G-BEHAVIOR.DEMAND; approved by maldun in chat on 2026-12-23 (`review-log.md`), status set with A-75

## Assumptions

none

## Traceability
| Requirement | Level | Parent | Subject (part) | Functions | Interfaces | Verified by | Status |
|---|---|---|---|---|---|---|---|
| REQ-RQW-001 | low | REQ-WRT-004 | RequirementWriter | – | – | TC-RQW-001 | Draft |
| REQ-RQW-002 | low | REQ-WRT-004 | RequirementWriter | – | – | TC-RQW-002 | Draft |
| REQ-RQW-003 | low | REQ-WRT-004 | RequirementWriter | – | – | TC-RQW-003 | Draft |
| REQ-RQW-004 | low | REQ-WRT-004 | RequirementWriter | – | – | TC-RQW-004 | Draft |
| REQ-RQW-005 | low | REQ-WRT-004 | RequirementWriter | – | – | TC-RQW-005 | Draft |
| REQ-RQW-006 | low | REQ-WRT-004 | RequirementWriter | – | – | TC-RQW-006 | Draft |
| REQ-RQW-007 | low | REQ-WRT-004 | RequirementWriter | – | – | TC-RQW-007 | Draft |
| REQ-RQW-008 | low | REQ-WRT-004 | RequirementWriter | – | – | TC-RQW-008 | Draft |
| REQ-RQW-009 | low | REQ-WRT-004 | RequirementWriter | – | – | TC-RQW-009 | Draft |
| REQ-RQW-010 | low | REQ-WRT-004 | RequirementWriter | – | – | TC-RQW-010 | Draft |
| REQ-RQW-011 | low | REQ-WRT-004 | RequirementWriter | – | – | TC-RQW-011 | Draft |
| REQ-RQW-012 | low | REQ-WRT-004 | RequirementWriter | – | – | TC-RQW-012 | Draft |
| REQ-RQW-013 | low | REQ-WRT-005 | RequirementWriter | – | – | TC-RQW-013 | Draft |
| REQ-RQW-014 | low | REQ-WRT-004 | RequirementWriter | – | – | TC-RQW-014 | Draft |
| REQ-RQW-015 | low | REQ-WRT-004 | RequirementWriter | – | – | TC-RQW-015 | Draft |
| REQ-RQW-016 | low | REQ-WRT-015 | RequirementWriter | – | – | – | Approved |
| REQ-RQW-017 | low | REQ-WRT-015 | RequirementWriter | – | – | – | Approved |
| REQ-RQW-018 | low | REQ-WRT-015 | RequirementWriter | – | – | – | Approved |
| REQ-RQW-019 | low | REQ-WRT-015 | RequirementWriter | – | – | – | Approved |
| REQ-RQW-020 | low | REQ-WRT-015 | RequirementWriter | – | – | – | Approved |
| REQ-RQW-021 | low | REQ-WRT-015 | RequirementWriter | – | – | – | Approved |
| REQ-RQW-022 | low | REQ-WRT-015 | RequirementWriter | – | – | – | Approved |
| REQ-RQW-023 | low | REQ-WRT-015 | RequirementWriter | – | – | – | Approved |
| REQ-RQW-024 | low | REQ-WRT-015 | RequirementWriter | – | – | – | Approved |
