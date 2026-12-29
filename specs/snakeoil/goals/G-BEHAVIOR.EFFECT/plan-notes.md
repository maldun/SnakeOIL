# Plan notes: G-BEHAVIOR.EFFECT (working file, 2026-12-29)

Not a signed document. It records what Plan found so far and what the agent proposes; maldun decides.

## EO-5: what the translator does today with a function without a mark
Run on this branch (`default =` of T-88 included), models in the session scratchpad, 2026-12-29.

| Where | Model | Today |
|---|---|---|
| a part | a method `def close(self)`, a helper with a return value, a method with `pass` | error, one per method: `unsupported construct in part 'Pomodoro': FunctionDef [close]` |
| a part | `@property` | the same error (`FunctionDef [left]`) |
| a part | `@effect` | the same error; the decorator does not exist yet |
| a state | a method without `@on_entry`/`@on_exit` | error: `the method 'stray' is not read: it has no @on_entry or @on_exit` |
| a machine | a method without `@transition` (`def close(self, p)`) | error: `the method 'close' is not read: it has no @transition` |

So E-19 already holds in the sense that nothing is dropped silently: every function in a part, a state or a machine is an error today. What changes is the content of the message and that marked functions become legal. No model of `examples/`, the OMG ports or the tests relied on a silent drop. The files that give these errors today are only the sketches `ideas/button_wished.pyoil`, `ideas/pomodoro-sketch.pyoil` and `prototype/effect/close_*.pyoil`, which are the models EFFECT is meant to make work.

Consequence for the plan: the E-19 requirement is a change of messages and of the accepted marks (new `@effect`, `@property`), not a new check. The existing checks to change are named by the unit tests `tests/unit/test_lost_constructs_f6.py` (the method in a machine) and the construct check of parts (TC-SRD for FunctionDef); Plan finds them exactly when it writes the requirements.

## Numbers (look again right before using)
IDs used on the other lines of work on 2026-12-29, counted from the heading lists of each branch:

| Item | `goal/redefine` | `goal/connect.link` | this branch |
|---|---|---|---|
| amendments, tasks | A-99, T-95 (A-100 possible) | A-99 | A-97, T-91 |
| REQ-SRD / SWR / LIB | 138 / 72 / 43 | 145 / 78 / 47 | 138 / 72 / 43 |
| REQ-SYN / STR / DGN | 78 / 50 / 55 | 90 / 58 / 70 | 78 / 50 / 55 |
| HR, TR-CON | 21, 14 | 29, 25 | 21, 14 |

Proposal: do not take numbers in these areas. Open a new area `EFF` (as `IMP` was opened for imports): `REQ-EFF-nnn`, `TC-EFF-nnn`, `TR-EFF-nnn`, with groups of at most 10; `HR-030` and up for the high-level items; amendments from `A-101`, tasks from `T-96`. Nothing then collides when `goal/redefine` and `goal/connect.link` merge first. Cost: a new area means a row in the groups table and in the node folders of reader and writer; the requirement subject still names the part (reader, writer, library).

## Proposed order of the rest of Plan (small batches, each ends with a review)
1. High-level items (HR-030 and up): `default :=` and the fixed choice as pilot-proven forms (measure: the pilot accepts and `Dump.java` resolves the names), the call form with qualified arguments, the step forms of E-1 and E-2; each with the measure from round 09. Review: one batch.
2. Requirements by group in the new area, from E-1 to E-22 and OC-1 to OC-4: steps and marks, start values, preconditions, calls, fixed choice, getter, allowed forms and errors, kinds of values. About 6 groups. Review per group.
3. Architecture and behaviour model, test spec with scenarios, test requirements, then the staging folder for the protected tests (golden files change from `default =` to `default :=`), red tests, `plan.md` with tasks from T-96.

## Open questions for maldun
- The new area `EFF` instead of numbers in the existing areas: yes or no?
- E-4 changes the golden files of T-88 that are not merged yet. Plan builds on this branch as it is (T-88 included); if `goal/redefine` fixes T-88 later, the staging script for the golden files must be redone against the merged state. Do you want the golden-file change staged now or only after G-REDEFINE has merged?

## Decisions of maldun (2026-12-29, in chat)
- New area `EFF`: yes. `REQ-EFF-nnn`, `TC-EFF-nnn`, `TR-EFF-nnn`; `HR-030` and up; amendments from `A-101`; tasks from `T-96`.
- Golden files (E-4, `default =` to `default :=`): staged only after G-REDEFINE has merged. Plan does not write that staging folder now; the plan names it as a task that waits for the merge, and the red tests of the other rules do not depend on it.
