# Prototype report: syntax mapping, round 01

Status: Prototype (reviewable draft, no product guarantees until parts are `real`) · Location: `specs/snakeoil/prototype/rounds/01/` · Mock-up code: none (paper sketch, two files) · Date: 2026-11-16
Scope: whole product, language design · Budget: one sitting · Status table: `specs/snakeoil/prototype/status.md`

## Question
Can the core of a SysML v2 model (parts, ports, requirements with formal constraint plus prose, state machine) be written as syntactically valid Python 3 with decorators, classes and annotations, so that IDEs and PEP8 tools work unchanged?

## Hard requirements (top-level only)
| ID | Outcome (from the TLS) | Met? |
|---|---|---|
| FR-1 | Python-like source is accepted by standard Python tooling | partly: sketch is valid Python; not yet machine-checked with `ast.parse` |
| FR-2 | Source translates to SysML v2 text | partly: expected output hand-written, unverified |
| FR-3 | Requirements carry a formal part, prose is marked unverifiable | partly: constraint as function, see ASM-2 |

## What was built
Two files: `snake_sketch.pyoil` (Snake structure, one requirement, a state machine) and `snake_expected.sysml` (hand-written expected output). No tooling ran.

## Findings
- Parts, attributes, ports and requirements map naturally onto classes, annotations and decorators.
- State machines: one class per machine, nested state classes, `__enter__`/`__exit__` as entry/exit actions, decorated transition functions; valid Python (ast.parse check pending). Convention for guard vs. trigger vs. effect still open.
- Formal constraints as strings lose IDE support; functions keep it (owner chose functions).

## Assumptions and choices the prototype made
| ID | Assumption or choice | Alternatives | Evidence |
|---|---|---|---|
| ASM-1 | Types are `attribute[int]`-style generics | plain annotations `x: int` plus marker defaults | not checked |
| ASM-2 | Formal constraint is a function definition, lambda for one-liners (owner decision, OQ-3) | string | decided by owner 2026-11-16 |
| ASM-4 | State machine: base classes (`StateMachine`, `State`, modelled on `contextlib.AbstractContextManager`) plus decorators (`@transition`, as `contextlib` does with `@contextmanager`); owner decision 2026-11-16 | `with`-blocks, class-attribute calls | decided by owner |
| ASM-3 | SysML snippet syntax is correct | – | not checked against the pilot implementation |

## Plausibility evidence
None measured. Rating: estimate, to be settled in Plan by a spike (parse the sketch, run the SysML through the pilot implementation).

## Carry-over (the developer decides)
| Item | Where | Decision: adopt / adapt / drop / stand-in | Reason |
|---|---|---|---|
| Snake sketch | `snake_sketch.pyoil` | adapt | re-derive through Plan; syntax conventions settled there |
| Expected SysML | `snake_expected.sysml` | adapt | unverified; re-derive against the pilot implementation |

Decided by: Stefan Reiterer, 2026-11-16. Only carried items enter Plan.

## Effect on the TLS
Risk R-1 (syntax mapping of behavior and constraints) stays open; OQ-3 resolved by the owner: functions, lambda for one-liners.
