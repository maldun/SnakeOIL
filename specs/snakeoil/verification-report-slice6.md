# Verification report: slice 6 of G-MVP (Snake: state machines, T-29 to T-33)

**Verdict proposal: Verified with findings.** The verdict itself is for people (maldun); no Status line was touched.

- Reviewer: AI reviewer (Claude Sonnet 5.5), fresh session without the implementation chat, 2026-11-28. Owner: maldun.
- Verified commit: `c97dd50` on `goal/mvp` (range `3a6b1fa..c97dd50`). `src/`, `tests/unit/` and `examples/` are identical to `ca41c7c` (slice 6 implemented); `c1d44ea` and `c97dd50` only add the brief and the review log.
- Working tree at the start of the run: the installed protected checks were present but **uncommitted** (`contracts/IF-002-structure-model.md` v4, `test-requirements.md`, five `*_slice6.py` acceptance files, `tests/smoke/test_slice6.py`, `tests/helpers/golden/snake.sysml`). There is no tag `plan-baseline-slice6`. During the run maldun edited Status lines of the slice 6 requirement files in the working tree (Draft to Approved); I did not touch them and they are not part of what I verified.
- Environment: `.venv/bin/*`, `PYTHONPATH=src`, container engine present (real pilot, release 2026-09.1).

## Protected material (check 2)

| Item | Result |
|---|---|
| Installed files against the staged originals in `~/slice6-stage/` (`cmp`) | all 8 files (IF-002 v4, 5 acceptance files, smoke test, golden `snake.sysml`) byte-identical |
| Change to tests of slices 1 to 5 since `plan-baseline-slice5` (`git diff --stat` over `tests/acceptance tests/helpers tests/smoke tests/integration contracts benchmarks`) | none committed; only `contracts/IF-002-structure-model.md` (uncommitted, v3 to v4, additive) |
| `test-requirements.md` | uncommitted diff of +96 lines: TR-SL5-004..006, TR-SL6-001..005, group rows; no existing item loosened (read the diff) |
| `prototype-tests.yaml` | committed change adds only PRT-12 (declared with A-16 and the slice 6 plan) |
| `skip`/`xfail` in acceptance tests | only `skipif` for a missing container engine or missing Flashlight port (older slices); none in slice 6 except the engine guard of the smoke test |
| Amendment A-16 (REQ-BEH-006, TC-BEH-006, TC-TRN-006) | wording in `requirements.md` equals the log text (the log has a comma, "shall write" is shortened; no change of meaning); approved by maldun 2026-11-28. The brief expected the review log to show these three as changed since review: the log has a **re-approval at 21:22 (`c97dd50`, after the fix `5ae242c`)**, `req_review.py status` lists none of the three as changed. The handover still lists the re-approval as open (F-5) |

Process gap (F-6): the protected checks are not committed and not tagged; the baseline of this slice does not exist yet. No agent committed them.

## Re-run table

| Command | Result |
|---|---|
| `pytest -q` | 465 passed, 13 deselected (2.2 s) |
| `pytest -q -m large` (real pilot) | 13 passed (71 s) |
| `ruff check src tests` | clean |
| `ruff check .` | 2 findings in `specs/snakeoil/prototype/rounds/03/expr_spike.py` (I001, UP007; round 03, older than slice 6) |
| `mypy --strict src` | no issues, 29 files |
| `trace_check.py` | 30 errors, 40 warnings, all for older top-level requirements (DGN, REF-001..005, REP, STR, SYN-001..022): "Verified by TC-xxx which is in no test-spec table"; none for a slice 5 or 6 requirement. REQ-SYN-006 is among the 30 (same pattern as all REQ-SYN items: top-level, verified through its children) |
| `goal_check.py` | 1 error (GL4: G-MVP.CORPUS has not agreed; owner step, known), 2 warnings (GL11 size). Branch name `goal/mvp` vs `goal/mvp.snake` in `goal.md` is not flagged by the script but known |
| `req_prototype_tests.py` (requirements of all nodes, `prototype-tests.yaml`, `prototype-results.yaml`) | 0 errors; PRT-09 and PRT-12 pass; PRT-12 covers REQ-BEH-001..006, REQ-WRT-008, REQ-SWR-030..033, REQ-REF-006; `--fingerprint`: PRT-12 `6174857e297e` stored = current |
| `refcheck check prt-12-snake-state-ref.sysml` | ACCEPTED |
| `translate examples/snake.pyoil` | exit 0; equals `tests/helpers/golden/snake.sysml`; `refcheck check` on it: ACCEPTED |
| `test_doc_check.py --tests-dir tests` | 6 errors (T1, tests without docstring, in the implementer's unit files), 6 warnings (T4, contract suites; slices 4, 5 and 6 alike) (F-7) |
| `req_review.py status` | slice 6 scenarios and TR-SL6 approved; 122 items "changed since review" overall (mostly older requirements, mirror text) |
| Adversarial probes (own models, scratchpad) | about 150 small models, see below |

Not run: bandit, vulture, semgrep, dependency audit, license bill (no changes to dependencies in the range; `pyproject.toml` untouched).

## Pilot comparison (check 5)

Translation of `examples/snake.pyoil` against `prototype/runs/prt-12-snake-state-ref.sysml`: identical except the package name (`Snake` against `SnakeModel`) and the header comment. Against `prototype/rounds/01/snake_expected.sysml` (round 01 form, A-16 superseded it) the differences are, all by decision:

1. `ref snakeGame : SnakeGame;` and guards read `snakeGame.keyIn` instead of invented Boolean attributes (`keySpace`, `wallHit`, `selfHit` in the state definition) (A-16).
2. `keyIn` is an `attribute : String` of the part (round 01: a port of `KeyPort`); no port definitions (strict mypy rejects a guard on a port, D-10 notes).
3. No `Position`, `Snake`, `Board` parts, no requirement, no `restart` transition from `over` to `idle` (TR-SL6-001 requires every state machine construct, not the whole sketch).
4. Action comments read `// ...` (body of an action that is `...`); the round 01 form has no comments.

## Verification matrix

| Requirement | Check | Evidence | Result |
|---|---|---|---|
| REQ-LIB-022, 023, 024 | TC-LIB-022..024 | `test_vocabulary_slice6.py` (strict mypy and ruff on the Snake file pass) | pass |
| REQ-RDR-013 | TC-RDR-013 + IF-002 v4 | `test_read_structure_slice6.py`, `test_if_002_slice6.py` | pass |
| REQ-SRD-047..051 | TC-SRD-047..051 | reader tests, unit `test_states_reader.py` | pass |
| REQ-SRD-052..056 | TC-SRD-052..056 | reader tests; probes confirm messages (wrong subject, no or several initial states, unknown source/target, bad guard, bad base, duplicate state) | pass |
| REQ-WRT-008, REQ-SWR-030..033 | TC-WRT-008, TC-SWR-034..037 | writer tests, golden file, PRT-12 | pass |
| REQ-SWR-034, 035 | TC-SWR-038, 039 | writer tests; probes: `Idle`/`idle`, `my_state`/`myState`, state named like the reference, transition named like a state, duplicate transition names all give an error naming both; reserved names (`start`, `self`) warn; keywords (`entry`, `exit`, `do`, `first`, `then`, `state`) are quoted and the pilot accepts | pass |
| REQ-SYN-006, REQ-BEH-001..005 | TC-TRN-006, TC-BEH-001..005 (unit) | golden text, `test_behavior_scenarios.py` | pass |
| REQ-BEH-006 (A-16) | TC-BEH-006, TC-TRN-006 | `test_translate_slice6.py` | pass |
| REQ-REF-006 | TC-REF-006 = SMOKE-TRN-004 | real pilot ACCEPTED (stage 3) | pass |

Test requirements: TR-SL6-001 (stand-in fidelity) inspected: the example uses every construct except the trigger lambda (covered by TC-SRD-051, TC-SWR-037, TC-LIB-023), as the text says. TR-SL6-002/003 (located sources, exact text): inspected in the tests, line numbers come from snippets. TR-SL6-004 (strict mypy and ruff): reproduced with `mypy --strict`. TR-SL6-005 (isolation): the 465 fast tests ran without engine use; accepted by inspection. All met.

## Code against specification, both directions (check 6)

Specified and implemented, including the error cases: all of REQ-SRD-047..056 and REQ-SWR-030..035. IF-002 v4 matches the contract field by field (types, order, defaults, `line` is the line of the `def` as `ast` gives it, guard and trigger are IF-006 expressions with paths after the first parameter). One difference of text: the contract says "the source text of the body statements"; the reader stores `ast.unparse` text, and the writer collapses whitespace in the comment (F-4, already logged by the implementer under "Unspecified behavior").

Behavior in the code that no requirement states (to specify or remove): `staticmethod` decorator ignored (logged, D-10); `StateAction.body` unparsed and joined with `; ` (logged); machine left out on a wrong subject or header, other errors leave the machine (logged); `initial = True` twice in one state accepted; `initial = False` accepted and ignored; a method with `@on_entry` and `@on_exit` becomes two actions of the same name; an entry and an exit action of the same name accepted (pilot accepts); a body with a docstring only gives an action without comment; guards accept comparison chains (written as `a and b`), `not`, mixed `and`/`or` with correct parentheses, negative numbers, strings with quotes and backslashes (escaped), a string with a newline is written with a raw line break inside the SysML string (the pilot accepts it; shared literal rule with slices 2 and 3).

Probe results (translate exit code, then the real pilot on every output with exit 0): of about 150 models, every model with exit 0 was ACCEPTED except the two classes of F-1 and F-2. Covered edge cases that behave as required: machine before its subject part, subject defined later, machine without states (error), two machines on one subject, `Idle`/`idle`, `my_state`/`myState`, SysML keywords and reserved names as state, transition, action, machine and subject-part names, state named like the subject reference (error), transition named like a state (error), self transition, two transitions with the same name (error), `initial` missing or `initial = flag`/annotated (error), `State` class at module level or in a part (error), machine inside a part (error), decorators in either order, a guard with a call (error), path through a nested part usage (`x.inner.w`, accepted and pilot-clean), path to a part usage or a port (error), trigger lambda with another parameter name (accepted), trigger as a named function or with two parameters (error), extra parameters (error), docstring-only and multi-statement action bodies, `//`, `*/`, unicode and newlines in action bodies (one line, pilot-clean), unicode names (quoted).

Edge cases the requirements and scenarios do not cover: `async def` methods, default arguments or annotations other than the subject, repeated `@transition` or `subject =`, `@on_entry` on a machine method, a state nested in a state, `initial: bool = True`, several entry or exit actions in one state, subject part named like its own lower camel form (see findings).

## Findings

| ID | Severity | Requirement | Finding |
|---|---|---|---|
| F-1 | medium | REQ-SWR-030, REQ-BEH-006, REQ-SWR-035 | The reference is named after the camel-cased subject class. If the part is already written in lower camel (`class gadget(Part)`, also `class do(Part)`) the writer emits `ref gadget : gadget;` and `translate` exits 0, but the pilot rejects it ("A usage must be typed by definitions", the type name resolves to the reference itself, and `gadget.a` cannot be resolved). Minimal model: `class gadget(Part): a: attribute[bool]`; `class M(StateMachine): subject = gadget`; `class A(State): initial = True`. Expected: an error, a different reference name, or a requirement that states the limit. |
| F-2 | medium | REQ-SRD-049, REQ-SWR-032 | More than one `@on_entry` (or `@on_exit`) method in one state is read and written (`entry action one; entry action two;`), `translate` exits 0, the pilot rejects it ("A state may have at most one entry action"). Minimal model: state `A` with two methods under `@on_entry`. Expected: an error from the reader (or a stated rule). Neither requirement nor scenario says what happens. |
| F-3 | low | REQ-SRD-049, 050, 056 | Constructs are dropped without a message: a second `@transition` on a method (only the first is read), `async def` transition or action methods (not recognised), `@on_entry`/`@on_exit` on a machine method, a repeated `subject =`, other methods or class attributes in a state. `initial: bool = True` is not seen and gives the misleading "has no initial state". A model silently loses behavior. Expected: an error or a warning; or state the rule. |
| F-4 | low | IF-002 v4, REQ-SRD-049, REQ-SWR-032 | The contract file says "source text" of the body; the reader stores normalised `ast.unparse` text (quotes, spacing) and the writer collapses whitespace. The implementer logged it; the decision (say "unparsed" in the protected contract by amendment, or keep the source segment) is open. Also undefined: a body of `...` or `pass` is written as `// ...`, `// pass`. |
| F-5 | low | docs | `handover.md` ("Open for the owner", point 2) still lists the re-approval of REQ-BEH-006, TC-BEH-006 and TC-TRN-006 as open; the review log (`c97dd50`) records it as done. The brief says the same as the handover. `current-state.md`, `prototype/status.md`, `deviations.md` D-10 and the implementation log otherwise match the code and the test counts (465, 13). |
| F-6 | low | process | The protected checks and the changed contract and test requirements are not committed and there is no `plan-baseline-slice6` tag; the "unchanged since baseline" check (check 2) could only be done against the staged originals. Owner step. The requirement Status edits in the working tree are the owner's. |
| F-7 | low | test hygiene | `test_doc_check.py`: 6 T1 errors (no docstring in `tests/unit/test_behavior_scenarios.py` and `test_states_reader.py`, the implementer's own checks) and T4 warnings for the contract suites of slices 4 to 6. Not protected files; add docstrings with the TC ID and the scenario. |
| F-8 | info | static | `ruff check .` reports 2 older findings in `prototype/rounds/03/expr_spike.py`; the claim "ruff clean" holds for `src` and `tests`. |

Severity: no blocker, no high. F-1 and F-2 are of the kind the brief asks to flag (translate exits 0, the pilot rejects); both are small and are best fixed test first (a new scenario each, through an amendment of the protected test spec) by the owner's decision.

## Process notes and for Phase 7

- Requirement Status lines are Draft in the commit (the owner is approving them in the working tree); the report does not change them.
- GL4 for G-MVP.CORPUS and the branch name of G-MVP.SNAKE are open owner steps; `trace_check` errors are older top-level items without scenarios (not slice 6).
- Nothing was changed except this file. Scratch models are in the session scratchpad (`.../scratchpad/p`, `q`, `r`, `s`).
- For Phase 7: whether `@staticmethod` on every method (D-10) is acceptable to users who write models by hand, and whether writing the comment text of an action body (normalised Python) helps readers of the SysML.
