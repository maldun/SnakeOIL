# Amendment A-82: the overlay refuses a requirement that it cannot write (G-BEHAVIOR.DEMAND)

Sign with: M-x requirement-sign

Status: Approved

Source: `verification-report-g-behavior-demand-6.md`, V-31. Until this amendment is signed, the approved texts stay in force and nothing below is applied.

The numbers: A-82 is free over all refs; REQ-DGN-031 to 040 are used on `goal/connect.value`, so the new item is REQ-DGN-041 and its check TC-DGN-041 (2026-12-25).

Decided by maldun in the chat (2026-12-25): the requirement text below.

## Please decide
Signing accepts the proposals. To change one, write it here or say so before you sign.

| # | Question | Proposal |
|---|---|---|
| 1 | The text also covers a method `constraint` with values and a version. Their `RuleError` does not name the requirement today. Change it in T-73? | Yes: every refusal of a rule starts with "requirement 'Name':". Two cases of the new test file hold it. If no: they are removed before signing, and the text is not met for these forms |
| 2 | What does "naming the requirement" mean? | The name of the class or function in quotes, as in other messages (`requirement 'positive'`). Not the id |
| 3 | Which line is "its line"? | For a function the line of `def`, not of the decorator. For a method the line of `def constraint`, as today |

## Requirement
| ID | Change | Proposed text |
|---|---|---|
| REQ-DGN-041 | new, fixed | If the overlay cannot write a requirement of a model into the plain model, then the SnakeOILSystem shall report an error naming the requirement and its line, and write no file. |

Level top, parents FR-13, FR-24 and NFR-3, group 7 "Problems and diagnostics". The rationale is in `staging/a82/install.py`. The overlay is no node of `decomposition.yaml`. So the item is marked "Whole-node" and listed at integration step 6 of N-0, as REQ-DGN-030 is. The test of that step does not run the overlay; TC-DGN-041 is what decides the item.

## What the text covers
Probed on `2b9a35a`, each with `m.pyoil` as the file the overlay writes. The translator alone takes every one of these (exit 0).

| Form | Overlay today | Covered | Meets the text today |
|---|---|---|---|
| requirement function, with and without building code | exit 0, "wrote ...", no R1 in the plain model | yes | no: lost without a message |
| method `constraint` that uses a value | exit 1, `RuleError: the rule cannot be read back: it needs exactly one parameter without a default value` | yes | no: a line and no file, but no name |
| a version of it | the same message, at the line of the base's method | yes | no: the same |
| method `constraint` without values | the same message | yes | no: the same |
| class with a lambda, and a version of it | written, or "plain already" | counter case | – |
| requirement function or method in an imported file | the plain model imports the file as before; written | no: the overlay does not write that file, and the translator reads it | – |

The line that the `RuleError` gives is that of the method (`def constraint`); the traceback above it also shows the decorator. Only the name is missing.

## Not covered
- A requirement in an imported file: nothing is lost. If that file is run through the overlay itself, the text applies to it.
- A function whose statement the overlay never runs (`def` inside `if False:`): it is no requirement of the model. The translator warns that the statement is ignored; the overlay drops it without a message.
- Other things the overlay may lose. Only requirements are in this text; I did not search for more.

## Checks
TC-DGN-041, in one new protected file, `tests/acceptance/translate/test_overlay_requirement_a82.py` (6 cases). It needs `bwrap`, as the unit tests of the overlay do. TR-DEM-002 and 003 get TC-DGN-041.

| Case | `2b9a35a` | Source of `b63f62e` (TR-DEM-003) |
|---|---|---|
| requirement function | red | red |
| requirement function and building code | red | red |
| method with a value | red | red |
| version of it, with building code | red | red |
| counter: class with a lambda | green | green; red on a planted change that refuses it |
| counter: function in an imported file | green | red |

The two green cases also fail on a planted change that refuses every lambda rule and every requirement of an imported file.

## Tried
All on throwaway clones of `2b9a35a`.

- With a trial fix (not kept) the 6 cases pass. Of the other tests outside the slow markers and `pilot`, none changes its result: the 6 red cases of A-81, which T-72 turns green, stay the only failures.
- The install script refuses the unsigned amendment. On a clone where it is marked as signed it runs, and a second run says "already installed" and changes nothing.
- On the installed clone: `decomp_check` 0 errors as before; `trace_check` and `test_doc_check` unchanged; `req_graph` errors unchanged (35); the model mirror has no findings; `ruff` passes on the tests.
- New findings there: 6 `goal_check` errors GL5 (2176 to 2182), the same six that REQ-DGN-030 has, because the parents are in the scope of sibling goals; one `binding_check` warning "fixed but not in the binding map", as REQ-DGN-029 and 030 have, though the row is written; one `req_lint` note "several 'and' after 'shall'" on the decided text.
- Not run: the pilot test stages and the SysML parse by the pilot.

## On applying
`bash specs/snakeoil/staging/a82/install.sh` from the root of the worktree. It writes the requirement, the step list in `decomposition.yaml`, TC-DGN-041, TR-DEM-002 and 003, the new test file, the binding map, the model and its mirror, the review log and a log entry. It commits nothing. The four red cases stay red until T-73.

T-72 is being built while this is drafted. The script changes no file of `src/` and no existing test.

## Not changed
- `stages.yaml`, the examples, `plan.md`, `handover.md`.

## Decision
- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-25
