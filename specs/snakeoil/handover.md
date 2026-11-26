# Handover: SnakeOIL

Written 2026-11-27 on branch `goal/mvp` (slice 4 done and verified independently; slice 5 planning is in progress: requirements written and all review batches approved, scenarios for reader and writer written, the rest of Step 3 open). Read this first, then `specs/snakeoil/plan.md` and `implementation-log.md`.

## What the project is

SnakeOIL is a Python dialect for modeling that compiles into SysML v2 textual notation (`.pyio` files in, `.sysml` out). The aim: models precise enough that a coding agent can implement the program from them, and as much formal checking as possible. Concept: `input/Concept.md`. License: LGPL-3.0-or-later (`COPYING.LESSER`, GPL text in `COPYING`). Owner: Stefan Reiterer.

## Where things stand

| Goal | State |
|---|---|
| G-MVP (iteration goal), subgoals G-MVP.CORE, G-MVP.SNAKE, G-MVP.CORPUS | CORE and SNAKE agreed 2026-11-16; **CORPUS agreement pending (owner; `goal_check` reports GL4 until then)** |
| G-MVP.CORE: structure, requirements, diagnostics, Flashlight | Slices 1 to 4 implemented and verified independently (reports `verification-report-slice1..4.md`, `verification-report-slice4-fixes.md` (verdict proposed Verified, V-1 and V-2 closed), `-a07.md`, `-amendments-a04-a06.md`). **Slice 5 (Flashlight actions) is in Plan** (see below) |
| G-MVP.SNAKE: states, transitions, guards, the Snake model | Not started (now slice 6; N-2.3 and N-3.3 requirements not written) |
| G-MVP.CORPUS: six further OMG examples (FR-10) | Goal written, scope narrowed to FR-10, not planned |

Slice numbering (confirmed by the owner 2026-11-25): 4 = Flashlight structure, 5 = Flashlight actions (`action`, `perform`, `succession flow`), 6 = Snake.

What `translate` does today: reads a `.pyio` model (parts, attributes, ports in several forms, attribute and port definitions, typed and conjugated ports, nested part usages, interfaces via `connect`, unit types, requirement classes with prose and constraints) and writes SysML v2 text that the real OMG pilot accepts. State machines and actions are not translated yet.

Slice 4 (structure half of Flashlight): library names `Attribute`, `PortDef`, `Conjugate[P]`, `Interface`, `connect` (T-19), reader (T-20, T-21), writer (T-22), translate and the Flashlight port (T-23). Forms and deviations: `slice4-design.md`, `docs/deviations.md` (D-1 to D-5; D-4 and D-5 were added by me, confirm them). `Conjugate[...]` stays (owner decision, mypy rejects `~P`). Amendment A-10: TC-SWR-018 expects `out 'state' : String;` because `state` is a SysML keyword.

Evidence (my own runs at `3a4c794`): 394 fast tests pass; the 10 large checks pass against the real pilot (including SMOKE-TRN-002 and TC-REF-004 with the Flashlight structure port in `third_party/omg-ports/`, untracked). Ruff and strict mypy clean. The slice 4 fixes (`tests/unit/test_verification_findings_slice4.py`, `test_f6_decisions_slice4.py`) were written by me and are not yet verified independently. Amendment A-11 (owner approved 2026-11-25) put the F-6 behavior into the requirements (REQ-SRD-018, 020, 023 to 028, REQ-SWR-008, 019; TC-SRD-023 to 029, TC-SWR-023); the requirements stay `Draft`. Trace check: 39 errors, 41 warnings, all older gaps (BEH, DGN, REF, REP, STR-001..010, SYN, and TR-SL4-001/002 whose group names are missing in the protected `test-requirements.md` Groups table).

## Slice 5 (Flashlight actions): where planning stands

Design sheet: `specs/snakeoil/slice5-design.md` (read it first). Owner decisions 2026-11-25: package-level action = **class plus instance** (`class IlluminateRegion(Action)` is `action def`, `illuminate_region = IlluminateRegion()` is the `action` usage; the pilot rejects `perform` through a definition, spike run by me); untyped parameters stay untyped (bare `In`/`Out` annotation, `Param[In, T]` when typed); library names `Action`, `Param`, `flow`, `perform` and the binding form `perform(usage.Nested, p=port.feature)` as a bare statement, `connect(a, b, perform=usage.flow)` for interfaces. The pilot accepts the def-plus-usage SysML of the whole Flashlight example (spike, to be recorded as PRT-09).

Requirements (38: REQ-SYN-017..022, REQ-STR-016..020, REQ-LIB-018..021, REQ-RDR-012, REQ-WRT-007, REQ-SRD-029..041, REQ-SWR-022..029): all review batches are **approved by maldun and logged** (`review-log.md`, 2026-11-25 and 2026-11-27). Batch 4b ended with REQ-SRD-041 added (a module-level class with `Action` plus another base is an error) and no reader rule for equal names (the writer's REQ-SWR-029 catches them); batch 5 (writer) got two wording fixes (REQ-SWR-024 flow name comes from the reader, REQ-SWR-029 member kinds). Status: all items of the structure reader and structure writer files are `Approved` (set by maldun with `requirement-approve-drafts`, see below); the other slice 5 groups (SYN, STR, LIB, RDR, WRT) are still `Draft` in their files, although their review is logged. Older items (REQ-SRD-001..028, REQ-SWR-001..021) got an "Approved in batch" History line, so the review log shows them as "changed since review"; content is unchanged, not re-marked.

Step 3 (scenarios in `test-spec.md`), done 2026-11-27: **TC-SRD-030..041** (reader; note REQ-SRD-029 is verified by TC-SRD-030, TC-SRD-029 belongs to REQ-SRD-028) and **TC-SWR-024..031** (writer). `trace_check` reports each of them as "no test requirement applies" until TR-SL5 exists.

Still to do for the plan package: (1) Step 3 rest: scenarios for TC-LIB-018..021, TC-RDR-012, TC-WRT-007, TC-TRN-005, and the test requirements TR-SL5 (protected file `test-requirements.md`: stage it for the owner; it must also add the "Applies to:" lines for the new checks and the two missing TR-SL4 groups); (2) an original look-alike example in `examples/`, the Flashlight port in `third_party/omg-ports/flashlight.pyio` (untracked); (3) staged for the owner (protected): contract IF-002 v3 (model elements for actions), extension of TC-REF-004 to the full Flashlight example (REQ-REF-004 is frozen, do not edit it), new protected tests and `stages.yaml` rows, PRT-09 (pilot spike of the def-plus-usage text); (4) red tests, tag `plan-baseline-slice5`, tasks T-24..T-28 in `plan.md` (sketch in the design sheet; T-24 includes the spike of bare `In` and of a port name used in a binding before it has a value, with mypy strict and ruff; if it fails, come back to the owner); (5) deviation D-7 (class plus instance) replaces D-3 when slice 5 is done. Review of the checks (scenarios) and test requirements is a further batch for the owner. The Status lines are for people to set.

**Tool note (requirement-mode):** the batch approval `requirement-approve-drafts` lives only on the branch `feat/approve-drafts` of `~/prog/Lisp/requirement-mode` (worktree `.claude/worktrees/approve-drafts`), not on `main`. It sets Status only; the review log needs `req_review.py mark --group "<node path>:<group>" --by maldun --result approved` afterwards, then `model_sync.py --write` for the mirror. Marking is the owner's sign-off: run it on their word.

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
- Constraints, guards and triggers are functions; a lambda is the one-liner. Logic stays plain Python (`and`, `or`, `not`); `implies(a, b)` and `always(p)` are functions. State machines are classes built with inheritance and decorators (`@on_entry`, `@on_exit`, `@transition`), as designed in prototype rounds 01 to 03; not implemented yet.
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
5. Slice 5 (Flashlight actions), slice 6 (Snake; REQ-SYN-006, REQ-BEH-001..006, REQ-REF-006, OC-4 exist at system level), then plan G-MVP.CORPUS.
6. Commit phase (merge `goal/mvp.core` into `goal/mvp`, then `main`, tag a version); the owner merges. Before a subgoal merge run `goal_check.py --parent-ref`.
7. Known older gaps: `trace_check` errors (TC-BEH, TC-DGN, TC-REF-001..003 missing) pre-exist; the IF-006 contract location check and the system-level REQ-SYN checks are open.

**Lower findings, owner decides**
- Slice 1: F-5 (no check covers real downloads), F-6 (half-unpacked pilot cache counts as complete, no container timeout), F-7 (unspecified behavior: image never rebuilt, `exec` without command exits 0, corpus list handling), F-8, F-9 (no checksums, transcript provenance), F-11 (no contract suite for the fake tools).
- Slice 2: F-7 (defaults not checked against the attribute type), F-8 (reserved-name warning narrow, lost when the model has errors), F-9 (columns are UTF-8 byte offsets), F-10 (50,000 parts take 15 s), F-11 (`-o -` creates a file named `-`, output not atomic).
- System-level syntax requirements REQ-SYN-001, 002, 003, 006, 007, 009, 010 have no check of their own (covered by node-level checks); close with a small amendment.
- Unspecified behavior is logged in `implementation-log.md` ("Unspecified behavior") for wording amendments, for example the writer layout rules and the prose normalization.
- Proposed but not made: a project `CLAUDE.md` and an after-edit formatting hook (agent configuration, owner reviews).

## Next steps I would take

1. The owner steps in open item 2 (D-4 and D-5, TR-SL4 groups, GL4 for CORPUS, pushes, review of the prototype tests).
2. Slice 4 fixes were verified independently (2026-11-25, `verification-report-slice4-fixes.md`); a refresh of slice 3 is optional. Owner: set the Status of the slice 4 requirements.
3. Finish slice 5 planning (section above: remaining scenarios, TR-SL5, example, staged protected files, red tests), then implement T-24..T-28. Later: decide the open questions of the patterns goal (`ideas/patterns-goal-notes.md`) and run its explore phase; slice 6, CORPUS planning.
4. Commit phase: merge into `goal/mvp`, then `main`, tag a version; the owner merges. Checks before it: `.venv/bin/ruff format --check src tests; .venv/bin/ruff check src tests; .venv/bin/mypy src; .venv/bin/python -m pytest -q; .venv/bin/python -m pytest -q -m large`.

Tool notes: `.venv/bin/*` is the only environment (`./dev venv` builds it); agent edits to `test-requirements.md` and other protected files are blocked, so stage them in the scratchpad for the owner. Use the nickname "maldun" for the owner in new documents.

## Pointers

`input/Concept.md`; `specs/snakeoil/top-level-spec.md` (what and why, FR/NFR); `high-level-spec.md` (technology, DR-1..6, dependencies); `goals/*/goal.md`; `prototype/rounds/01..03` (syntax sketches and risk spikes); `research.md`; `review-log.md` (who approved what); skills used: `dev-workflow`, `explore-phase`, `plan-phase`, `decomposition`, `implement-phase`, `verify-phase`.
