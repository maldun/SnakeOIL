# Prototype report: original example pair, round 02

Status: Prototype (reviewable draft, no product guarantees until parts are `real`) · Location: `specs/snakeoil/prototype/rounds/02/` · Mock-up code: none (two files) · Date: 2026-11-16
Scope: shipped original example (route B) and G-MVP · Budget: one sitting · Status table: `specs/snakeoil/prototype/status.md`

## Question
Does the agreed syntax (constraint as function, state machine as class with decorators, `__enter__`/`__exit__` as entry/exit actions) work for a second, original model, and what SysML v2 text should it give?

## Hard requirements (top-level only)
| ID | Outcome (from the TLS) | Met? |
|---|---|---|
| FR-1 | Source is handled by ordinary Python tooling | partly: parses with `ast.parse`; style check not run |
| FR-2 | Source translates to SysML v2 text | partly: expected output hand-written, unverified |
| FR-3, FR-4, FR-5 | Parts, requirement with formal part and prose, states with guards | partly: present in the pair |

## What was built
`thermostat.pyoil` (parts, one requirement, one state machine with three states) and `thermostat.sysml` (hand-written expected output). Original design by the owner's route B decision; not derived from any OMG model. No tooling ran besides `ast.parse`.

## Findings
- The agreed conventions fit a second model without change.
- Open: a transition's trigger and guard are both needed in some cases; here the trigger lambda carries the condition and the function body returns True. Convention to settle in Plan.
- Open: assignments inside `__enter__` (`t.heater.power_on = True`) are effects; the SysML sketch names them as actions (`heaterOn`) without a body.

- Updated after owner finding: `Celsius` unit type used for attributes; signature port `status` maps to a `port def` with in/out items in `thermostat.sysml`. Both unverified.
- Owner finding (2026-11-16): use type hints everywhere. Ports get a second, function-signature form next to `Port[Out, T]`.

## Assumptions and choices the prototype made
| ID | Assumption or choice | Alternatives | Evidence |
|---|---|---|---|
| ASM-5 | Floats map to `Real`, bool to `Boolean` | other numeric types | not checked |
| ASM-6 | Two port forms: `Port[In|Out, T]` for one direction; `@port def name(a: A, b: B) -> R` where parameters are in-items and the return type is the out-item (several in/out items, or both directions). Proposal for the owner to confirm | one form only | not checked |
| ASM-7 | Units are named types (`Celsius`), not bare `float`, so the SysML result can use a quantity type; hints must pass a type checker | bare float with unit in a docstring | not checked |
| ASM-8 | Logic in constraints: `and`/`or`/`not` and comparisons stay standard Python; implication as `implies(a, b)` (function, works on plain bools and type checkers) and `a.implies(b)` (method, only on our expression type); temporal as `always(p)` and `never(p)`; no operator overloading for logic. Owner decision 2026-11-16. Open: how comparisons on model attributes get the expression type so the method form type-checks | operator style `&`, `|`, `>>` | decided by owner |
| ASM-3 | SysML syntax correct | – | not checked (spike in Plan) |

## Plausibility evidence
None measured.

## Carry-over (the developer decides)
| Item | Where | Decision: adopt / adapt / drop / stand-in | Reason |
|---|---|---|---|
| Thermostat pair | `thermostat.pyoil`, `thermostat.sysml` | adapt | proposed as the shipped original example; re-derived through Plan |

Decided by: Stefan Reiterer, 2026-11-16.

## Effect on the TLS
None; confirms R-1 mitigation direction.
