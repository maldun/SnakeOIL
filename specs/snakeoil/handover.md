# Handover: SnakeOIL

Updated 2026-11-30 (sixth session: slice 8 (package forms, T-39 to T-41, amendments A-18, A-19) implemented and verified with findings (`verification-report-slice8.md`, verified commit `4869586`); short version of the open items in `handover-after-verification-slice8.md`; every open decision is in `specs/snakeoil/decisions-needed.md`, section E for slice 8). Earlier: slice 7 implemented and verified with findings 2026-11-29; slice 6 2026-11-28. Read this first, then `specs/snakeoil/plan.md` and `implementation-log.md`.

## What the project is

SnakeOIL is a Python dialect for modeling that compiles into SysML v2 textual notation (`.pyio` files in, `.sysml` out). The aim: models precise enough that a coding agent can implement the program from them, and as much formal checking as possible. Concept: `input/Concept.md`. License: LGPL-3.0-or-later (`COPYING.LESSER`, GPL text in `COPYING`). Owner: Stefan Reiterer.

## Where things stand

| Goal | State |
|---|---|
| G-MVP (iteration goal), subgoals G-MVP.CORE, G-MVP.SNAKE, G-MVP.CORPUS | CORE and SNAKE agreed 2026-11-16; **CORPUS agreement pending (owner; `goal_check` reports GL4 until then)** |
| G-MVP.CORE: structure, requirements, diagnostics, Flashlight | Slices 1 to 4 implemented and verified independently (reports `verification-report-slice1..4.md`, `verification-report-slice4-fixes.md` (verdict proposed Verified, V-1 and V-2 closed), `-a07.md`, `-amendments-a04-a06.md`). **Slice 5 (Flashlight actions) is implemented and verified with findings** (see below) |
| G-MVP.SNAKE: states, transitions, guards, the Snake model | Slice 6 implemented (T-29 to T-33) and verified with findings (F-1 to F-3, F-5, F-7 fixed); baseline commit and goal acceptance open |
| G-MVP.CORPUS: six further OMG examples (FR-10) | Slice 7 (structure forms, OMG training 02 to 05) implemented (T-34 to T-38) and verified with findings; slice 8 (packages, imports, aliases, comments, documentation: OMG training 01) implemented (T-39 to T-41) and verified with findings; slice 9 (RequirementDerivationExample) and the goal acceptance not started. The owner agreed to the goal in chat 2026-11-29 but has not signed the goal file (`goal_check` GL4) |

Slice numbering (confirmed by the owner 2026-11-25): 4 = Flashlight structure, 5 = Flashlight actions (`action`, `perform`, `succession flow`), 6 = Snake.

What `translate` does today: reads a `.pyio` model (parts, attributes, ports in several forms, attribute and port definitions, typed and conjugated ports, nested part usages, interfaces via `connect`, unit types, requirement classes with prose and constraints) and writes SysML v2 text that the real OMG pilot accepts. Actions (definitions, usages, parameters, succession flows, performs) are translated too (slice 5), and state machines (slice 6: `state def` with a `ref` to the subject, states, entry and exit actions, transitions with a condition).

Slice 4 (structure half of Flashlight): library names `Attribute`, `PortDef`, `Conjugate[P]`, `Interface`, `connect` (T-19), reader (T-20, T-21), writer (T-22), translate and the Flashlight port (T-23). Forms and deviations: `slice4-design.md`, `docs/deviations.md` (D-1 to D-5; D-4 and D-5 were added by me, confirm them). `Conjugate[...]` stays (owner decision, mypy rejects `~P`). Amendment A-10: TC-SWR-018 expects `out 'state' : String;` because `state` is a SysML keyword.

Evidence (my own runs at `3a4c794`): 394 fast tests pass; the 10 large checks pass against the real pilot (including SMOKE-TRN-002 and TC-REF-004 with the Flashlight structure port in `third_party/omg-ports/`, untracked). Ruff and strict mypy clean. The slice 4 fixes (`tests/unit/test_verification_findings_slice4.py`, `test_f6_decisions_slice4.py`) were written by me and are not yet verified independently. Amendment A-11 (owner approved 2026-11-25) put the F-6 behavior into the requirements (REQ-SRD-018, 020, 023 to 028, REQ-SWR-008, 019; TC-SRD-023 to 029, TC-SWR-023); the requirements stay `Draft`. Trace check: 39 errors, 41 warnings, all older gaps (BEH, DGN, REF, REP, STR-001..010, SYN, and TR-SL4-001/002 whose group names are missing in the protected `test-requirements.md` Groups table).

## Slice 5 (Flashlight actions): implemented, verified with findings

Written 2026-11-28. T-24 to T-28 are implemented on `goal/mvp` (`55cc1d2`, `488b94f`, `b8f30cf`, `d72d707`, `9e53d74`); plan in `plan.md` (Slice 5), design in `slice5-design.md`, deviations D-7 to D-9 in `docs/deviations.md`. The protected checks were installed by the owner (`98bcec7`, tag `plan-baseline-slice5`, set after the implementation, so it marks the installed checks, not a red baseline); amendment A-12 (`Interface.perform`, IF-002 v3) is approved. The whole Flashlight port (`third_party/omg-ports/flashlight.pyio`, untracked) translates and the real pilot accepts it.

Forms: `class X(Action)` is `action def`, `x = X()` is the usage `perform` paths need; nested `class A(Action)` is a nested action; `p: Param[Out, T]` or bare `In`/`Out`; `f = flow(A.p, B.q)`; `perform(u.A, p=port.feature)  # noqa: F821` as a statement in a part (D-8); `connect(X.p, Y.q, perform=u.f)`. Code: `reader/actions.py`, `writer/actions.py`, `vocabulary.py`, IF-002 v3 in `model.py`.

Independent verification (fresh agent, 2026-11-27, verified commit 6697b96): `verification-report-slice5.md`, verdict proposal **Verified with findings**. All acceptance checks green (423 fast, 12 large). Findings fixed after the report with regression tests first (`tests/unit/test_verification_findings_slice5.py`): F-1 (usage names in performs), F-2 (repeated keywords), F-3 (usage against package definitions is an error), F-4 (reserved names of action members warn), F-5 (a part class is no parameter type), F-7 (documents). Fast suite 430 passed. **Open for the owner:** F-3 to F-5 behavior needs wording in the requirements (amendments A-13 to A-15 in `implementation-log.md`, approved by maldun 2026-11-28; wording applied in REQ-SWR-012, REQ-SWR-029, REQ-SRD-004, REQ-SRD-031, REQ-SRD-032, REQ-SRD-038, scenarios TC-SWR-032, TC-SWR-033, TC-SRD-042 to 046; these items come back in the review); F-6 (test requirements for the unit-level TC ids of slice 5, `satisfy` link of REQ-SRD-041, mirror `specification.sysml` stale, PRT-09 stale after requirement changes); F-8 (behavior only the code defines, to be written into requirements or the log); O-1 (a bare scalar part member `q: float` is written `part q : Real` and the pilot rejects it; predates slice 5). The Status lines of the slice 5 requirements are for people to set.

Prototype tests: PRT-09, PRT-10, PRT-11 are run and recorded; PRT-01..08 were re-run on 2026-11-27 (results and fingerprints in `prototype-results.yaml`), and their declaration is **proposed** in `specs/snakeoil/prototype/proposed-prototype-tests-prt01-08.yaml`: the owner pastes it into `prototype-tests.yaml` (which now holds only PRT-09) and fills in the waivers (`decided_by`, `decided`). Review of the slice 5 scenarios and TR-SL5-001..003 is logged (`3491f7d`).

## Slice 6 (Snake): implemented, verified with findings, fixes done

Written 2026-11-28. T-29 to T-33 are implemented on `goal/mvp` (`cb6a229`, `53e560c`, `853d4c5`; the work stayed on `goal/mvp` by decision of maldun, the goal file of G-MVP.SNAKE still names `goal/mvp.snake`). Plan: `plan.md` section "Slice 6"; design: `slice6-design.md`.

**What exists.** Forms: `class GameFlow(StateMachine)` with `subject = SnakeGame`; nested `class Idle(State)` with `initial = True` (or `initial: bool = True`); `@on_entry` / `@on_exit` methods in a state (at most one of each); `@transition(Idle, Running, trigger=lambda g: ...)` on a machine method whose single `return` is the guard; **each such method carries `@staticmethod` below the decorator** (strict mypy rejects a method without `self`; D-10). Guards read typed attributes of the subject (a guard comparing a port with a string fails strict mypy, so `key_in` is `attribute[str]`). The SysML has `state def` with `ref <subject> : <Part>;` (A-16), `entry; then <initial>;`, states, `entry action x; // body`, `transition t first a if cond then b;` (trigger and guard joined with `and`). Code: `vocabulary.py`, `model.py` (IF-002 v4), `reader/states.py`, `writer/states.py`, collisions and reserved names in `writer/structure.py`. Example: `examples/snake.pyio` (translates to `tests/helpers/golden/snake.sysml`, accepted by the real pilot, PRT-12).

**Specification.** Requirements REQ-LIB-022..024, REQ-RDR-013, REQ-WRT-008, REQ-SRD-047..058, REQ-SWR-030..036 and REQ-BEH-006 as amended; amendments A-16 (REQ-BEH-006, subject reference) and A-17 (verification findings, REQ-SRD-057, 058, REQ-SWR-036); scenarios TC-LIB-022..024, TC-RDR-013, TC-WRT-008, TC-SRD-047..058, TC-SWR-034..040, TC-TRN-006, TC-BEH-001..006, TC-REF-006, SMOKE-TRN-004; test requirements TR-SL5-004..006 and TR-SL6-001..005; PRT-12; deviation D-10. All requirements and scenarios are reviewed and logged as approved by maldun (batches 1 to 6, last `78895e8`); the requirement Status lines of slice 6 were signed by maldun in the working tree (Approved) and are **not committed**.

**Independent verification** (fresh agent, `verification-report-slice6.md`, `5be72c4`, verified commit `c97dd50`): Verified with findings, no blocker. F-1 (subject part in lower camel case gave `ref gadget : gadget;`, pilot rejects), F-2 (second entry or exit action), F-3 (constructs dropped silently), F-5 (handover), F-7 (docstrings) are fixed (`0cdd042`, regression tests first in `tests/unit/test_verification_findings_slice6.py`); F-4 (body text) by the contract patch `patch-a17.sh` (done by the owner); F-6 is the missing baseline commit and tag (owner); F-8 is old prototype code (`prototype/rounds/03/expr_spike.py`, 2 ruff findings, left). The fixes were not re-verified (optional).

**Evidence** (my own runs at `0cdd042`): 470 fast tests and 13 large checks (real pilot) pass; ruff, ruff format and strict mypy clean; `trace_check`: 30 errors, 40 warnings, all older gaps (scenarios of DGN, REF-001..003, 005, REP, STR, SYN missing; no `pytest.mark.req` markers), none for slices 5 and 6; `test_doc_check`: 0 errors, 6 warnings in the contract suites.

**Open for the owner (slice 6):**
1. **Baseline commit and tag.** Uncommitted in the working tree: the installed red tests (`tests/acceptance/**/test_*slice6.py`, `tests/smoke/test_slice6.py`, `tests/helpers/golden/snake.sysml`), `contracts/IF-002-structure-model.md` (v4, body rule patched), `test-requirements.md` (TR-SL5-004..006, TR-SL6-001..005, Applies-to lines patched), the requirement files of nodes N-1, N-2, N-2.1, N-3, N-3.1 with your Status edits and the new requirements, their `specification.sysml` mirrors, `architecture.sysml` (satisfy links). Delete `test-requirements-slice5-unit-proposal.md` and `test-requirements-slice6-proposal.md` (already pasted), then `git add -A && git commit` and `git tag plan-baseline-slice6` (marks the installed checks, as in slice 5).
2. **Status lines** of TR-SL5-004..006 and TR-SL6-001..005 in the protected `test-requirements.md` are still Draft (reviewed, not signed).
3. **Review not yet logged:** the Slice 6 section of `plan.md`.
4. **Decisions** logged under "Unspecified behavior": the reader ignores a `staticmethod` decorator (add a clause to REQ-SRD-049/050?); a machine stays when one of its elements is bad; a `...` or `pass` body is written as `// ...` or `// pass`.
5. **Prototype declarations:** paste PRT-01..08, 10, 11 and decide the 8 waivers (`prototype/proposed-prototype-tests-prt01-08.yaml`); only PRT-09 and PRT-12 are declared.
6. **G-MVP.SNAKE:** settle the branch name (`goal/mvp.snake` in `goal.md` vs work on `goal/mvp`), run `goal_check.py`, then the goal acceptance.

**Next for the agent:** nothing is blocked on me for slice 6. Optional: re-verify the A-17 fixes. Later: G-MVP.CORPUS planning, the patterns goal, the commit phase (merge into `main`, tag; the owner merges).

## Slice 7 (corpus structure forms): implemented, verified with findings

Written 2026-11-29 on `goal/mvp`. Slice 7 = OMG training 02 to 05 (part definitions, generalization, subsetting, redefinition); slice 8 = training 01 (packages, imports, alias, comments) and RequirementDerivationExample (about eight tasks, the split check may cut it again). Design sheet and all decisions: `specs/snakeoil/corpus-design.md` (commits `4e099b4`, `77fd203`).

**Decisions of maldun (2026-11-28/29).** Two slices as in the goal file; forms as in the sketch with two changes from the spike: `subsets("parts")` (the member name as a string, ruff F821 otherwise) and `Many[T, Literal[4]]` / `Many[T, Literal[4], Literal[6]]` (`Many[T, 4]` fails strict mypy). Library imports: both `from snakeoil.lib.isq import TorqueValue` (B) and `import snakeoil.lib.isq as isq` (A), with a module table (`isq` gives `ISQ`, `scalar_values` gives `ScalarValues`); the public/private import form is settled in slice 8. Deviations accepted for OC-1: only the anonymous `part redefines cyl[4]` (written with a name) and the order of `satisfy` inside a part. The agreement to the goal was given in chat; the goal file is protected, so the signature is the owner's.

**Prototype tests PRT-13..17** (`prototype/runs/prt-13..17-*.sysml`, declared in `prototype-tests.yaml`, commit `a8cfc5e`, covers updated in `97074c9`): the real pilot accepts the target SysML of training 02 to 05 and a same-name redefinition (`part cyl : Cylinder[4] redefines cyl;`). Not yet in `prototype-results.yaml` (run recording with fingerprints still to do).

**Requirements drafted (Status Draft, commit `97074c9`):** REQ-SYN-023..029 (forms), REQ-STR-021..027 and REQ-REF-007 (translation, acceptance), REQ-LIB-025..029, REQ-RDR-014 (IF-002 v5), REQ-WRT-009, REQ-SRD-059..070 (seven reading rules, five error cases), REQ-SWR-037..043. Forms: `status: attribute[VehicleStatus]` and members in `class VehicleStatus(Attribute)`, `driver: Ref[Person]`, `@abstract`, `class X(A, B)`, `Many[...]`, `= subsets("name")`, `= redefines(Class.member)`. `req_lint` clean; `model_sync --write` done; the commit also carries your uncommitted slice 6 Status lines in those files. `trace_check`: 109 errors (28 new ones are the missing scenarios and `satisfy` links, not yet checked one by one).

**Done 2026-11-29 (second session):** (1) scenarios in `test-spec.md` (TC-LIB-025..029, TC-SRD-059..070, TC-RDR-014, TC-SWR-041..047, TC-WRT-009, TC-TRN-007, TC-REF-007, SMOKE-TRN-005 and the table rows); **the TC ids of the writer were renumbered from 037..043 to 041..047** (slice 6 already holds TC-SWR-037..040; REQ-STR-021..027 and REQ-SWR-037..043 now point at 041..047); (2) `satisfy` links in `architecture.sysml`; (3) `test-requirements-slice7-proposal.md` (TR-SL7-001..005 and the Groups rows) and `if-002-v5-proposal.md` for the protected files; no protected test asserts the old error "derives from the part", only the free test `tests/unit/test_verification_findings_slice2.py::test_f4_classes_the_reader_cannot_use_are_reported` (to change in T-36); (4a) `plan.md` section "Slice 7" (T-34 to T-38); (5) PRT-13..17 run on the real pilot (all ACCEPTED) and recorded with fingerprints in `prototype-results.yaml`; (6) deviation D-11 in `docs/deviations.md`. `trace_check`: no `satisfy` and no scenario errors for slice 7; left are the "no test requirement applies" errors (until you paste the proposal) and the missing `pytest.mark.req` markers (until the tests exist).

**Staged 2026-11-29 (third session):** red acceptance tests of slice 7 in `specs/snakeoil/staging/slice7/` (contract v5, vocabulary, reader, writer, translate, smoke, five golden files accepted by the real pilot, `install-slice7.sh` which copies them into `tests/`); the four examples `examples/corpus_*.pyio` are written (free files, not yet type-checked: the vocabulary does not exist). Decisions inside them: field order and defaults of IF-002 v5 as in `if-002-v5-proposal.md` (multiplicity 1 to 1 = none written, so an explicit `Literal[1]` is not distinguished), an empty part ends with `;`, reader errors are asserted by line and by the names in the message, not by wording.

**Next for the agent (slice 7), done 2026-11-29 (kept for the record):** the owner steps first (see `decisions-needed.md`: reinstall script, TR-SL7 and IF-002 v5 patch scripts, baseline tag `plan-baseline-slice7`); then the review batches of the slice 7 requirements (marking is yours); then the open findings F-4 to F-6 and F-10 to F-12 of `verification-report-slice7.md` as you decide; then plan slice 8 (training 01 and the requirement derivation example). T-34 to T-38 are done (`plan.md`); the examples `examples/corpus_*.pyio` and the verification are described in the report.

**Owner steps for CORPUS:** paste `test-requirements-slice7-proposal.md` into the protected `test-requirements.md` and apply `if-002-v5-proposal.md` to the contract, sign the goal file (GL4), set the Status lines (Approved) of the slice 7 requirements after the review batches, and the slice 6 baseline commit and tag (see "Open for the owner (slice 6)"; the working tree still holds the uncommitted slice 6 tests, contract, `test-requirements.md` and `architecture.sysml`).

**Open from slice 5 (owner steps; some are done: the test requirements of slice 5 were pasted by script on 2026-11-28):**
1. **Emacs restart:** after it run `M-x requirement-enable-claude-tools` (the `requirement_*` tools in a Claude session are registered then; the updated skill allows `requirement_set_status` with `Approved` only after `M-x requirement-delegate-gates` on the file, 15 minutes, one gate). The attempt on `nodes/N-1-language-lib/requirements.md` still failed with "gate status: people decide" (old registration or expired delegation). Items waiting for `Approved`: REQ-LIB-018..021 (`nodes/N-1-language-lib/requirements.md`), REQ-RDR-012 (`nodes/N-2-reader/requirements.md`), REQ-WRT-007 (`nodes/N-3-writer/requirements.md`), REQ-SYN-017..022 and REQ-STR-016..020 (`requirements.md`); their review is logged as approved. Otherwise `C-c r S` or `requirement-approve-drafts`.
2. **Protected `test-requirements.md`:** (done by script on 2026-11-28, see slice 6) paste `specs/snakeoil/test-requirements-slice5-unit-proposal.md` (replace Groups rows 5 and 6, append TR-SL5-004..006; they cover TC-LIB-018, TC-SRD-030..046, TC-SWR-024..033). `.claude/settings.json` denies the agent edits (`Edit/Write(specs/snakeoil/**/test-requirements.md)`); either paste it yourself or lift that pair of rules for the edit. Afterwards run `trace_check.py` (the "no test requirement applies" errors for slice 5 must be gone) and delete the proposal file.
3. **Prototype declarations:** paste `specs/snakeoil/prototype/proposed-prototype-tests-prt01-08.yaml` (tests PRT-01..08, 10, 11 and the 8 waivers with `decided_by`/`decided` to fill in) into `specs/snakeoil/prototype-tests.yaml` (holds only PRT-09; fingerprints in `prototype-results.yaml` depend on the `covers` lists). With the file as proposed `req_prototype_tests.py` reports 0 errors, 0 warnings.
4. **Re-approve in the review log** (`req_review.py mark ... --by maldun --result approved`, on your word): REQ-SWR-012, REQ-SWR-029 (A-13), REQ-SRD-004 (A-15), REQ-SRD-031, 032, 038 (A-13, A-14), the scenarios TC-SWR-032, TC-SWR-033, TC-SRD-042..046 and TR-SL5-004..006 once pasted.
5. **Decisions left** (log "Unspecified behavior"): `flow(A.p, A.p)` and the same `perform` twice are accepted silently (warning?); the order of problems (action classes and port definitions come first); the output position of flows in D-9 or REQ-SWR-024. D-4, D-5 (slice 4) and D-7 to D-9 are still to be confirmed; push `origin/goal/mvp` and `origin/goal/mvp.core`; then the commit phase (merge to `main`, tag). The fast suite is 434 passed, the 12 large checks pass, ruff and strict mypy are clean at the last commit.

**Tool note (requirement-mode):** the batch approval `requirement-approve-drafts` lives only on the branch `feat/approve-drafts` of `~/prog/Lisp/requirement-mode` (worktree `.claude/worktrees/approve-drafts`), not on `main`. It sets Status only; the review log needs `req_review.py mark ...` afterwards (items by ID, or `--group "<node path>:<group>"`), then `model_sync.py --write` for the mirror. Marking is the owner's sign-off: run it on their word.

## Slice 8 (corpus package forms): implemented, verified with findings

Written 2026-11-30 on `goal/mvp`. Slice 8 = OMG training 01 (packages, imports, aliases, comments, documentation, visibility). The requirement derivation example moved to a slice 9 of its own. Design and decisions: `corpus-design.md`, "Slice 8 design"; plan: `plan.md`, "Slice 8" (T-39 to T-41).

**What exists.** Forms: `from snakeoil.lib.isq import TorqueValue` and `from snakeoil.lib import isq` (then `isq.TorqueValue`; module table `isq` to `ISQ`, `scalar_values` to `ScalarValues`), `public_import(...)` for a public import, `Car = Automobile` (alias, written `alias Car for Automobile;`, D-13 proposed), `comment("...")` unnamed or `Name = comment("...", about=X)`, docstrings of part, attribute and port definitions and of the module as `doc` (A-18: nine older goldens gained `doc` blocks), `@private` / `@public` on definitions. Code: `vocabulary.py`, `lib/isq.py`, `lib/scalar_values.py`, `reader/packages.py`, `writer/packages.py`, IF-002 v6 in `model.py`. Examples: `examples/corpus_packages.pyio`, `corpus_comments.pyio`, `corpus_documentation.pyio` (goldens in `tests/helpers/golden/`, accepted by the real pilot, SMOKE-TRN-006). Protected checks installed by maldun (`fe5fd27`, tag `plan-baseline-slice8`), A-19 corrections installed (`4869586`).

**Specification.** REQ-SYN-030..037, REQ-STR-028..034, REQ-REF-008, REQ-LIB-030..033, REQ-RDR-015, REQ-SRD-071..086, REQ-WRT-010, REQ-SWR-044..053 (all `Draft`, review batches not logged); scenarios TC-LIB-030..033, TC-RDR-015, TC-SRD-071..086, TC-SWR-048..057, TC-WRT-010, TC-TRN-008, TC-REF-008, SMOKE-TRN-006; TR-SL8-001..006.

**Independent verification** (fresh agent, `verification-report-slice8.md`, `d4b93c6`): verdict proposal Verified with findings; 578 fast, 20 large, mypy clean, ruff 2 findings in protected tests (F-10). Findings F-1 (unknown library member: translate exits 0, pilot rejects), F-2 (duplicate names of comments, aliases, definitions), F-3 (silent drops), F-4 (alias as type), F-6 (nine surviving mutants), F-7 (mirror stale, A-18/A-19 approval not logged), F-8 (GL4, GL5, G7, review, Status) are open; F-9 (stale documents) was fixed 2026-11-30 (this file, `deployment/current-state.md`, `prototype/status.md`). Decisions: `decisions-needed.md`, section E. The probe models and mutation scripts of the verifier are kept in `.stages/verification-slice8-probes/` (untracked, ignored).

## Try it

```bash
./dev venv                  # once: .venv with Python 3.12 and the pinned tools
./dev image                 # once: development image (JDK 21 + Python 3.12), needs podman or docker
export PYTHONPATH=src
.venv/bin/python -m snakeoil translate examples/thermostat.pyio -o /tmp/out.sysml
.venv/bin/python -m snakeoil.refcheck check /tmp/out.sysml         # real pilot: ACCEPTED or REJECTED
.venv/bin/python -m snakeoil.refcheck fetch                         # OMG examples into third_party/ (untracked, EPL-2.0)
```
The first `check` downloads the pinned pilot kernel (126 MB, release 2026-09.1) into `third_party/`. Exit codes: 0 fine, 1 the model or file has an error, 2 the tool itself failed. Details: `specs/snakeoil/deployment/current-state.md`.

## Layout

- `src/snakeoil/`: `vocabulary.py` (names a model imports), `model.py` (data classes of the contracts IF-002 and IF-006), `diagnostics.py`, `reader/` (structure and requirements, `ast` only, never executes a model), `writer/` (structure, requirements, names), `translate.py`, `refcheck/` (runs the pilot in the container).
- `examples/`: original example models (`thermostat.pyio`, `thermostat_structure.pyio`), shipped under our license. OMG examples are never committed.
- `tests/`: `acceptance/` (protected), `helpers/` (protected: stand-ins, golden SysML files, recorded real pilot transcripts, keyword list), `smoke/` (protected, stage 3), `unit/` (free).
- `specs/snakeoil/`: the plan package. Source of truth: the Markdown (`top-level-spec.md`, `high-level-spec.md`, `requirements.md`, node folders under `nodes/`, `test-spec.md`, `test-requirements.md`, `plan.md`). `specification.sysml` files are generated mirrors (`dev-workflow/scripts/model_sync.py --write`), never edit them. `architecture.sysml` is written by people. `decomposition.yaml` is the product tree. `contracts/` holds IF-002, IF-004, IF-006.
- `tools/pins.toml` pins the pilot and example releases; `requirements-dev.lock` pins pytest, ruff, mypy; `containers/Containerfile` is the dev image (Ubuntu 24.04 Temurin JDK 21 + Python 3.12).

## How we work (the process matters)

We follow the seven-phase workflow of the `dev-workflow` skills: Explore, Plan, Implement, Verify, Commit, Deploy, Validate, per goal, with one commit per task and the owner approving every gate. Practical rules that took effort to learn:

1. **Protected material** (tests under `tests/acceptance`, `tests/helpers`, `tests/smoke`, `test-requirements.md`, `stages.yaml`, `plausibility.yaml`, `deferred.md`, `decomposition.yaml`, `.claude/**`) is denied to agent edits by `.claude/settings.json`. New protected tests are staged outside the repository and installed by the owner with a reviewable script, after the owner approved scenarios and test requirements. Never work around a denial; the classifier blocked attempts and was right.
2. **Test first.** Findings from verification become a failing regression test (in `tests/unit/`, free) before the fix. Tests mirror their scenario in `test-spec.md` step by step.
3. **Plan before code, review in small batches** (5 to 7 items, as questionnaires), approvals recorded with `plan-phase/scripts/req_review.py mark` into `review-log.md`.
4. **Verification is done by a fresh agent** that did not see the implementation. Reports: `verification-report-slice1.md`, `verification-report-slice2.md`. Do not run pilot checks at the same time as a verifier unless the runner fix (below) is in place; it is.
5. **A rating of plausibility is a person's.** `plausibility.yaml` holds the owner's ratings for slice 1 only. Slices 2 and 3 are deferred by the owner until the first prototype run; that run has now worked, so the ratings are due (accepted risk recorded in `plan.md`).
6. Do not put scratch files in `/tmp` directly; use the session scratchpad. Staged files of this project lived in `/tmp/claude-1000/-home-maldun-prog-Skills-SnakeOIL/*/scratchpad/` and may be gone; everything approved is committed.

## Decisions of the owner worth knowing

- Python 3.12, parser is the standard `ast`; models are never executed (DR-5). A preparser (SageMath style) is an escape hatch, unused (DR-6). Symbols like `-->` are allowed only once a preparser is used.
- Constraints, guards and triggers are functions; a lambda is the one-liner. Logic stays plain Python (`and`, `or`, `not`); `implies(a, b)` and `always(p)` are functions. State machines are classes built with inheritance and decorators (`@on_entry`, `@on_exit`, `@transition`), as designed in prototype rounds 01 to 03; implemented in slice 6 (methods under `@staticmethod`, D-10).
- Ports: `Port[In, T]` (declarative) or a `@port` function (parameters are inputs, return type the output). Unit types are classes derived from int, float, bool or str.
- Names the SysML text cannot hold are written in single quotes (keywords recorded from the pilot in `tests/helpers/sysml_keywords.txt`, provisional VAL-004); names that collide after camel-casing are errors.
- Requirements: `@requirement(id=...)`, docstring is prose (warning: not verified), `subject = Part`, constraint subset is minimal (OQ-9): no locals, no port values, `always` only outermost, chained comparisons become `and`, minimal parentheses by KerML precedence, `// always` marker comment.
- Examples shipped are original; OMG examples are fetched by script into `third_party/` (EPL-2.0), never committed. Their language ports stay there too.
- G-MVP.CORE first, SNAKE after CORE's first slice; interfaces IF-002, IF-004, IF-006 are deliberately not frozen.

## Findings fixed and found (so you do not rediscover them)

- Pilot behavior learned by running it (`prototype/rounds/03`): scalar types need `private import ScalarValues::*;`; ports must be typed by `port def`; part-typed members must be `part`; `start` clashes with an inherited name; the library path must be absolute inside the container; 123 SysML words are rejected as unquoted names; quoted names work.
- Overlapping pilot runs used to fail at random because each container run relabeled the project folder (`:Z`). The runner now mounts only the pilot folder and a temporary copy of the file with the shared label `z`; a test runs eight real checks at once.
- Strict mypy rejects a signature-port body of `...` or only a docstring (`empty-body`); `raise NotImplementedError` passes. A plain literal default on a unit-typed attribute fails the type check, so the examples avoid it.
- The plain `eclipse-temurin:21-jdk` tag moved to Ubuntu 26.04 (Python 3.14); the image is pinned to `21-jdk-noble`.

## Open items

**Needed for the goal**
1. Slice 4 is done (T-19 to T-23, verified, findings F-1 to F-8 fixed except the owner decisions below).
2. Owner steps open: confirm deviations D-4 and D-5 (D-6 came with A-11); optionally promote the new slice 4 checks to protected acceptance tests; add the two missing groups of TR-SL4 to the protected `test-requirements.md`; confirm G-MVP.CORPUS agreement (GL4); install the staged `prototype-tests.yaml` with `install-prototype-tests.sh` (scratchpad `stage/`, may be gone) and decide the new waivers marked "TO BE CONFIRMED"; run fingerprints and results for PRT-07 and PRT-08; push `origin/goal/mvp` and `origin/goal/mvp.core` (behind); review the slice 4 plan batches; confirm the slice renumbering. Untracked `specs/snakeoil/#requirements.md#` is an Emacs autosave file (2026-11-25): check for unsaved edits, then delete it.
3. Slice 3 was verified independently on 2026-11-19 (`verification-report-slice3.md`, follow-ups A-04 to A-07, A-09); a refresh at the current HEAD is optional. Plausibility ratings are replaced by prototype tests (amendment in `plan.md`).
4. **New goal "patterns"** (metaprogramming and algorithmic modeling with re-used patterns): decided by the owner on 2026-11-25 to be a new goal, not a subgoal of G-MVP; not explored yet. Discussion, use cases, levels A to C, the candidate design (trusted pattern library, models only invoke patterns, DR-5 kept) and five open decisions are in `specs/snakeoil/ideas/patterns-goal-notes.md`. Next: the owner answers the open decisions, then explore-phase (interview, TLS entry, throwaway spike with a `SensorArray(n)` pattern).
5. Slice 6 is implemented (see above); G-MVP.CORPUS is being planned (slice 7 requirements drafted, see "Slice 7").
6. Commit phase (merge `goal/mvp.core` into `goal/mvp`, then `main`, tag a version); the owner merges. Before a subgoal merge run `goal_check.py --parent-ref`.
7. Known older gaps: `trace_check` errors (TC-BEH, TC-DGN, TC-REF-001..003 missing) pre-exist; the IF-006 contract location check and the system-level REQ-SYN checks are open.

**Lower findings, owner decides**
- Slice 1: F-5 (no check covers real downloads), F-6 (half-unpacked pilot cache counts as complete, no container timeout), F-7 (unspecified behavior: image never rebuilt, `exec` without command exits 0, corpus list handling), F-8, F-9 (no checksums, transcript provenance), F-11 (no contract suite for the fake tools).
- Slice 2: F-7 (defaults not checked against the attribute type), F-8 (reserved-name warning narrow, lost when the model has errors), F-9 (columns are UTF-8 byte offsets), F-10 (50,000 parts take 15 s), F-11 (`-o -` creates a file named `-`, output not atomic).
- System-level syntax requirements REQ-SYN-001, 002, 003, 006, 007, 009, 010 have no check of their own (covered by node-level checks); close with a small amendment.
- Unspecified behavior is logged in `implementation-log.md` ("Unspecified behavior") for wording amendments, for example the writer layout rules and the prose normalization.
- Proposed but not made: a project `CLAUDE.md` and an after-edit formatting hook (agent configuration, owner reviews).

## Next steps I would take

1. The owner decisions and steps in `decisions-needed.md` (one file for all of them).
2. Slices 4 to 8 are verified with findings (reports `verification-report-slice4*.md` to `-slice8.md`); a refresh of slice 3 is optional. Owner: set the Status of the slice 4 to 8 requirements.
3. After the slice 8 decisions (section E): fixes for the approved findings, test first; then slice 9 (RequirementDerivationExample) and the acceptance of G-MVP.CORPUS. Later: the patterns goal (`ideas/patterns-goal-notes.md`, explore phase after the owner answers the open decisions).
4. Commit phase: merge into `goal/mvp`, then `main`, tag a version; the owner merges. Checks before it: `.venv/bin/ruff format --check src tests; .venv/bin/ruff check src tests; .venv/bin/mypy src; .venv/bin/python -m pytest -q; .venv/bin/python -m pytest -q -m large`.

Tool notes: `.venv/bin/*` is the only environment (`./dev venv` builds it); agent edits to `test-requirements.md` and other protected files are blocked, so stage them in the scratchpad for the owner. Use the nickname "maldun" for the owner in new documents.

## Pointers

`input/Concept.md`; `specs/snakeoil/top-level-spec.md` (what and why, FR/NFR); `high-level-spec.md` (technology, DR-1..6, dependencies); `goals/*/goal.md`; `prototype/rounds/01..03` (syntax sketches and risk spikes); `research.md`; `review-log.md` (who approved what); skills used: `dev-workflow`, `explore-phase`, `plan-phase`, `decomposition`, `implement-phase`, `verify-phase`.
