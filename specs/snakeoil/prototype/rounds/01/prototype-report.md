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
| FR-3 | Requirements carry a formal part, prose is marked unverifiable | partly: constraint as string, see ASM-2 |

## What was built
Two files: `snake_sketch.pyio` (Snake structure, one requirement, a state machine) and `snake_expected.sysml` (hand-written expected output). No tooling ran.

## Findings
- Parts, attributes, ports and requirements map naturally onto classes, annotations and decorators.
- State machines are the awkward part: `state(...)` and `transition(...)` class attributes work syntactically, but guards and triggers as strings lose IDE support.
- Formal constraints as strings also lose IDE support; a restricted Python expression (lambda or comparison on attributes) would keep it.

## Assumptions and choices the prototype made
| ID | Assumption or choice | Alternatives | Evidence |
|---|---|---|---|
| ASM-1 | Types are `attribute[int]`-style generics | plain annotations `x: int` plus marker defaults | not checked |
| ASM-2 | Formal constraint is a string | lambda / expression objects, which an IDE can check | not checked |
| ASM-3 | SysML snippet syntax is correct | – | not checked against the pilot implementation |

## Plausibility evidence
None measured. Rating: estimate, to be settled in Plan by a spike (parse the sketch, run the SysML through the pilot implementation).

## Carry-over (the developer decides)
| Item | Where | Decision: adopt / adapt / drop / stand-in | Reason |
|---|---|---|---|
| Snake sketch | `snake_sketch.pyio` | pending | needs person's decision |
| Expected SysML | `snake_expected.sysml` | pending | needs person's decision |

Decided by: <pending>. Only carried items enter Plan.

## Effect on the TLS
Risk R-1 (syntax mapping of behavior and constraints) stays open; ASM-2 raised as open question OQ-3.
