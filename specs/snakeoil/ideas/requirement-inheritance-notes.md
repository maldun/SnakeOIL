# Notes: inheritance between requirements (input for G-OVERLAY.INHERIT)

From a question of maldun on V-7 of the verification of G-BEHAVIOR.DEMAND (2026-12-24). The cut (maldun, 2026-12-24): **the core stays clear, the overlay resolves inheritance.** In the core a further base of a version is an error (REQ-DGN-027, proposed in A-75) and a version has no constraint of its own (REQ-DGN-019).

## Direction (maldun, 2026-12-24)
- Python's rule holds: with several bases the order decides, and only one constraint survives, that of the first base.
- Who wants to prevent this writes `final` on the constraint.
- Later perhaps: a mechanism like `super` that allows renaming of requirements.

## What was tried
Two requirements `Long` (`longest`) and `Second` (`other`) on the same part.

| Tried | Result |
|---|---|
| Python, `class Both(Long, Second)` | only `Long.constraint` is used; strict mypy reports nothing |
| mypy, `@final` on both constraints | refuses `Both` ("Cannot override final attribute") |
| Python, own constraint `Long.constraint(self, c) and Second.constraint(self, c)` | checks both; strict mypy accepts it |
| SnakeOIL, `@final` on a constraint | refused today ("must be a plain staticmethod") |
| Pilot, `Both :> Long, Second` | rejected: "Only one subject is allowed" |
| Pilot, the same with `subject c : Clock :>> Long::c, Second::c;` | no error, but both constraints hold: not Python's meaning |
| Pilot, a version that redefines the inherited constraint, with one base or two | rejected: "Only one (owned or inherited) result expression is allowed" |
| Pilot, `Both :> Long` with the value of `Second` written into it | accepted |

## What follows
- SysML adds constraints up and cannot replace one. So the replacing has to be finished before the core reads the model: the overlay writes a plain model in which each requirement has at most one base and one constraint.
- The overlay runs the Python code, so Python itself says which constraint and which value survive, also with more than two bases. No second set of rules is needed.
- `typing.final` leaves a mark (`__final__`) that running code can read, so the overlay can report a replaced or hidden `final` constraint. The core does not need `final`: there nothing can be replaced.
- `final` does not make two constraints hold together.
- Today the overlay refuses a requirement class with a base, and does not read constraints with `self` or values. It needs the forms of G-BEHAVIOR.DEMAND first (already noted in A-71, "Left for later").

## What the overlay could write (proposal of the agent)
| In the source | In the plain model |
|---|---|
| the surviving constraint comes unchanged from a base | `class Both(Long)`: stays a version, SysML shows `:> Long` |
| the class has a constraint of its own over a base | a requirement without a base, with its constraint and all values it uses; SysML shows no `:>` |

## Open questions
1. Is the author told that the constraint of `Second` is not in force? Proposal of the agent: a warning, because otherwise a demand disappears in silence (NFR-3).
2. Values of `Second` that the surviving constraint does not use: leave them out, or write them and get the warning of REQ-DGN-026?
3. How are two requirements combined so that both hold: `Long.constraint(self, c) and Second.constraint(self, c)`, `super()`, or not at all? The overlay could write the finished condition.
4. Renaming (like `super`): what is renamed, a value that both bases have, or the requirement itself?
5. A base that only holds values, without a constraint: is it allowed?
