# Amendment A-71: a requirement value may be a constant expression (G-BEHAVIOR.DEMAND)

Status: In review

Decided by maldun in chat (2026-12-23). Until this amendment is signed, the approved texts stay in force.

A **constant expression** is made of numbers and `True`/`False` written directly, combined with `+ - * /`, a leading minus, comparisons, `and`, `or` and `not`. It uses no names and no calls. A string is allowed only written directly. The reader calculates the expression from the source; the model is not run.

| Value | Core | Overlay (later) |
|---|---|---|
| `60.0`, `"session"` | accepted | accepted |
| `24 * 60 * 60` | accepted, gives 86400 | accepted |
| `longest * 0.8`, `math.sqrt(2.0)`, `2 ** 10`, `1 / 0` | error | evaluated and written as a number (`1 / 0` fails) |

## Proposed texts

### REQ-SYN-063 (Constant expression as a value), new
- Proposed: The SnakeOILSystem shall read a requirement value written as a constant expression as the result of that expression.

### REQ-DGN-022 (Value that is not constant), new
- Proposed: If a requirement value is neither a literal nor a constant expression that has a result, then the SnakeOILSystem shall report an error naming the value and its line.

### REQ-RQR-038 (Requirement values)
- Today: ... as a value with its name and expression.
- Proposed: The RequirementReader shall read each assignment in a requirement class, other than subject and constraint, as a value with its name and literal, calculating a constant expression.

### REQ-RQR-056 (Value that is not constant), new
- Proposed: If a value is neither a literal nor a constant expression that has a result, then the RequirementReader shall report an error naming the value and its line.

## Not changed
- IF-006 v2: a value stays a `Const`.

## Left for later
- The overlay runs the model and can take any expression; it needs extending for values and requirement functions.
- Formulas that stay formulas in the result: `ideas/formula-expressions-notes.md`.
