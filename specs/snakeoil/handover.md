# Handover: SnakeOIL

Written 2026-11-17 at commit `e65edb7` on branch `goal/mvp.core`. Read this first, then `specs/snakeoil/plan.md` and `implementation-log.md`.

## What the project is

SnakeOIL is a Python dialect for modeling that compiles into SysML v2 textual notation (`.pyio` files in, `.sysml` out). The aim: models precise enough that a coding agent can implement the program from them, and as much formal checking as possible. Concept: `input/Concept.md`. License: LGPL-3.0-or-later (`COPYING.LESSER`, GPL text in `COPYING`). Owner: Stefan Reiterer.

## Where things stand

| Goal | State |
|---|---|
| G-MVP (iteration goal), subgoals G-MVP.CORE and G-MVP.SNAKE | Plan approved, goals agreed 2026-11-16 |
| G-MVP.CORE: structure, requirements, diagnostics | **Slices 1, 2 and 3 implemented**; slices 1 and 2 verified independently with findings (fixed), slice 3 not verified yet |
| G-MVP.SNAKE: states, transitions, guards, the Snake model | Not started (slice 4; needs planning) |
| G-MVP exit criterion: OMG Flashlight example plus six more (training lessons 01 to 05, RequirementDerivationExample) compile | Not started |

What `translate` does today: reads a `.pyio` model (parts, attributes, ports in two forms, unit types, requirement classes with prose and constraints) and writes SysML v2 text that the real OMG pilot implementation accepts. State machines are not translated yet.

Evidence (my own runs at the last commit, not a verification of slice 3): 322 fast tests pass (`./.venv/bin/pytest -q`), 8 stage-3 checks pass (`./.venv/bin/pytest -q -m large`, about 1 minute, needs podman and network), ruff and strict mypy are clean.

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
1. Verify slice 3 independently (fresh context).
2. Rate plausibility of slices 2 and 3 (owner); then `req_plausibility.py --fingerprint --update` is done by the owner because `plausibility.yaml` is protected.
3. Slice 4 (Flashlight structure) is planned (design sheet `slice4-design.md`, requirements, scenarios, red tests staged in the session scratchpad `stage/a10`, `install-a10.sh` for the owner); then slice 5 (Flashlight actions), then slice 6 (Snake: states, transitions, guards, G-MVP.SNAKE). The six further OMG examples are the subgoal G-MVP.CORPUS (agreement pending). Original item 3 text: Plan and build slice 4: state machines, transitions, guards, entry/exit, the Snake model (G-MVP.SNAKE). Requirements REQ-SYN-006, REQ-BEH-001..006, REQ-REF-006, OC-4 exist at system level; node requirements for N-2.3 (behavior-reader) and N-3.3 (behavior-writer) are not written.
4. G-MVP exit criterion: compile the OMG Flashlight example and six more. This needs reading real SysML-heavy examples as models in our language (a hand-written `.pyio` version per example, kept in `third_party/`), and probably more constructs than slices 1 to 3 cover. Plan it as its own slice; REQ-REF-003, REQ-REF-004 are the requirements.
5. Review gates still open: commit phase (merge `goal/mvp.core` into `goal/mvp`, then `main`, tag a version) and later deploy/validate; the owner merges.

**Lower findings, owner decides**
- Slice 1: F-5 (no check covers real downloads), F-6 (half-unpacked pilot cache counts as complete, no container timeout), F-7 (unspecified behavior: image never rebuilt, `exec` without command exits 0, corpus list handling), F-8, F-9 (no checksums, transcript provenance), F-11 (no contract suite for the fake tools).
- Slice 2: F-7 (defaults not checked against the attribute type), F-8 (reserved-name warning narrow, lost when the model has errors), F-9 (columns are UTF-8 byte offsets), F-10 (50,000 parts take 15 s), F-11 (`-o -` creates a file named `-`, output not atomic).
- System-level syntax requirements REQ-SYN-001, 002, 003, 006, 007, 009, 010 have no check of their own (covered by node-level checks); close with a small amendment.
- Unspecified behavior is logged in `implementation-log.md` ("Unspecified behavior") for wording amendments, for example the writer layout rules and the prose normalization.
- Proposed but not made: a project `CLAUDE.md` and an after-edit formatting hook (agent configuration, owner reviews).

## Next steps I would take

1. Start the independent verification of slice 3 in the background; meanwhile ask the owner for the plausibility ratings.
2. Plan slice 4 the same way as slice 3: design questions first (the sketch in `prototype/rounds/01` and `02` shows the class and decorator forms), node requirements for N-2.3 and N-3.3, scenarios, staged tests, owner installs, tag `plan-baseline-slice4`, implement.
3. Then the OMG example corpus slice, then close G-MVP.CORE and G-MVP.SNAKE and run the commit phase.

## Pointers

`input/Concept.md`; `specs/snakeoil/top-level-spec.md` (what and why, FR/NFR); `high-level-spec.md` (technology, DR-1..6, dependencies); `goals/*/goal.md`; `prototype/rounds/01..03` (syntax sketches and risk spikes); `research.md`; `review-log.md` (who approved what); skills used: `dev-workflow`, `explore-phase`, `plan-phase`, `decomposition`, `implement-phase`, `verify-phase`.
