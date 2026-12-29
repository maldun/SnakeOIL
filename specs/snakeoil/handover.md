# Handover: SnakeOIL

## Start here for the Validate of G-REDEFINE (2026-12-29, evening): v0.2.1 is deployed

**Done** (Deploy, Sonnet, commit `76b83cc`):
- `v0.2.1` (`23467d0`) installed from a fresh clone in `/tmp/claude-1000/deploy-redefine/snakeoil-0.2.1`; 18 smoke tests with the real pilot passed; all 21 `.pyoil` files under `examples/` translate and the pilot accepts the results; the overlay example and the README example "Declaring a member again" pass.
- Rollback to `v0.2.0` tested: 18 smoke tests passed.
- Record: `deployment/deployment-record-v0.2.1.md`. FB-04 is `Deployed`; the Deploy row of G-REDEFINE is `done`; `current-state.md` points to the record.

**For maldun.**
1. Read and sign the record (`Decided by:` / `Date:` at its end).
2. Decide: shall a `deploy/preflight.sh` be written later (from `~/.claude/skills/deploy-phase/assets/preflight.sh`)? This run recorded the checks by hand, as earlier goals did.
3. Push `main`.

**Note for later.** The image tag `snakeoil-dev` has no version, so all checkouts share it. The install under `/tmp` does not survive a restart.

**Next:** Validate (Opus, CLAUDE.md): suggested user tests for v0.2.1 and closing the goal.

## Record of the brief for the Deploy of G-REDEFINE (done)

**Where.** The main checkout `/home/maldun/prog/Skills/SnakeOIL`, branch `main`. The worktree and the branch `goal/redefine` are removed (local and remote); everything is on `main`. Deploy runs on Sonnet (CLAUDE.md): `claude --model sonnet` in the main checkout. Skill: `deploy-phase`. First message: "Deploy of G-REDEFINE (skill deploy-phase): read the first section of specs/snakeoil/handover.md."

**State.**
- G-REDEFINE (FB-04, iteration goal) is merged (`e6663dd`), verified with accepted deviations, and released:
  - `v0.2.0` on `e9dc9a5`;
  - `v0.2.1` on `23467d0`, the same code plus the Verified status records (the MIA precedent: CHANGELOG `[0.2.1]`).
  - **Deploy `v0.2.1`.**
- Its requirements and FB-04 are Verified. Known issues KI-01 to KI-04 are in `known-issues.md`. KI-01 gives wrong output with exit code 0, so it belongs in the record.
- `v0.2.1` also holds the Explore and Plan documents of G-BEHAVIOR.EFFECT (specs only, no code). They reached `main` early at `fed4c52`; maldun left them there. They are not part of this deployment.
- A current-state deployment of `e6663dd` exists (`deployment/current-state.md`, written in Commit step 7). It is not a release record.
- Precedent: G-MVP decided that a release is a checkout of the tag, with no artifact and no CI; distribution is G-CONCEPT.DIST. The release notes `release-notes-v0.2.0.md`, section "For deployment", repeat it:
  - target: the development machine (Linux, Python 3.12, podman or docker for the pilot, `bwrap` for the overlay);
  - after a fresh clone: `./dev venv`, `./dev image`, `tools/link_examples.sh`; the pilot and the OMG release are fetched by tag or restored with `tools/pilot_backup.sh restore`;
  - smoke tests: `tests/smoke/` (18 checks, `-m large`);
  - rollback to the previous tag.
- There is no `deploy/` folder and no `deploy/preflight.sh`.

**Deploy, in this order (agent; the target is a personal environment, so the agent may run the steps itself).**
1. **Preflight.** Check the target before installing: Python 3.12, podman and the image `snakeoil-dev`, `bwrap`, disk space, and whether the pilot and the OMG files can be fetched or restored offline. There is no `deploy/preflight.sh` yet. Propose to maldun whether to write one from `~/.claude/skills/deploy-phase/assets/preflight.sh` now (a small task, not protected) or to record the checks by hand as earlier goals did; do what maldun decides.
2. **Install from the tag, side by side.** Make a fresh clone of the tag in a scratch folder, e.g. `git clone --branch v0.2.1 https://github.com/maldun/SnakeOIL.git <scratch>/snakeoil-0.2.1`, not the working checkout. Then run the steps of "For deployment" there. Write down every manual step, and any that the scripts do not cover. Do not build or change anything in the clone.
3. **Smoke tests in the clone:**
   - all of `tests/smoke/` with the real pilot;
   - all `.pyoil` files under `examples/`, the subfolders included (Commit step 7 did only the top level), each translated, and the results that should go through the pilot checked by it;
   - the example of the README section "Declaring a member again", end to end with the pilot.

   A red result means stop and report: no fix inside Deploy.
4. **Rollback.** Check out `v0.2.0` in the same clone (or a second one) and run the smoke tests once, so the path back is known. Record it.
5. **Deployment record.**
   - Write `specs/snakeoil/deployment/deployment-record-v0.2.1.md` from `~/.claude/skills/deploy-phase/assets/deployment-record.md`, with `Kind: release`, the tag, its commit `23467d0` and the date.
   - Content: target and configuration, the exact versions in use (`requirements-dev.lock`, the pilot tag from the pins, the image digest), preflight and smoke results, rollback, and the known issues KI-01 to KI-04.
   - Also: FB-04 delivered, no open deferral of this goal, and that this is no CI run.
   - Sign-off elements as empty `Decided by:` / `Date:` label lines.
6. **Records.**
   - Set FB-04 to `Deployed` with the status tool (`requirement_set_status`). It is not a people gate; check that the tool accepts it.
   - Set the Deploy row of `goals/G-REDEFINE/goal.md` to `done`, with the record. Validate stays open.
   - Add a line to `deployment/current-state.md` that points to the release record. It stays a current-state record.
7. Update this section of the handover with what was done (commits) and what maldun has to do: sign the record, and push. Commit by path, message ending with the Co-Authored-By line. Do not push. Then Validate follows (Opus, CLAUDE.md): suggested user tests for v0.2.1 and closing the goal.

**Careful.**
- maldun has uncommitted and untracked files in the main checkout (`input/Concept.md`, `input/snake_oil_corrected.*`, `specs/mia/`, `staging/poc/` and others): never add, commit or change them.
- No `git stash`, no `git checkout` or `git switch` in the main checkout; checkouts happen only in the scratch clones.
- The G-BEHAVIOR.EFFECT Plan session works in `.claude/worktrees/behavior-effect` at the same time. Look at `git log` before each commit; it does not touch `main` directly, but maldun may merge or fast-forward.
- Scratch clones from earlier sessions may be removed: `/tmp/claude-1000/commit-redefine/clone`, `/tmp/claude-1000/current-redefine.k5POPZ`, `/tmp/claude-1000/verify-redefine-opus`.

## Start here for Plan of G-BEHAVIOR.EFFECT (2026-12-29, later): Explore is complete, Plan runs on Sonnet

**Where.** Worktree `.claude/worktrees/behavior-effect`, branch `goal/behavior.effect` (tip `1e89574` and this handover, never pushed). Start the session inside the worktree: `claude --model sonnet`. First message: "Plan of G-BEHAVIOR.EFFECT (skill plan-phase): read the first section of specs/snakeoil/handover.md and the goal record." No `.venv` and no `third_party` here: link them from the main checkout for the stages and the pilot (`ln -s ../../../.venv .venv; ln -s ../../../third_party third_party`), and remove the links at the end.

**State.**
- Explore is complete:
  - the interview (E-1 to E-22);
  - the goal is Agreed and `tls-addendum-effect.md` is signed and merged (FR-2, R-22, OQ-22, OQ-23);
  - round 09 is closed and validated by maldun;
  - the two "SysML reader" questions of round 09 are answered in `goals/G-BEHAVIOR.EFFECT/goal.md`, section "Reading of the two forms" (`1e89574`).
- Open: maldun marks Explore as done in the phase table of the goal record, and says whether that reading settles the two rows of `prototype/rounds/09/validation.md` (in `.claude/worktrees/prototype-effect`). Plan may start before that; if maldun disagrees with the reading, the call form below is to be checked again.
- No code and no protected file has changed on this branch.

**Read first, in this order.**
1. `goals/G-BEHAVIOR.EFFECT/goal.md`: statement, OC-1 to OC-4, scope, decisions E-1 to E-22, open points EO-1 to EO-6, and the section "Reading of the two forms".
2. `top-level-spec.md`: FR-2 (principle E-18), R-22, OQ-22, OQ-23, and the row of EFFECT in `goals/G-BEHAVIOR/goal.md`.
3. The round 09 report, `prototype/rounds/09/prototype-report.md` in `.claude/worktrees/prototype-effect` (read with `Read`; no git there). The proven forms are in its `try/*.sysml`, with the pilot's answers in `try/pilot-output.txt` and the resolved names in `try/references.txt`.
4. `prototype/effect/README.md` with `close_method.*`, `close_machine.*`: the forms of 2026-12-22.
5. `goals/G-BEHAVIOR.SELF/alarm_clock.pyoil` and `ideas/pomodoro-sketch.pyoil`: the example models.

**SysML forms that Plan builds on (proven by the pilot, meaning read).**
- Start value: `attribute x : Integer default := 0;`. A subclass may redefine it, also over three levels; a third override after the initial one is refused (Q-1). This replaces T-88's `default =` (E-4).
- Fixed choice: `enum def Status :> String { enum OPEN = "active"; ... }`. The pilot also accepts a wrong kind and duplicate values, so the translator checks them (E-14, E-16, E-21).
- A step: `action close { ... }` in the `part def`, and in the machine also `action close` (a usage) with `inout ref part` parameters in the `state def`. An `action def` there cannot assign a machine value (E-1).
- A call: `then perform action <name> references ac.set { in time = go::time; }`. Every argument is qualified with the calling step (`go::`), because a plain `time` finds the called step's own parameter. Calls of one step need distinct names: two unnamed calls give "Duplicate of other owned member name"; how the names are made is for Plan (compare A-58).
  - The pilot accepts wrong parameter names and kinds. Tests must check the resolved names (`tools/Dump.java`, `tools/model_compare.py`), not only acceptance.
  - `perform` is a reference to a performance owned by the called part, ordered inside the caller by the succession (reading in the goal record).
- A declared `action` says neither when nor how often it is performed. Order comes only from successions and `perform`, and triggers only from transitions (EVENT).
- Calculated value: `attribute x : Integer = a + 1;`. The pilot accepts an assignment to it, so E-6 is the translator's check alone.

**Plan, in this order.**
1. EO-5 first: run the translator of this branch on a part with an unmarked function, a method without a mark, and the same in a machine. Write down what happens today: dropped silently, an error, or written. E-19 makes it an error; list the models in `examples/`, `third_party/omg-examples` and the tests that relied on a silent drop.
2. High-level and low-level requirements of EFFECT in EARS form, from E-1 to E-22 and OC-1 to OC-4, grouped: steps, start values, preconditions, calls, fixed choice, getter, allowed forms, kind checks, errors. Every error message names the form and the later goal or the overlay (E-12, E-20).
3. Architecture and behaviour model in SysML together with the requirements (specification text is the source). Node borders: reader and writer modules in `support/`, constants in constants modules (CLAUDE.md, A-54).
4. Test spec with scenarios and separate test requirements; red acceptance tests are written before code. The two examples, "close" of the pomodoro and `ac.set(time)` of the alarm clock, are the end-to-end cases, each with the pilot and with a check of the resolved names.
5. E-4 changes every literal value in the approved expected files (`tests/helpers/golden`, protected) from `default =` to `default :=`. These and every other protected file (`tests/acceptance`, `tests/helpers`, `test-requirements.md`, `decomposition.yaml`, `plausibility.yaml`, `deferred.md`, `stages.yaml`) change only through a staging folder `specs/snakeoil/staging/<name>/` with an install script that maldun runs from the worktree root, given to maldun as one line `! ...`.
6. Task plan with the deploy command early. Batched review with maldun; maldun approves.

**Numbers.** Several lines of work run at once; look again for free numbers right before using one.
- On 2026-12-29: `goal/redefine` uses up to A-99 and T-95, and may take A-100 for its fifth Verify.
- This branch has up to A-97 and T-91 (it was cut from `goal/redefine` at `fd850b6`).
- Proposal: start EFFECT's amendments at A-101 and its tasks at T-96, unless maldun gives a range.
- Requirement IDs: check `requirements.md` and the node files on all three branches (`goal/redefine`, `goal/import.pair`, this one).

**Careful.**
- EFFECT merges only after G-REDEFINE (fifth Verify running on `goal/redefine` on 2026-12-29). The T-88 code (`default =`) on this branch is not yet verified there; Plan describes the change to `default :=` against T-88 as it is, and a later merge of `goal/redefine` may bring fixes. Do not merge `goal/redefine` in during Plan without maldun.
- Out of scope, owned by other goals: `@on`, `@after`, time, transitions that refer to steps (EVENT, EO-2, EO-6); `self` for guards and entry and exit actions (OQ-23, EO-3); lists (LIST); dict, set, tuple, dataclass, helpers (overlay, EO-4); `ensures` (UNSAFE); example runs (REPLAY).
- Approved, Verified and Validated are set by maldun only. Commit by path; messages end with the Co-Authored-By line. No `git stash`, no `git checkout` in the working tree.
- The other worktrees are out of reach of git from a session; give maldun commands as one line `! ...`.

## Start here for G-BEHAVIOR.EFFECT (2026-12-29): round 09 is closed and validated; Plan of EFFECT (Sonnet) is next, its merge waits for G-REDEFINE

**Where.** Worktree `.claude/worktrees/behavior-effect`, branch `goal/behavior.effect` (tip `40654ae`, never pushed). Start the session inside it (`claude --model sonnet`). The prototype worktree `.claude/worktrees/prototype-effect` (branch `prototype/effect`, merge commit `176a8dd`) has round 09 (`aa8322e`) and the goal edit `4c854f4`, not yet `40654ae`; a session cannot run git on the other worktree, so maldun merges between them in a plain terminal.

**State.**
- Round 09 (EO-1) ran, was closed by maldun on 2026-12-28 and validated by maldun on 2026-12-29: checks 1 to 4 of `prototype/rounds/09/validation.md` agree with the report. `goals/G-BEHAVIOR.EFFECT/goal.md` records it (E-1, EO-1, Explore row).
- Results that Plan must use:
  - Q-1: `default :=` works in the general part and in subclasses, also over three levels; a third override after the initial one is refused.
  - Q-2: `enum def Status :> String { enum OPEN = "active"; ... }` is accepted, but so are `status := 42` and duplicate values: the translator checks the kind and the duplicates (E-14, E-16).
  - Q-3: a call is `perform action <name> references ac.set { in time = go::time; }` (`go` = the calling step). The plain `perform ac.set { in time = time; }` is accepted but reads the called step's own parameter, which is wrong. The pilot also accepts wrong parameter names and kinds, so tests check the resolved names, not only acceptance.
  - Q-4 (E-1 changed by maldun): a step in the machine is `action close` (a usage) with `inout ref part` parameters; an `action def` there cannot assign a value of the machine. The Python does not change.
- Not answered by the round, for a SysML reader: is the report's reading of `perform` right (Q-3, ASM-D); does a declared `action` outside any succession say anything about when it is performed.
- Explore is not marked done by the agent; the phase column still says "in progress".

**Next, in this order.**
1. maldun: merge `goal/behavior.effect` into `prototype/effect` again if the signed `validation.md` should sit next to the goal edit (optional), and set the Explore phase as done if wished.
2. Plan of EFFECT (Sonnet, skill plan-phase, from the top-level spec and the goal record). Look first at EO-5: what the translator does today with an unmarked function in a part (E-19). The approved expected files (`tests/helpers/golden`, protected): E-4 changes every literal value once more, through staging.
3. EFFECT cannot merge before G-REDEFINE. Checked on 2026-12-29: `goal/redefine` (6a8c886, 43 commits ahead of `main`; `origin/goal/redefine` is at `fe3bb3b`) is not in `main`; its Verify is still in progress (see the handover of G-REDEFINE below). EFFECT changes its `default =` (T-88) into `default :=`.

**Careful.**
- Several sessions are active (`goal/redefine` Verify, `goal/import.pair`); look for free numbers again before Plan.
- The other worktrees are out of reach of git commands from a session; give maldun the command as one line `! ...` or for a plain terminal.

## Start here for prototype round 09 (2026-12-28): the SysML forms of G-BEHAVIOR.EFFECT, run on Sonnet

**Where.** Worktree `.claude/worktrees/prototype-effect`, branch `prototype/effect`, made from `goal/behavior.effect` at `970ca34`. Start the session inside the worktree (`claude --model sonnet`). Skill: `snakeoil-prototype`, with section 1b of `explore-phase`. Never pushed; maldun pushes.

**The authority is `specs/snakeoil/prototype/rounds/09/run.md`**, signed by maldun on 2026-12-28. Do exactly what it allows, and nothing it forbids. In short: write SysML by hand, give it to the pilot, and record the exact answer for four questions:
- Q-1: `default :=` with a subclass that redefines the value (`:>> x = 100` and `:>> x := 100`), and an `assign` in the general part;
- Q-2: `enum def Status :> String { enum OPEN = "active"; ... }`, with an attribute of that type and an `assign`;
- Q-3: the SysML form of one step calling another (`then perform ac.set { in time = time; }` first);
- Q-4: an `action def` inside a `state def` that changes an attribute of the machine itself.

**Read first, in this order.**
1. `prototype/rounds/09/run.md`: questions, assumptions ASM-A to ASM-D, stop rules.
2. `goals/G-BEHAVIOR.EFFECT/goal.md`, section "Explore": decisions E-1 to E-22 (each question serves one of them) and EO-1.
3. `prototype/effect/README.md` with `close_method.*`, `close_machine.*` and `effect.py`. These are the forms the pilot accepted on 2026-12-22, and a good place to start.
4. `goals/G-BEHAVIOR.SELF/alarm_clock.pyoil`: the source of Q-3 (`ac.set(time)`) and Q-4.

**How to run the pilot.** The worktree has no `.venv`. Link it from the main checkout, and remove the link at the end: `ln -s ../../../.venv .venv`. Then run `.venv/bin/python -m snakeoil.refcheck check FILE.sysml`, or `check --together A.sysml B.sysml` for files that need each other. It uses podman and the image `snakeoil-dev`, without network. Run it on one file per variant, so that every answer belongs to exactly one form.

**What to write (on `prototype/effect`, commit by path).**
- The SysML variants under `prototype/rounds/09/forms/`, one file per variant, with names that tell what they try (`q1-default-initial-redefined.sysml`, ...).
- `prototype/rounds/09/prototype-report.md`, from `~/.claude/skills/explore-phase/assets/prototype-report.md`. Give one row per question:
  - each variant tried, with the pilot's answer word for word;
  - the form proposed for the decision;
  - the reading of SysML v2 it rests on (for Q-1: what `default`, `=` and `:=` mean on a feature value).
  Also write down what was not tried.
- No `validation.md`: maldun fills it with the agent afterwards (validation plan in `run.md`).

**Careful.**
- "Accepted by the pilot" is not "means what we want". In the first prototype the pilot accepted two wrong meanings, a binding `=` for a changing value and an `assert` in the body of an action; both were found only by reading. Say for every form what was read and what was checked.
- A refused form that would change the Python (E-4, E-13) is a finding for maldun, not something to decide (ASM-B, ASM-C). After the variants of ASM-B for Q-1, stop and report.
- No change to `src/`, `tests/acceptance`, `tests/helpers`, `tests/smoke`, `tests/integration`, `stages.yaml`, the top-level spec or the goal's line of work. No `git stash`, no `git checkout` in the working tree.
- Commit messages end with the Co-Authored-By line.

**After the run.** Remove the `.venv` link. Tell maldun which questions were answered and which were refused, with the commit of the report. Validation follows with maldun. The results then go to EO-1 of the goal record on `goal/behavior.effect`, and Plan of EFFECT starts on Sonnet.

## Start here for G-BEHAVIOR.EFFECT (2026-12-28): the goal is Agreed, the addendum is signed and merged; round 09 is authorized and runs next (Sonnet)

**Update (later on 2026-12-28).** maldun agreed the goal (also the row in `goals/G-BEHAVIOR/goal.md`) and signed `tls-addendum-effect.md`. The agent merged it into `top-level-spec.md`. The addendum's R-22 says "Three forms" but lists four; the merged text says "Four". `spec_check` PT1: the prototype decision of round 09 says `proposed` until maldun chooses `accepted` or `declined`. Step 1 below is done. Step 2: round 09 is accepted in the top-level spec and authorized by maldun in `prototype/rounds/09/run.md` (2026-12-28); it runs in `.claude/worktrees/prototype-effect`, branch `prototype/effect`, Sonnet. First message there: "Run prototype round 09 (skill snakeoil-prototype): read specs/snakeoil/prototype/rounds/09/run.md and do exactly what it allows; write prototype/rounds/09/prototype-report.md." `spec_check` PT13 flags the round, as it does round 08 (reuse map of 2026-12-23); maldun accepted that for round 08.

**Where.** Worktree `.claude/worktrees/behavior-effect`, branch `goal/behavior.effect`, from `goal/redefine` at `fd850b6`, never pushed. Start the session inside the worktree. EFFECT merges only after G-REDEFINE: it changes the `default =` of T-88 into `default :=`. The handover of G-REDEFINE below is about the other branch; its Verify report lands on `goal/redefine`.

**State.**
- Explore (Opus): the interview with maldun is done, in six topics; 22 decisions and 6 open points are in `goals/G-BEHAVIOR.EFFECT/goal.md`, section "Explore". The most important ones:
  - a step is a method of the part, or a function in the machine with `self` (the machine) or `@staticmethod`;
  - every literal value is written `default :=`;
  - an `assert` at the start of a step is a precondition that the caller must keep, not a guard;
  - a step may call another `@effect` step, but not in a circle;
  - an `Enum` is written `enum def ... :> String` with its values;
  - the translator checks the kind of every assigned value itself;
  - a step may contain only the forms on a fixed list, and anything else is an error.
- Principle of maldun (E-18): a kind of data with a counterpart in SysML v2 belongs to the core; any other kind goes to the overlay, which turns it into such forms. Drafted into FR-2 by `tls-addendum-effect.md` (Draft), with R-22, OQ-22 and OQ-23.
- OC-4 (fixed choice with values, calculated value as a formula) was added by the agent; it is agreed together with the goal.
- No code, no protected file changed.

**Next, in this order.**
1. maldun: agree the goal (`M-x requirement-agree-goal` on the heading of `goals/G-BEHAVIOR.EFFECT/goal.md`; also the row in the table "Agreement" of `goals/G-BEHAVIOR/goal.md`) and sign `tls-addendum-effect.md` (`M-x requirement-sign`). Then the agent merges the addendum into `top-level-spec.md`.
2. maldun: authorize prototype round 09 (EO-1) in `prototype/rounds/09/run.md`. A Sonnet session tries with the pilot:
   - `default :=` together with `attribute :>> x = 100;` in a subclass;
   - `enum def Status :> String { enum OPEN = "active"; }`;
   - the SysML form of a call between steps;
   - a step in the `state def` that changes a value of the machine.
   It extends `prototype/effect/` and stays throwaway. A refusal by the pilot comes back to maldun, before Plan.
3. Plan of EFFECT (Sonnet, skill plan-phase). Look first:
   - EO-5: what the translator does today with an unmarked function in a part.
   - The approved expected files (`tests/helpers/golden`, protected): E-4 changes every literal value once more, through staging.

**Careful.**
- Several sessions are active (`goal/redefine` Verify, `goal/import.pair`); look for free numbers again before Plan.
- `self` in a step of the machine is new: D-10 (`docs/deviations.md`) becomes a choice for steps. Guards and entry actions stay as they are (OQ-23).
- Out of scope, owned by other goals: `@on`, `@after` and time (EVENT, also EO-2 and gap 5), lists (LIST), unsafe promises (UNSAFE), example runs (REPLAY).

## Start here after the merge of G-REDEFINE (2026-12-29): step 7 done, the version and the statuses are maldun's

**State.** maldun merged `goal/redefine` (`a44958f`) into `main` as `e6663dd` and pushed both. The gate passed on `a44958f` (local runs, no CI). Commit is `done` in `goals/G-REDEFINE/goal.md`; Deploy and Validate are open.

**Done (Sonnet, skill `commit-phase`).**
- Steps 1 to 6 of the section below, before the merge: Verify `done` (`d4f21eb`), `main` merged in (`ed94127`, one conflict in `CHANGELOG.md`), merge request (`10fec44`).
- Step 7, on `main`, in `912d1cd` and the commit that brings this text: the `CHANGELOG.md` summary line; the draft `release-notes-v0.2.0.md`; FB-04 "Resolved by" with the merge commit; the Commit row of the goal; `deployment/current-state.md` for `e6663dd` (18 smoke tests with the real pilot passed; the other stages were not run again); "Last updated" of `prototype/status.md`. Not pushed.
- FB-01 is not resolved by this goal. G-IMPORT.PAIR (T-86) resolved it; A-94 answers finding F-3 of its Verify.

**maldun has to.**
1. Choose the version (proposed: fold into 0.2.0, not yet tagged) and reconcile `docs/release-v0.2.0`; steps and tag command in `release-notes-v0.2.0.md`, "Version" and "Before tagging".
2. Set Verified on REQ-STR-048, 049, 050, REQ-DGN-052, 053, 054, 055, REQ-SRD-138, REQ-SWR-072, REQ-SWR-006, REQ-SWR-043, REQ-SRD-070 (all Approved; the last three changed by this goal), and on FB-04.
3. Push `main`: `! cd /home/maldun/prog/Skills/SnakeOIL && git push origin main`
4. If wanted, remove the worktree and the branch (merged; `.venv` there is a link, and its own ignored copy of the pilot in `third_party/pilot`, 135 MB, goes with it):
   - `! cd /home/maldun/prog/Skills/SnakeOIL && rm .claude/worktrees/redefine/.venv .claude/worktrees/redefine/third_party/third_party && git worktree remove .claude/worktrees/redefine`
   - `! cd /home/maldun/prog/Skills/SnakeOIL && git branch -d goal/redefine && git push origin --delete goal/redefine`

**G-BEHAVIOR.EFFECT** (`.claude/worktrees/behavior-effect`, branch `goal/behavior.effect`) can now merge `main` at `e6663dd`. It was cut at `fd850b6` and does not have `a44958f`; its `goal.md` says Plan is in progress, so merge before the Plan goes further. It changes `default =` of T-88 into `default :=`.

## Start here for the Commit of G-REDEFINE (2026-12-29, later): Verify ends with accepted deviations, Commit into `main` is next

**Where.** Worktree `.claude/worktrees/redefine`, branch `goal/redefine` (tip `61d5136` plus this handover; `origin` has `e513b87`, maldun pushes). Start the session inside the worktree; Commit is mechanical, so a Sonnet session is enough (`claude --model sonnet`). Skill: `commit-phase`. First message: "Commit of G-REDEFINE (skill commit-phase): read the first section of specs/snakeoil/handover.md." No `.venv` and no `third_party` here: work in a clean clone with both linked from the main checkout and listed in the clone's `.git/info/exclude` (otherwise the runs count as dirty and the merge gate ignores them).

**State.**
- G-REDEFINE is an iteration goal (FB-04, `goals/G-REDEFINE/goal.md`: Kind iteration, Parent –, supervised), so it **merges into `main`** and gets a version.
- Verify: six runs in `verification-report-g-redefine.md`.
  - The fifth run (Sonnet) proposed verified.
  - The sixth run (`6852449`, an independent Opus check) proposed not verified yet because of F-17. maldun chose to accept F-17, F-18 and F-19 as known issues. They are recorded in `known-issues.md` as KI-01 to KI-03 (`b017c9e`, `61d5136`); each entry is signed only when it is fixed, in a later goal of its own.
  - F-16 has a unit test (`9726be5`), not verified independently.
- The intended verdict is **verified with accepted deviations**. It counts only when maldun signs the "Approved by:" line of the sixth run.
- `main` (`1119f6c`) is 39 commits ahead of the merge base: G-CONNECT.VALUE, G-IMPORT.PAIR and G-BEHAVIOR.DEMAND merged and closed, the README, idea notes, the OMG example ports moved from `examples/omg` to `omg-examples`, and `CHANGELOG.md` under "Unreleased". `goal/redefine` is 58 commits ahead of `main`. Everything of `goal/connect.value` is already in both.
- A trial merge of `main` into `61d5136` (in a throwaway clone, 2026-12-29) conflicts **only in `CHANGELOG.md`**. Both sides added under the same heading. `main` has "Unreleased" with sections per goal (DEMAND, CONNECT.VALUE, ...); this branch has "0.1.0 – not released yet" with one "Added" list that also holds G-IMPORT.PAIR lines. Resolve by putting this goal's lines into `main`'s layout as a section "Added: a member declared again (G-REDEFINE)" and dropping lines that `main` already has (the G-IMPORT.PAIR ones). No conflict in code, tests or specs.
- A draft of 0.2.0 exists on the branch `docs/release-v0.2.0` (`87b92d3`, worktree `/home/maldun/prog/Skills/SnakeOIL-release`), not in `main`. Whether G-REDEFINE goes into 0.2.0 or into the version after it is maldun's choice (see step 7).

**Before the Commit session.**
1. Done: maldun approved all six runs and decided the verdict "verified with accepted deviations" (`2398a2b`, `9e1d46f`).
2. Done: records F-6, F-9 and F-12.
   - `8a648eb`: FB links in the requirements, FB-04 Implemented, A-92 and A-97 records, `staging/redefine-t89`, prototype status rows, review-log rows, Given/When/Then comments in two unit test files.
   - `d7a70e7`: prototype waivers for the nine new requirements, decided by maldun.
   - `a89b1e7`: the A-97 record, signed by maldun.
   - The node-tree gaps of `decomp_check` (9 errors) are KI-04 in `known-issues.md`.
3. `unlink third_party/third_party` in this worktree (a stray link; agents may not remove it).

**Commit, in this order (agent).**
1. Set Verify to `done` in the phase table of `goals/G-REDEFINE/goal.md`, with the report and its six runs, the verdict decided by maldun (`9e1d46f`), and KI-01 to KI-04. The row still describes the first run.
2. Bring the branch up to date: merge `main` into `goal/redefine` (the branch is pushed, so merge, do not rebase). Resolve `CHANGELOG.md` as above and note the resolution for the merge request. Any other conflict: stop and ask.
3. Re-run all stages in a clean clone of the merge result (`run_stages.py --stages stages.yaml --keep-going`). Stage 4 runs again in whole, because `main` moved the OMG example ports (`examples/omg` to `omg-examples`) and `test_connect_omg` uses them. Times: stages 0 and 1 about a minute, stage 4 about 13 to 17 minutes. It is a local run, not CI; say so. Red: stop and report, no repair inside Commit.
4. History: the branch is pushed, and its task commits (T-88 to T-95) are mixed with plan, verify, staging and handover commits. Do **not** rewrite it on your own. Propose to maldun either to keep it as it is (merge commit) or to squash; maldun decides. If it is rewritten, prove with `git range-diff` that only the conflict resolution differs.
5. Draft `specs/snakeoil/merge-request-g-redefine.md` from `~/.claude/skills/commit-phase/assets/merge-request.md`, in the layout of the earlier `merge-request-g-*.md`.
   - Contents: goal, target `main`, links (TLS, goal record, plan, `verification-report-g-redefine.md`, `implementation-log.md`).
   - What changes: `:>>` for a member declared again, `default =` (T-88), `redefines(Class.member)` rules.
   - Requirements implemented, and amendments A-92 and A-94 to A-99 with decisions and dates.
   - Feedback resolved: FB-04; FB-01 as part of A-94.
   - Known issues: KI-01 to KI-04 (`known-issues.md`).
   - The CHANGELOG resolution, and the stage results with "local, no CI".
6. Run `dev-workflow/scripts/merge_gate.py` (with `--allow-local`, as for G-IMPORT.PAIR) and report what it says. Do not merge: maldun merges and pushes.
7. After maldun's merge, following `commit-phase` step 5:
   - Propose the version: minor, since a member declared again is a feature, and models that were accepted before may need a new name. Say how it relates to the 0.2.0 draft on `docs/release-v0.2.0`; maldun tags.
   - Draft the CHANGELOG and release notes, including the known issues.
   - Status updates: requirements Implemented to Verified, FB-04 to Verified, goal record Commit `done` with the merge commit. Only those statuses that agents may write; Approved, Verified and Validated in signed fields are set by maldun.
   - Refresh the current-state deployment of `main`.
   - Offer to remove the worktree and the branch.

**Careful.**
- **G-BEHAVIOR.EFFECT waits for this merge.** It is in `.claude/worktrees/behavior-effect` (branch `goal/behavior.effect`, cut from `goal/redefine` at `fd850b6`), with Plan next on Sonnet. It changes T-88's `default =` into `default :=`. After this merge, EFFECT merges `main` (or `goal/redefine`) in; tell that session which commit.
- Other sessions may be active on this branch; check `git log` before every commit. Commit by path, messages end with the Co-Authored-By line. No `git stash`, no `git checkout` in the working tree.
- Scratch from earlier sessions: `/tmp/claude-1000/verify-redefine-opus` (sixth run: clone, mutants, models, scripts) and `/tmp/claude-1000/trial-merge` (trial merge, aborted); both may be removed.

## Start here for G-REDEFINE (2026-12-29): fifth Verify done, proposal verified (F-13, F-14 fixed); the verdict is maldun's

**Where.** Worktree `.claude/worktrees/redefine`, branch `goal/redefine`, pushed to `origin` up to `e513b87` (2026-12-29; maldun pushes). Start the session inside the worktree. No `.venv` and no `third_party` here: link them from the main checkout for the stages (`ln -s ../../../.venv .venv; ln -s ../../../third_party third_party`) and remove the links afterwards.

**State.**
- A-92 is signed and installed (`171b346`), with the test fix `c29a86a` (TC-STR-050 allows the `wrote` lines).
- T-88 is committed (`f5cd574`): a plain value is written `default =`. Stage 0 and 1 pass except `accept`, with exactly 13 red tests of T-89 and T-90. The pilot stages ran on the same code in a throwaway copy, not in this worktree: only TC-STR-048 to 050 fail (T-89).
- A-94 (F-3 of the Verify of G-IMPORT.PAIR: `redefines` may name a class that inherits the member) is signed and installed (`db1c354`); T-91 built it.
- G-IMPORT.PAIR is closed (accepted by maldun) and merged into `goal/connect.value` (`e2ca677` when this was written). REQ-IMP-018 and 019, which T-89 waited for, are there.

**Next, in this order.**
1. Done: `goal/connect.value` (`e2ca677`) is merged in (`fe3bb3b`).
2. Done: T-89. Entry in `implementation-log.md`; its three questions are decided by maldun.
3. Done: T-90 (`6a3ac38`). Entry in `implementation-log.md`; its two questions are decided by maldun. No test is red.
4. Done: T-91. Entry in `implementation-log.md`. All stages pass, stage 4 included (local run, not CI).
5. Done: first Verify, `verification-report-g-redefine.md`: **not verified yet**. F-1 (major): a name declared again below a class that renamed it gives a text the pilot rejects.
6. Done: maldun signed A-96 (`amendment-a96-old-name-below-another-name.md`); TC-SWR-092 and TC-STR-051 are installed (`d672b65`).
7. Done: T-92. F-1 and F-2 by A-96, F-3 (contract file IF-002 v14), F-4 (skill `read-pyoil`), F-5 (three unit tests). Entry in `implementation-log.md`. Stages 0 and 1 pass, TC-STR-051 with the pilot passes; stage 4 as a whole was not run. F-6 (records) is still maldun's.
8. Done: second Verify (`617b03f`, section "Second run" of `verification-report-g-redefine.md`): **not verified yet**. F-1 to F-5 are fixed except F-7 (major, not a regression): `y: F = redefines(Car.engine)` below `Sport`, where `Sport` renamed `engine`, still gives `redefines engine` and the pilot rejects it. F-8 (three gaps in the tests), F-9 (records).
9. Done: maldun signed A-97 (`amendment-a97-mark-above-the-renaming-class.md`, `6c378e4`) with `M-x requirement-sign`.
10. Done (Sonnet): A-97 staged and installed (`9333a5b`, correction `9a6d763` from `staging/a97b`); T-93 built (`776c9d9` and the pyright fix). Entry in `implementation-log.md`. All stages pass in a clean clone, stage 4 whole. Note for Verify: the third model of TC-SWR-093 is an addition to A-97 (see the entry).
11. Done: third Verify (`cefdcd2`): not verified yet. F-7 and F-8 fixed; F-10 (major, regression of A-97: an unrelated class with the same member name makes the plain name the wrong member), F-11, F-12.
12. Done (Sonnet): A-98 drafted, signed by maldun and installed (`6174742`); T-94 built (`cba3db3`, `d6af08e`). Entry in `implementation-log.md`.
13. Done: `staging/a98b` installed (`af8a590`).
14. Done: the fourth Verify (`3b4fb2e`): not verified yet. F-10 and F-11 fixed; F-13 (a class that renamed one of two `engine`), F-14 (a member hides the class in `Car::engine`), F-15 (formatting, fixed by `af8a590`).
15. Done (Sonnet): A-99 drafted, F-14 way B chosen by maldun (the name from the root, `$::`), signed and installed (`4e782ef`); T-95 built (`8f59bb7`). Entry in `implementation-log.md`. All stages pass in a clean clone, stage 4 whole (local, no CI).
16. Done (Sonnet 5.5, a fresh session; the plan said Opus): the fifth Verify of F-13 and F-14, section "Fifth run: 6a8c886 (T-95, A-99)" of `verification-report-g-redefine.md` (`6852449`). Proposal: **verified**. All 15 stages pass in a clean clone (local, no CI); the 71 `.pyoil` files give the same output as `3b4fb2e`; about 25 own models through the translator and the pilot are right; protected files equal `staging/a99`; 10 planted faults, 7 caught, 1 equivalent, 1 not caught (F-16). Not checked: `trace_check`, `goal_check`, `model_sync` and the other document checks, the A-35 mutant sets, two-file models through the pilot as a whole.
16a. Done: F-16 (low, no test for the class of a mark written with a package) closed by a unit test (`9726be5`); a second session has not verified it. Notes without a finding: `_hands_down` compares the renamed classes by name; the order of two marks in a body can be reversed and is not tested (the log says it cannot be written, which holds only for the order of classes).
17. Left by maldun (not agent work): the verdict on the fifth run; F-6, F-9 and F-12 records; whether F-16 as closed is enough or A-100 is wanted. Nobody has set Approved, Verified or Validated for G-REDEFINE; only maldun does.
18. Housekeeping: in this worktree `.venv` is a temporary link (untracked) and `third_party/third_party` is a stray link made by mistake (ignored by git; the agent was not allowed to remove it, please `unlink` it). Scratch clones and models are in `/tmp/claude-1000/s/284796121468/scratchpad` (`clone95` is the clean clone of `8f59bb7`, `ov*`, `mut`, `p` hold probe files); they may be cleared. Facts worth keeping: the pilot accepts `$::m::Car::engine` and `$::cars::Car::engine` where `Car::engine` and `m::Car::engine` fail; `test_connect_omg` fails in this worktree only because `third_party` lacks the OMG example files.
19. Other lines of work: G-BEHAVIOR.EFFECT is in `.claude/worktrees/behavior-effect` (branch `goal/behavior.effect`, from `goal/redefine` @ `fd850b6`, Explore in a separate Opus session; EFFECT cannot merge before G-REDEFINE). A peer note on the prototype round 09 (`default :=` against `default =`, and `in time = time` binding to itself) is in `.claude/worktrees/prototype-effect/specs/snakeoil/prototype/rounds/09/prototype-report.md`; not read by me and not validated by maldun.

**Open.**
- A-95 (the exception in REQ-SWR-043) is signed and installed; no code.
- Plan and Implement are done; the goal is Agreed and its items are Approved (`7de6f9e`).
- The three questions of T-89 are decided (`implementation-log.md`); the third is FB-09, not part of this goal.
- Feedback FB-02 to FB-09 is triaged (maldun, 2026-12-28). Order of the open ones: FB-08, FB-02, then FB-03 with FB-09; FB-07 under G-IMPORT.

## Start here for G-IMPORT.PAIR (2026-12-28): the goal is closed

**Where.** Worktree `.claude/worktrees/import-pair`, branch `goal/import.pair`. The code is in the parent `goal/connect.value` since `6b1ec35`, pushed. The newer commits (documents and three unit tests, no code) still have to be merged there.

**State.**
- All seven phases are recorded in `goals/G-IMPORT.PAIR/goal.md`. Verify: `verification-report-g-import-pair-2.md`, "verified with accepted deviations", signed by maldun; it accepts F-8 without an independent check.
- The merge gate passed on `6b1ec35` with local runs (`--allow-local`), no CI.
- Closed is not validated: VAL-006 is open. The suggested user tests are in `goals/G-IMPORT.PAIR/validation-tests.md`. A failed one becomes a feedback item and a new goal.

**Next.**
1. maldun: gate, merge into `goal/connect.value` and push of the newer commits.
2. The FB-04 session (`goal/redefine`, goal G-REDEFINE, T-89) merges `goal/connect.value` into its branch: REQ-IMP-018 and 019, which it waited for, are there now. It takes F-3 (A-94). A trial merge of `6b1ec35` with `886b322` conflicts in seven spec documents (`requirements.md`, `plan.md`, `test-spec.md`, `test-requirements.md`, `binding-map.md`, `implementation-log.md`, `specification.sysml`; the last one is generated), not in code or tests.
3. The next goal of G-IMPORT is maldun's choice (G-IMPORT.HIDING: `import *` and `as`; G-IMPORT.PACKAGES: dotted and relative imports).
4. When maldun likes: the user tests.

**Open, for the agent.** F-5 (faults that no test finds; three of the seven have a test now, with F-4), F-6 (three messages), the rest of F-7 (`review-log.md` and `prototype-tests.yaml` have no row for REQ-IMP-026 and TC-IMP-028, `review-log.md` none for the new texts of REQ-IMP-013 and 017; 26 errors of `decomp_check.py`; "not yet confirmed" in the rationales of REQ-IMP-006 and 012; "Status: proposed" in the signed A-90, A-91 and A-93). Details in the two reports.

**Known and accepted.** 2 errors GL5 of `goal_check` for REQ-IMP-014 (open, shared). A warning GL11 (large scope). `trace_check`: 6 old errors of the overlay.

**How to run the checks.**
- The worktree has no `.venv` and no `third_party`. Work in a clean clone and link both from the main checkout `/home/maldun/prog/Skills/SnakeOIL`; the pilot needs podman and the image `snakeoil-dev`. Put both links into `.git/info/exclude` of the clone, or the runs count as dirty and the merge gate ignores them. Without `third_party`, TC-CON-025 fails.
- `pyproject.toml` sets `pythonpath`, so `PYTHONPATH` does not switch pytest to other code: to see a test red on old code, replace `src` in a clone.
- Times: stages 0 and 1 about a minute; stage 4 about 17 minutes in one run, 6.5 with its four steps side by side (one clone each), 5 to 7 in eight parts; the SysML parse 7 minutes or more.

**Rules.** Verified is set by maldun only. Protected files are changed only through a staged install script that maldun runs. An agent whose session starts in the main checkout cannot edit this worktree (it lies below `.claude/`): it hands over patches for `git am`. Commit by path; maldun pushes.

**Decided by maldun (2026-12-28).** The goal is accepted; FB-01 is Verified. F-4 (behaviour without a requirement) is moved: `private` definitions to G-IMPORT.HIDING, the two refused outputs to G-IMPORT.PACKAGES (a note in each goal record); three unit tests protect them until then. The hint to rename `my-engine.pyoil` gets no requirement. F-3: `redefines(Sport.engine)` is accepted if `Sport` inherits `engine`. Built with FB-04 on `goal/redefine` (A-94 is drafted there), not on this branch.

**Decided by maldun (2026-12-27).**
- FR-23 (names through a module) belongs to G-OVERLAY.PLAIN; `import engine as e` works today and stays.
- `import *` and `from m import X as Y` come with G-IMPORT.HIDING, dotted and relative imports with G-IMPORT.PACKAGES. Until then: an error "not supported yet" (REQ-IMP-014).
- `import os` stays a warning until G-OVERLAY.PLAIN; `import os.path` is an error that points to the overlay (A-91).

## Start here (2026-12-27): FB-04, a member declared again

**Started since:** worktree `.claude/worktrees/redefine`, branch `goal/redefine`; its own records are newer than this section.

**What it is.** `feedback/FB-04.md`: a subclass declares an attribute, a part or a port of its general class again. Python replaces the old one; the SysML text holds a second member with the same name, and the pilot warns "Duplicate of inherited member name". Route and priority are maldun's; status of the item is `New`.

**Start.** A new goal, so a worktree and branch of its own, from `goal/connect.value` (it holds the code of `goal/connect` at `686eda5` and the newest records):

```bash
cd /home/maldun/prog/Skills/SnakeOIL
git worktree add .claude/worktrees/redefine -b goal/redefine goal/connect.value
cd .claude/worktrees/redefine && claude --model sonnet
```

First message: "Plan FB-04, a member declared again (skill plan-phase); read specs/snakeoil/handover.md first." Start the session inside the worktree; from the project root the deny rules block its files. The goal's code and name (`goal/redefine` is a proposal) are maldun's.

**Known, tried with the pilot (in FB-04).**
- `port :>> p : ~P;`, `port p : ~P :>> p;`, `attribute :>> mass : Real = 2.0;` and `part :>> e : F;` are accepted without warnings.
- A base value written with `=` cannot be redefined ("Cannot override a binding feature value"). With `attribute x : Integer default = 312;` in the general class, `attribute :>> x = 100;` is accepted. So there are two halves: `:>>` in the subclass and `default =` in the general class.
- The requirement writer already does both for the values of a requirement (REQ-RQT-008, `writer/requirements.py`).
- `redefines(Class.member)` marks are written today by `writer/structure.py`, `part_usage` (REQ-LIB-027).

**Where to build on.** `support/inheritance.py` (`Hierarchy`, A-87) says which member Python finds, over several general classes and files; `FileImports.general_parts` and `member_parts` hold what an imported file means.

**Questions for the plan (maldun decides).**
1. Is every literal value of a part's attribute written `default =`, or only one that some class of the model declares again? The first changes the text of many existing models and golden files; the second cannot see a subclass in another file.
2. A value that is a formula (`Expression`) or a bound end (`= motor.speed`) is declared again: allowed, and how is the base written?
3. A member declared again with another kind (attribute, then port) or a type that does not fit: error or warning?
4. A name inherited from two unrelated classes and declared again (no warning today, A-87): redefine both?
5. A relation with the same name in the subclass (`assert_constraint` named alike): redefinition, or a second constraint as today?
6. Together with FB-02 (attribute definitions that derive from one another), as FB-04 proposes, or alone?

**Careful.**
- Approved expected files (`tests/helpers/golden`, protected) will change if `default =` is written; look at them before the plan.
- Free numbers on 2026-12-27, over all local branches: A-92, REQ-SYN-079, REQ-STR-048, REQ-SRD-138, REQ-SWR-072, REQ-DGN-052, T-88. Other sessions are active (`goal/import.pair`, `goal/verification-marks`), so look again.
- `goal/verification-marks` and `goal/import.pair` may touch `reader/structure.py` too.
- **G-IMPORT.PAIR** (from its handover): FB-04 concerns redefined members too, so it is not to be built at the same time as REQ-IMP-018 and 019. Ask maldun where that goal stands before Implement; planning can go on beside it.
- Only maldun pushes and approves; give the commands.

**Not part of FB-04, open for maldun:** the stray `h * ` in the title of A-89; a row in "Joint amendments" of `goals/G-MVP/goal.md` for REQ-SRD-080; `Accepted by` of G-CONNECT.VALUE; an independent check of F-35 to F-38 and of F-28, F-29, F-34.

## Start here (2026-12-27, late): variant 3 is verified and merged

Worktree `.claude/worktrees/connect`, branch `goal/connect.value`.

**After the signature.** F-28, F-29 and the message of F-34 are fixed (maldun's order), gated on `686eda5`, pushed and merged into `goal/connect`; not verified independently, as F-35 to F-38.

**State.** Variant 3 is verified ("verified with accepted deviations", report 5, signed by maldun), gated on `59de9b9`, pushed and merged into `goal/connect`. F-35 to F-38 were fixed after report 5 without an independent check. Accepted: F-28, F-29, F-34.

**Next:**
1. maldun: the stray `h * ` in the title of A-89; a row in "Joint amendments" of `goals/G-MVP/goal.md` for REQ-SRD-080.
2. G-CONNECT.VALUE: Deploy and Validate are open (VAL-005 postponed by maldun); `Accepted by` is maldun's.
3. Then G-CONNECT.LINK (Plan), or another goal.

## Start here (2026-12-27, night): the findings of Verify 4 are fixed, short Verify next

Worktree `.claude/worktrees/connect`, branch `goal/connect.value`.

**State.** Verify 4 (`verification-report-g-connect-value-4.md`) proposed "not verified". Fixed since: F-25, F-26, F-33 (without amendment) and F-27, F-30 to F-32 (A-89, approved and implemented). Left: F-28, F-29, F-34 (minor).

**Next:**
1. maldun: merge gate for the newest commit, push, merge into `goal/connect` (maldun alone pushes).
2. A short second Verify of these fixes by a fresh session (Opus); the verdict on report 4 is maldun's.
3. maldun's open: F-28, F-29, F-34; FB-04; the relax checkpoint.

## Start here (2026-12-27, evening): variant 3 is merged, Verify next

Worktree `.claude/worktrees/connect`, branch `goal/connect.value`.

**State.** A-88 (relations and formulas) is planned, approved and implemented (entry "T-76 to T-81" in `implementation-log.md`). `goal/connect` holds A-87 and the tests of F-16 and F-17.

Gate passed on `76cc59a` with maldun's approval; pushed and merged into `goal/connect` (2026-12-27).

**Next:**
1. Verify of variant 3 by a fresh session (Opus, skill `verify-phase`), started in this worktree.
2. maldun's open: three gaps without a requirement (arithmetic with a text, a relation that is never true, formulas that name each other); FB-04; the relax checkpoint.

## Start here (2026-12-27, later): A-87 is merged, tests of F-16 and F-17 follow

Worktree `.claude/worktrees/connect`, branch `goal/connect.value`, not pushed.

**State.** A-87 is implemented (`d17ba1c`), passed the gate on `d59a83a` with maldun's approval, is pushed and merged into `goal/connect` (2026-12-27). maldun accepted the two choices of the warning (chat). No review by a fresh reader. The tests for F-16 and F-17 (`7bba45c`) are merged into `goal/connect.value` after that.

**Next:**
1. maldun: merge gate for the merge of the tests, push, merge into `goal/connect`.
2. The worktree `.claude/worktrees/connect-test-gaps` and its branch can be removed then.
3. Decide what comes first: FB-04 or variant 3 (see the section below).
4. Possible in parallel: prototype round 08 of G-CHECK.NEWTON (start command in the handover on `goal/check.newton`).

## Start here (2026-12-27): write the code of A-87 (Phase 3, Sonnet)

Worktree `.claude/worktrees/connect`, branch `goal/connect.value`. Start the session inside the worktree, on Sonnet (`/model`). `goal/connect` is at `1f9c594`; `goal/connect.value` is ahead of it and gets merged when A-87 is done.

**State.** A-87 (`amendment-a87-inherited-members.md`) is signed and installed (`5e773b4`). REQ-SYN-075 and REQ-DGN-045 and the test code are approved, the prototype test is waived, the guard sentence of TC-SYN-075 is corrected. **No code is written yet.** Exactly three tests are red and must turn green: `test_tc_syn_075_...` and `test_tc_dgn_045_...` in `tests/acceptance/translate/test_inherited_members.py`, `test_tc_con_030_...` in `test_connect_problems.py`. The other tests without the pilot pass (950 unit, 1031 acceptance and integration).

**Next, in this order:**
1. **Code of A-87**, unit tests first (list below), then `README.md`, `CHANGELOG.md` and an entry in `implementation-log.md`.
   - The order of the classes is in `reader/connections.py` (`EndResolver.stand_in`, `ordered_features`, from the fix of F-19). It moves to `support/`, so that requirements and states can use it (node borders).
   - `support/expressions.py`, `member_of` and `path`: also inherited members. `path` finds the class of a part by its name today; for an inherited part it must be the class that the file of the general class means.
   - `feature_of` in `reader/connections.py`: the first member with the name decides, whatever its kind. This replaces the decision of F-19 that a name hides only the same name in the general classes of its own class.
   - The warning of REQ-DGN-045 in `reader/structure.py`.
2. All stages in a fresh clone, review, then merge gate and push by maldun.
3. Decide what comes first: FB-04 (below) or variant 3 (`assert_constraint`, formulas; Plan, Sonnet, fresh session).

**Unit tests needed for A-87.** These rows of the rule table have no scenario:
- the two diamonds (one or both middle classes declare the name again), and no second warning at a derived class
- `bind` and a declared value with an inherited member of the wrong kind
- a path through an inherited part whose class comes from another file
- `connect` with `class A(K, L)` gives the error and also the new warning; the test of TC-CON-030 allows both

**User interfaces (new direction of maldun, 2026-12-27).** Read `ideas/user-interface-notes.md`. Other tools build the interface, pyoil describes it with its look; limits are inequalities, within which coding agents may move. Examples: `ideas/button.pyoil` (translates today), `ideas/button_wished.pyoil` (the form maldun wants; runs in Python, does not translate). Order proposed by the agent, not decided: FB-04 with `default =`, a requirement as a method of a part (core), then `__init__` and `Button(lower_x=100)` in the overlay with the common base class `PyOILObject` (idea of maldun; tried in a throwaway copy, nothing breaks). Gaps: requirements cannot be imported (G-IMPORT), FB-07, FB-08.

**maldun's, open, no hurry:** priority and route of `feedback/FB-01.md` to `FB-04.md`, `FB-07.md` and `FB-08.md`; the relax checkpoint; `Accepted by` of G-BEHAVIOR.DEMAND and the Agreement table of G-BEHAVIOR; VAL-005 is postponed, do not press for it.

**Practical.**
- The worktree has no `.venv`: use `../../../.venv/bin` with `PYTHONPATH=src`.
- `emacsclient` reaches the Emacs that runs the server, which may not be the one of the session. The tool `requirement_open` reaches the right one, but only for files below `specs/`.
- `OUT.sysml` and `ideas/my_drive.pyoil` are maldun's own files and not committed; leave them.

## Start here (2026-12-26, earlier): G-CONNECT.VALUE with A-86, merged with G-BEHAVIOR.DEMAND

This file holds the handovers of both lines (G-CONNECT and G-BEHAVIOR); the sections below are older, and each belongs to one of them (the name of the goal is in the heading or the branch).

**State.** Branch `goal/connect.value`, worktree `.claude/worktrees/connect`. A-86 is implemented (`7b9c333`): `connect` checks port definitions (warning) and directions (error). `goal/behavior.demand` (`6d986ff`, verified and closed) is merged into this line. Variants 1, 2 and the ports of G-CONNECT.VALUE were verified before (second report). A-86 and this merge had an independent Verify (`verification-report-g-connect-value-3.md`): "verified with accepted deviations" signed by maldun on 2026-12-26. F-19, F-23 and F-24 are done since; F-22 is part of A-87.

**How the merge was resolved.** Both sides are kept, section by section. The merge commit mixed the two plans in `plan.md` and hid one binding map from `binding_check.py`; both were repaired after the third Verify (F-20, F-21). The group numbers of the connecting requirements moved behind those of the demands. `binding-map.md` has the rows of both maps in one table, then the two signed documents. `_unseen` and `_lost` in `overlay/run.py` were combined by hand. The mirrors are generated again.

**Next:** see the section above.

## Start here (2026-12-26, earlier): G-CONNECT.VALUE without variant 3 is verified and merged into goal/connect

Worktree `.claude/worktrees/connect`, branch `goal/connect.value`. Second report: `verification-report-g-connect-value-2.md`, "verified with accepted deviations" for variants 1, 2 and the ports; verdict approved by maldun (2026-12-26). maldun accepted its deviations "for now": they are still to be fixed.

**Merged:** by maldun into `goal/connect`, fast-forward to `04fe3d3`, both branches pushed. The gate passed with local runs on a clean clone (`--allow-local`, no CI). The goal stays open: variant 3 and formulas (Plan after G-BEHAVIOR.DEMAND is merged), VAL-005 and the relax checkpoint.

**VAL-005 is postponed** (maldun, 2026-12-26): first more examples, seen and written; maldun says when. Do not press for it. A first example to learn from is `ideas/release_line.pyoil`, written by the agent, so it does not count for VAL-005.

**Open question for the relax checkpoint (agent):** `connect` gives no message for unrelated port definitions or two outputs, `bind` does; the pilot accepts both. No requirement asks for a check.

**Next:** the merge with G-BEHAVIOR.DEMAND, before variant 3 is planned. Both lines change the same places: a trial merge on 2026-12-26 had conflicts, among them `test-spec.md`, `test-requirements.md` and `overlay/run.py`.

**Backlog:** F-8, F-9, F-11, F-12, F-14 to F-17 of the second report; `feedback/FB-01.md` (parts of the same name from two files, for G-IMPORT).

## Start here (2026-12-26, earlier): G-CONNECT.VALUE, faults of Verify fixed, short Verify next

Worktree `.claude/worktrees/connect`, branch `goal/connect.value`, not pushed. Report: `verification-report-g-connect-value.md` (unchanged). A-84 is installed.

**Fixed (Sonnet):** F-1 with A-84 (`4419f8c`, `c77ef51`), F-4 (`dc06fec`), F-5 (`fa88dca`), F-2 (`2346578`), F-7 (`649e82a`), F-10 (`705a603`, `2d991ce`). Details, decisions no requirement states and what is not covered: last entry of `implementation-log.md`.

**Next:** a short Verify (Opus, fresh session): these commits and all stages. VAL-005 and the relax checkpoint stay open; variant 3 is not planned yet. F-8, F-9 and F-11 are not touched.

## Start here (2026-12-26, earlier): G-CONNECT.VALUE is implemented, Verify next

Worktree `.claude/worktrees/connect`, branch `goal/connect.value`, not pushed. T-71 is done: `examples/irrigation.pyoil`, documents, all stages pass locally (entry T-71 in `implementation-log.md`).

**Next: Verify of G-CONNECT.VALUE** (skill `verify-phase`, Opus, fresh session). It takes the open points in "For Verify" of the section below. Before stage 4: `ln -s ../../../../third_party/omg-ports third_party/omg-ports`. maldun's open part in the section below is unchanged.

## Start here (2026-12-26, latest): G-CONNECT.VALUE, T-64 to T-70 done, T-71 next

Read this section; the ones below are the history of each task.

**Where.** Worktree `.claude/worktrees/connect`, branch `goal/connect.value`, not pushed. The worktree has no `.venv`: use the main checkout's (`../../../.venv`, a temporary link for stage runs) with `PYTHONPATH=src`.

**Next: T-71** (example model, documents, all stages; `plan.md`, last section; skill `implement-phase`, Sonnet). Then Verify of G-CONNECT.VALUE (Opus, fresh session).

**State.** All TC-CON checks are reported green. Last full run (T-70, not re-run since): 1528 passed, 52 skipped (ported OMG examples not fetched here), 1 failed only because of a scratch file that maldun has removed since. These are the sessions' own runs; only T-66 had a separate review.

**maldun's part, open.**
- Slice 1 was to be followed by a model of maldun's own and the relax checkpoint. A starter is in `ideas/my_drive.pyoil` (untracked, maldun's; so is `OUT.sysml` in the root); no additions to it were seen. No decision of a relax checkpoint is recorded.
- Proposed for it, not decided: REQ-LIB-042 (a member with a default returns the default, not a placeholder): keep the code, fix the wording by an amendment.

**Decided in this session (maldun).**
- A-83 installed: only the feature of an end may be inherited or imported; the part member is declared in the same class.
- `Port[...]` and `@port` ports stay usable as ends without a value (REQ-DGN-034 says otherwise: wording open).
- One `bind` through a member without a value gives one message.
- G-CONNECT.LINK got variant 9, `interface def` with named port ends (commit `435c558`). Both goals were agreed again in chat; the `Accepted by` lines stay empty until the merge.

**For Verify**, besides the entries T-64 to T-70 in `implementation-log.md`:
- Same-named types or port definitions from different files count as one (a mismatch could pass).
- The overlay probably drops a `bind` in building code without a message (not tried). Proposal: a task of its own.
- `bind(p, p)` with an own port without a value still gives its message twice; `connect` reports each end.
- T-70 touched files beyond its plan entry: `model_set.py`, `support/imports.py` (so that unit types of imported parts are checked).

**Unrelated.** `specs/snakeoil/#requirements.md#` shows as deleted: it was so before these sessions; it looks like a tracked Emacs autosave file. Untouched.

## Start here (2026-12-26): T-70 is done, T-71 is next

Branch `goal/connect.value`, not pushed. Types and directions are checked (TC-CON-018 to 020), so all TC-CON checks are green. **Next: T-71** (examples, documents, all stages; `plan.md`, last section; Sonnet). Open points: entry T-70 in `implementation-log.md`; the question on REQ-DGN-034 (entry T-69) is still open.

## Start here (2026-12-26): T-69 is done, T-70 is next

Branch `goal/connect.value`, not pushed. The faults of the ends are reported (TC-CON-014, 016, 017, 021, 022). **Next: T-70** (types and directions, TC-CON-018 to 020; `plan.md`, last section; Sonnet). **For maldun:** one question on REQ-DGN-034 (ports written `Port[...]` or `@port` cannot take a value): entry T-69 in `implementation-log.md`.

## Start here (2026-12-25, latest): T-68 is done, slice 1 is complete

Branch `goal/connect.value`, not pushed. Every form of G-CONNECT.VALUE translates (own ports, the OMG statements; TC-CON-005, 011, 025). **Next for maldun:** write a model of your own with these forms and translate it, then the relax checkpoint. **Next task: T-69** (faults of the ends; `plan.md`, last section; Sonnet). Open points: entries T-65 to T-68 in `implementation-log.md`.

## Start here (2026-12-25, latest): T-67 is done, T-68 is next

Branch `goal/connect.value`, not pushed. Ends by class and `connect` through a part member work (TC-CON-004, 008, 013, 015). **Next: T-68** (own ports, the OMG statements; `plan.md`, last section; Sonnet). Open points: entry T-67 in `implementation-log.md`.

## Start here (2026-12-25, after the review of T-66)

A-83 is installed (`2bc55c7`): only the feature of an end may be inherited or imported, the part member is declared in the same class. The port bug found by the review is fixed (`7ed0e02`). **Next: T-67** (`plan.md`, last section).

## Start here (2026-12-25, latest): T-66 of G-CONNECT.VALUE is done

Branch `goal/connect.value`, not pushed. Declared values work end to end (TC-CON-002, 012). **Next: T-67** (ends by class, connect through a part member; `plan.md`, last section; Sonnet). Open points: entries T-65 and T-66 in `implementation-log.md`.

## Start here (2026-12-25, earlier): T-65 of G-CONNECT.VALUE is done

Branch `goal/connect.value`, not pushed. `bind` of two values works end to end (TC-CON-001, 003, 024). **Next: T-66** (declared values; `plan.md`, last section; Sonnet). One question on REQ-SRD-133 for maldun or Verify: entry T-65 in `implementation-log.md`.

## Start here (2026-12-25, earlier): T-64 of G-CONNECT.VALUE is done

Branch `goal/connect.value`, not pushed. The node of `reader/connections.py` is installed (`node-borders` green). **Next: T-65** (`plan.md`, last section). Open questions for Verify: entry T-64 in `implementation-log.md`.

## Start here (2026-12-25, later): red tests of G-CONNECT.VALUE are committed

Worktree `.claude/worktrees/connect`, branch `goal/connect.value`, committed and not pushed; maldun installed the tests. Binding map (`binding-map.md`) and task plan (T-64 to T-71, end of `plan.md`) are drafted. Binding map, test code, approvals, waivers and VAL-005 are done (2026-12-25). The shared requirements stay unfrozen until G-CONNECT.LINK is planned (`plan.md`, item 5). The plan of G-CONNECT.VALUE is signed (2026-12-25). **Next: T-64** (`plan.md`, last section; skill `implement-phase`, Sonnet).

- **Tests** (also in `staging/connect-value/tree`): `tests/helpers/connect_models.py`, six `test_connect_*.py` files for TC-CON-001 to 025. **Stubs** in `src/snakeoil/model.py`: `Binding`, `AttributeDef.bound`; no `bind` in the library.
- **Red run** (scratch copy): 53 failed, 3 passed (TC-CON-009 `skills`, TC-CON-010 `shown` and `skills`: no `bind` in them), 2 pilot checks (stage 4) fail at the translation; the 1373 other tests of acceptance, integration and unit pass.
- **Chosen by the agent:** the placeholder of REQ-LIB-042 has the attributes `instance` and `name`.
- `third_party/omg-examples` and `third_party/pilot` in this worktree are links to the main checkout (ignored by git).

## Start here (2026-12-25): Plan of G-CONNECT.VALUE is started, the high-level items wait for maldun

Worktree `.claude/worktrees/connect`, now on branch `goal/connect.value` (from `goal/connect`); the plan work of 2026-12-25 is committed, not pushed. Next: red tests in a fresh session (Sonnet).

- **Done:** maldun's four decisions (goal record of VALUE); HR-005 to HR-012 approved by maldun in Emacs; draft requirements for variants 1, 2 and the ports (REQ-SYN-065 to 074, REQ-STR-044 to 046, REQ-DGN-031 to 040 fixed; REQ-LIB-041/042, REQ-SRD-131 to 134, REQ-SWR-068/069 open) and `amendment-a79-connect-through-member.md` (changes REQ-SRD-020). Lint: 0 errors.
- **Approved (maldun, chat, 2026-12-25):** the three system groups (review log; the Status lines are still Draft until signed in Emacs) and A-79 (installed in REQ-SRD-020; no protected test changes).
- **Architecture:** variant B chosen by maldun. `architecture.sysml` is the file to build on: links for the new requirements, IF-002 v11 in `contracts/`. `staging/connect-value/install.sh` adds `reader/connections.py` to `decomposition.yaml` (run it when the module exists).
- **Next (Sonnet):** maldun reads the scenarios TC-CON-001 to 024 (`test-spec.md`, written; full `sysml_check` 0 errors); TR-CON-001 to 011 installed by maldun (Status Draft, trace_check 0 errors); TC-CON-025 covers only the `bind`/`connect` part of HR-012; binding map, red tests, task plan. After G-BEHAVIOR.DEMAND is merged: variant 3 and formulas in declared values (maldun, 2026-12-25), with the rest of HR-012.
- **Found:** today's translator refuses `motor: Motor = Motor()`; `motor.speed` on that value raises at run time; `goal_check` counts shared requirements as not frozen (2368, settled as in A-42); no `glossary.md` for the lint.

## Start here (2026-12-25, earlier): the three goals of G-CONNECT are agreed

On this branch (`goal/connect`) the next work is G-CONNECT, see its section below. The section after this one is from 2026-12-24; its table and numbers were updated.

## State of 2026-12-24, evening: something new is explored first, NEWTON waits before Plan

**Next: maldun explores another topic in a fresh session** (Opus, skill `explore-phase`). It is not written down here which one: ask. The gate of Explore for NEWTON is signed; NEWTON goes on afterwards with prototype round 08.

**Where to start the new topic.** In a worktree of its own (CLAUDE.md). Recommended base: `goal/check.newton`, because only this branch has the newest top-level spec (NFR-14, part Model checking); another base would use the same numbers twice. From the session's own folder, with a name that fits:
`git worktree add /home/maldun/prog/Skills/SnakeOIL/.claude/worktrees/NAME -b goal/NAME goal/check.newton`, then `claude --model opus` in there.

**Next free numbers** (looked up in all local branches on 2026-12-24, the amendment on 2026-12-25): FR-29, NFR-15 (NFR-12 is reserved for G-CONCEPT.DIST), R-22, OQ-22, AC-7, prototype round 09, amendment A-79 (A-76 to A-78 are on `goal/behavior.demand`). G-CONNECT needs no new top-level item.

**All lines of work**
| Line | State | Next |
|---|---|---|
| New topic | not started | Explore, Opus |
| G-CONNECT, `goal/connect` | Explore done, goal and both subgoals agreed (2026-12-25) | Plan of VALUE (Sonnet) |
| G-CHECK.NEWTON, `goal/check.newton` | Explore: gate signed, only the prototype is left | round 08 (Sonnet), maldun tries it, then Plan (Sonnet) |
| G-BEHAVIOR.DEMAND, `goal/behavior.demand` | 2026-12-25: fix task T-60 (amendment A-78) in work | its own handover has the state |
| MIACode, `~/prog/Python/MIA-code` | our handover file there is committed and pushed | tests the four claims with open models |

**To continue NEWTON:** the worktree exists (`.claude/worktrees/prototype-newton`, branch `prototype/newton`, from `7c76414`), the run order is signed, nothing is done in it.
`cd /home/maldun/prog/Skills/SnakeOIL/.claude/worktrees/prototype-newton && claude --model sonnet`, first message:
"Carry out prototype round 08, specs/snakeoil/prototype/rounds/08/run.md; read the handover first. Mathlib is on the fast disk: export PROVER_LIBS=/var/opt/claude/snakeoil-third_party"
If the new topic changes requirements or given constraints of the top-level spec, the fingerprint in that run order (`ea6493d8ccc1`) no longer fits; maldun has to confirm a new one.

## G-CONNECT (2026-12-25, Agreed): values of parts connected without ports

Whether this is the "new topic" above was not said: ask maldun.

**Next:** Explore is done (2026-12-25). Plan of G-CONNECT.VALUE (skill `plan-phase`, Sonnet). Variant 3 waits for G-BEHAVIOR.DEMAND; the rest of VALUE does not.

**Read first:** `goals/G-CONNECT/goal.md` (ten questions with maldun's decisions at the end), then `ideas/attribute_connections_sketch.pyoil` (eight variants, does not translate, the intended SysML is in the `#|` comments). What works today: `ideas/attribute_connections_today.pyoil`. For ports of reusable parts: `ideas/subsystem-boundary-notes.md`; for the OMG examples: `ideas/connect-omg-examples.md`. Subgoals: `G-CONNECT.VALUE` (variants 1 to 3 and ports of reusable parts), then `G-CONNECT.LINK` (4 to 8).

**Where to work.** Worktree `.claude/worktrees/connect`, branch `goal/connect` (from `goal/check.newton`).

**Decided by maldun.**
- One subgoal for the first three variants, one for the rest.
- `a >> b` only where there is a direction (ports, directed attributes); it means "goes from out to in".
- `bind(a, b)` and `connect(a, b)` as calls for connections without a direction; no `==`, no `@`.
- 2026-12-25, questions 1 to 10:
  - An end is named by the member (`motor.speed`) or by the class (`Motor.speed`); the class is an error if two members have it.
  - `assert_constraint(...)` for the relation (variant 3), `Connection` for a self-defined link.
  - Types that do not fit are an error everywhere. A flow without directions gets a warning. An arrow between ports that both send and receive is an error that names `connect(a, b)`.
  - `bind` between ports and `connect` to a port of a reused part belong to VALUE.
  - FR-10 is in, partly: OMG examples were found for VALUE and variant 8, none for variants 4 to 6.
- For Plan: whether a formula may use a directed attribute (7); a way around the complaints of ruff and pyright about the member form, else an exception in OC-5 (10); whether an excerpt of an OMG example is enough for FR-10.

**Tried, throwaway, nothing in `src` changed.**
- The pilot (2026-09.1) accepts the SysML of all eight variants. It also accepts reversed flows, reversed interfaces and out to out without a warning, and `connect` between a text and a number; for a binding of these it only warns. The translator has to check directions and types.
- `>>` passes `mypy --strict` for ports and directed attributes when `Port`, `PortDef` and `Param` get the operator and `Port` and `Param` are invariant in the carried type. mypy then reports reversed ends and wrong types, but not a reversed `Conjugate`.
- `motor.speed` in a class body needs `# noqa: F821`, and pyright calls `motor` unbound (its check here covers only `src` and `tools`). `Motor.speed` passes everything but is ambiguous with two motors. Inside a lambda (`lambda d: d.motor.speed`) there is no complaint from ruff.
- A directed attribute is no number for mypy: `motor.torque + 1.0` is an error (question 7).

**Depends on** G-BEHAVIOR.DEMAND only for variant 3 (the form of a formula). `goal_check` counts 2192 errors on this branch (2026-12-25; 2192 when the goal was drafted): shared requirements not frozen yet, settled in Plan as in A-42.

## G-CHECK.NEWTON (2026-12-24, Explore; for all other goals the sections below and the handover of `goal/behavior.demand` hold)

**Where to work.** Worktree `.claude/worktrees/check-newton`, branch `goal/check.newton` (from `b63f62e` of `goal/behavior`), pushed up to `7c76414`.

**Read first:** `goals/G-CHECK.NEWTON/explore-findings.md` (summary at the top, the example in section 8), then `tls-addendum-model-checking.md`. Not for MINISIM.

**Decided by maldun.**
- 2026-12-24: the form with `guesses`; Rocq second; the author names the output (`result` is taken in SysML); MIACode tests the four claims with open models.
- The iteration is a member with a name: `self.guesses` returns `so.Iteration(first=..., step=..., max_steps=...)`. The procedure uses `for`, or `iter` and `next`. Not `for x in self`, no `islice`, no loop with variables of its own.
- Names: `VerifiedSystem`, `Input`, `@theorem`. Every claim needs a proof; claims that are only stated are not in this goal (FR-21 out, FR-28 partly, scope table changed; "part of OC-4" removed from the parent).
- z3 checks whether the assumptions can be met. Proofs go through an interface to a prover.
- SnakeOIL is independent of tools and offers only interfaces. The public version comes with an open demo that people can try locally.
- The reading test of `skills/read-pyoil` with a weak model is postponed.

**Done.**
- Four claims proved in Lean and in Rocq, for both loops, with one proof file each; planted faults and bad proofs refused (`prototype/iteration/`, first version `prototype/newton/`).
- `skills/read-pyoil/SKILL.md`: helps a model to read `.pyoil` files. Section 7 has to move into the main part when DEMAND is merged. The skill for proofs is a draft: `prototype/prover-model/SKILL.md`.
- Which model can write proofs (`prototype/prover-model/`, `RECOMMENDATIONS.md`, table with `python3 summary.py`):

| Writer | Lean | Tasks | Proved, first answer | Proved in the end |
|---|---|---|---|---|
| Claude Sonnet 5.6 | 4.36 | all six | 24 of 24 | 24 |
| Claude Haiku 5.5 | 4.36 | all six | 21 of 24 | 24 |
| OProver-8B, Kimina-Prover-Distill-8B, Goedel-Prover-V2-8B (each) | 4.15 | two about one step | 7 of 8 | 8 |
| Goedel-Code-Prover-8B | 4.15 | two about one step | 0 of 8 | 0 |
| OProver-8B | 4.36 | two about one step | 4 of 8 | 7 of 8 |
| OProver-8B | 4.36 | `stays_above` | 0 of 1 | 0 |
| Goedel-Prover-V2-8B | 4.36 | three | 0 of 3 | 0 |

  Open models need the Lean version they learnt: the same answers often fail with 4.36. No open model has proved one of the four claims with Lean 4.36; with 4.15 only the first answer of Goedel to `stays_above` was accepted (tried once, not in the table).

**New on 2026-12-24, afternoon** (findings, sections 10 to 12).
- **Decided by maldun: Lean 4.15 with its Mathlib** for the proof of concept. **MIACode manages the versions** (which model needs which prover); SnakeOIL offers only the interface.
- The 17 faults run against Lean 4.15 too: all refused, both controls accepted (`python3 attack415.py`, 74 s).
- Hints about renamed lemmas (`HINTS=1`) did not help OProver: 6 of 8 with, 7 of 8 without. Closed.
- **SysML from the iteration** (`prototype/iteration/sysml/`): `guesses` becomes a list, 108 of 108 values are the same as in Python. Traps: the pilot calls every requirement true; `result` is taken in SysML.
- Fast copy of `third_party` on the NVMe: `export PROVER_LIBS=/var/opt/claude/snakeoil-third_party`.

**Nothing is running.**

**Open, in this order.**
1. Done 2026-12-24: `tls-addendum-model-checking.md` approved and merged (part Model checking, NFR-14, fingerprint `ea6493d8ccc1`; signed). Its outcome is OC-7 in NEWTON and OC-5 in G-CHECK.
2. Prototype round 08, signed by maldun on 2026-12-24 (`prototype/rounds/08/run.md`), see above.
3. Plan (Sonnet). Implement needs G-BEHAVIOR.DEMAND merged.

**Sister project MIACode** (`~/prog/Python/MIA-code`, a coder for SnakeOIL and testing ground for local models): its file `specs/mia-code/handover-from-snakeoil-newton.md` holds results, settings and traps for the session there. New results of models go there as well. Open with maldun: FR-8 there excepts the check of proofs from the closed box; advised against.

**Waiting for maldun.**
- Nothing for the gate: all signatures are in place (2026-12-24). OC-1, OC-2 and OC-4 of G-CHECK have no subgoal yet.

**Easy to get wrong.**
- `python3 control.py` has to pass before results of a model count (also with `LEAN=4.15`). The first check after a pause may take minutes: without `PROVER_LIBS` Mathlib is read from the hard disk.
- A green requirement in the pilot means nothing: it calls every requirement true. Only a named constraint is calculated.
- Most early failures of the open models were faults of the test: chat format, system message, length limit, lost feedback, proofs cut out wrongly. If every attempt fails with the same message, suspect the test.
- A clean run of Lean is not enough; `check.py` has the five conditions, and contradicting assumptions pass all of them except z3.
- Not in git, in `third_party/` of the main folder (about 15 GB): `mathlib` (v4.36.0), `mathlib-4.15.0`, `lean-4.15.0`, their caches. Mathlib's download tool needs `openssl-devel`; it was linked by hand (`.lake/build/bin/cache-by-hand`).
- The main folder is on `main` since 2026-12-24, 2:18, so files of `goal/behavior` are not visible there.

## Start here (2026-12-26, latest: G-BEHAVIOR.DEMAND is closed)

- **Closed**, not validated. Suggested user tests: `goals/G-BEHAVIOR.DEMAND/validation-tests.md`. A bug or a failed test opens a new goal.
- **maldun's, open:** `Accepted by` of the goal (`M-x requirement-sign`); the Agreement table of G-BEHAVIOR (`goal_check` GL4, an error now that a subgoal is closed).
- **Not on `goal/behavior` yet:** the user guide, the deployment record and these records are on `goal/behavior.demand`.

## Start here (2026-12-26, later: Deploy done, next is Validate)

- **Deploy (P-14):** `docs/requirements.md` (user documentation) and `deployment/current-state.md` for `4dce32a`: smoke 18 passed with the real pilot, 19 example files translate.
- **Next:** Validate (P-8): maldun decides the validation criterion (`goal.md`: "VAL-nnn to be set in Plan").
- **Note for sessions:** work with the worktree as the session's directory. From the project root the worktree falls under the `.claude/**` deny rule and edits are refused.
- The other points under the next heading still hold.

## Start here (2026-12-26: G-BEHAVIOR.DEMAND is merged and pushed; next is Deploy, the user documentation)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand` (`git status -sb` shows what is not committed or pushed yet). The sections below are older; where they differ, this one holds.

- **State:** Verify and Commit are done. Verdict: Verified with accepted deviations (reports 7 and 8, signed by maldun). maldun merged into `goal/behavior` (gate PASS on `5d91726`, then one documentation commit) and pushed both branches at `4dce32a`. Not merged into `main`; that comes with G-BEHAVIOR.
- **Decided by maldun (chat, 2026-12-26):** local stage runs are accepted in place of CI for this merge, because there is no CI setup. For the next merge this is to be decided again. `merge_gate.py` needs `--allow-local` and a stage run on exactly the merge commit in a clean checkout (`run_stages.py --log` writes into the log of the worktree).
- **Moved to G-OVERLAY (maldun, chat, 2026-12-25):** the overlay findings of reports 7 and 8: `goals/G-OVERLAY/goal.md`, "Findings taken over". First of them: a forgotten `@requirement` (V-33).

**Next, in this order:**
1. **Deploy (P-14), for Sonnet, not started, waits for maldun's go:** user documentation of the demand forms and their versions, `unsafe` and the message on a helper that is left out, `limits(...)`, `--max-parts` and `--recursion-limit`, and what the overlay refuses and still loses (V-32, V-33). Run every example through the translator. `deployment/current-state.md` still describes G-MVP.
2. **Validate (P-8):** maldun decides the validation criterion; `goal.md` still says "VAL-nnn to be set in Plan".

**Beside it:**
- `goal/connect.value` and `goal/check.newton` lack the merged state of `goal/behavior`; each takes it over in its own session and runs all stages. Conflicts are likely in `plan.md`, `handover.md` and `implementation-log.md`.
- The history is on GitHub without a secrets scan (deferred to G-CONCEPT.DIST, accepted in report 2). The agent advises to run it soon.
- Tests for some rules of `limits_calls.py` are missing (V-37); the code was right where probed.
- `REQ-SRD-077`, frozen by G-MVP, got one more sentence in its rationale through A-75. There is no entry in "Joint amendments" of `goals/G-MVP/goal.md`; see the merge request.

## Start here (2026-12-25: T-75 is done; next are maldun's verdicts and the merge)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand` (`git status -sb` shows what is not committed or pushed yet). The sections below are older; where they differ, this one holds.

- **State:** verification report 7 proposes "Verified with accepted deviations". Its finding V-36 (slow chains of versions) is fixed in T-75, after the report. Details: `implementation-log.md`.
- **Moved to G-OVERLAY (maldun, chat, 2026-12-25):** the overlay findings V-32 to V-35, the overlay part of V-37, the two forms of T-73 and the speed with many requirement classes. List: `goals/G-OVERLAY/goal.md`, "Findings taken over".
- **Left of report 7:** V-37, the part on `limits_calls.py` (translator): rules without a test; the code was right where probed.
- **Waits for maldun:** the verdicts of reports 5, 6 and 7; the "Accepted by" cells of reports 2, 6 and 7; the "Approved by" lines in `plan.md`.

**Next, in this order:**
1. A short check of T-75 (report 7 was written before it), and the verdicts.
2. Then Commit (needs a CI run for `merge_gate.py`, and the phase table in `goal.md` updated), Deploy, Validate as further below.

## Start here (2026-12-25: T-74 is done and committed; next is verification report 7)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand` (`git status -sb` shows what is not committed or pushed yet). The sections below are older; where they differ, this one holds.

- **State:** V-27 to V-31 of report 6 are fixed or answered (A-81, T-72, A-82, T-73, T-74). T-74: the overlay refuses a version whose `@requirement(...)` was forgotten. All 15 stages pass on the dirty tree (not a CI run). Details: `implementation-log.md`.
- **Left to G-OVERLAY (maldun, chat, 2026-12-25):** requirement functions are refused, not written; still left out without a message are a function that an imported file marks when the named file calls it, and a `requirement(...)` of the named file on something of an imported file.
- **Open, for report 7 to judge:** a model that frees the overlay's monitoring tool number (log, T-72); the message "too deeply nested" does not name the requirement (A-81 against REQ-DGN-041); the overlay is slow with many requirements (log, T-74), older than A-81.
- **Waits for maldun:** the verdicts and "Accepted by" cells of reports 5 and 6 and report 2; the "Approved by" lines in `plan.md`.

**Next, in this order:**
1. All stages in a clean checkout, and a review of the commits since report 6 (from `6f24048` on) in a fresh session (Opus), as verification report 7.
2. Then Commit (needs a CI run for `merge_gate.py`, and the phase table in `goal.md` updated), Deploy, Validate as further below.

## Start here (2026-12-25: T-73 is done and committed; T-74 is next, then verification report 7)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand` (`git status -sb` shows what is not committed or pushed yet). The sections below are older; where they differ, this one holds.

- **State:** T-73 is done: the overlay refuses a requirement function and names it (V-31), every refused rule names its requirement, and a requirement class inside a class that is not copied is refused too. All 15 stages pass on the dirty tree (not a CI run); `examples/` unchanged with the translator and the overlay. Details: `implementation-log.md`, T-73.
- **Found in T-73, decided by maldun (chat, 2026-12-25):** the overlay still leaves out, without a message, a version without the decorator: fixed in T-74. Left to G-OVERLAY: a function that an imported file marks when the named file calls it, and a `requirement(...)` of the named file on something of an imported file.
- **Found in T-72, not fixed:** a model that frees the overlay's monitoring tool number ends with a traceback of the overlay; nothing is written.
- **Waits for maldun:** the verdicts and "Accepted by" cells of reports 5 and 6 and report 2; the "Approved by" lines in `plan.md`.

**Next, in this order:**
1. T-74 (skill `implement-phase`, Sonnet; failing tests first).
2. All stages in a clean checkout, and a review of the commits since report 6 (from `6f24048` on: A-81, T-72, A-82, T-73, T-74) in a fresh session (Opus), as verification report 7.
3. Then Commit, Deploy, Validate as further below.

## Start here (2026-12-25: T-72 is done and committed; A-82 is signed and installed; T-73 is next)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand` (`git status -sb` shows what is not committed or pushed yet). The sections below are older; where they differ, this one holds.

- **State:** T-72 is done: V-27 and V-29 are fixed, V-28 and V-30 are answered by A-81. All 15 stages pass on the dirty tree (not a CI run); `examples/` unchanged with the translator and the overlay. Details: `implementation-log.md`, T-72.
- **Found in T-72, not fixed:** a model that frees the overlay's monitoring tool number ends with a traceback of the overlay; nothing is written. maldun decides whether it is fixed or accepted.
- **Waits for maldun:** the verdicts and "Accepted by" cells of reports 5 and 6 and report 2.

**Next, in this order:**
1. T-73 for V-31, which turns the 4 red cases of A-82 green (skill `implement-phase`, Sonnet; failing tests first). Both before the merge.
2. All stages in a clean checkout, and a review of the new commits only (Opus, fresh session). Then Commit, Deploy, Validate as further below.

## Start here (2026-12-25: A-81 is signed and installed; T-72 is next, then T-73)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand` (`git status -sb` shows what is not committed or pushed yet). The sections below are older; where they differ, this one holds.

- **State:** report 6 found V-27 to V-31. `amendment-a81-top-level-limits-and-version-warning.md` is signed and installed; its 6 red cases wait for T-72: only a top-level call sets limits, the overlay watches `snakeoil.limits` and warns of a left-out call that never ran, and no warning beside an error for REQ-DGN-026 and REQ-RQR-061. Unit test drafts for T-72 in `staging/a81/drafts/`. T-72 is ordered by maldun. T-73 (V-31: the overlay loses requirement functions) in `plan.md` is a draft; maldun agreed in the chat to the requirement text proposed there, which needs a small amendment of its own.
- **Waits for maldun:** the signature of the amendment for T-73, once it is drafted; the verdicts and "Accepted by" cells of reports 5 and 6 and report 2.

**Next, in this order:**
1. T-72 (skill `implement-phase`, Sonnet; failing tests first).
2. The amendment for T-73 (maldun signs it), then T-73 in the same way. Both before the merge.
3. All stages in a clean checkout, and a review of the new commits only (Opus, fresh session). Then Commit, Deploy, Validate as further below.

## Start here (2026-12-25: A-80 is signed and applied; T-63 for V-23 is done)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand` (`git status -sb` shows what is not committed or pushed yet). The sections below are older; where they differ, this one holds.

- **State:** V-23 to V-25 and the exception for REQ-DGN-017 and REQ-RQR-050 are in A-80; V-23 is fixed in T-63. So V-18 to V-26 are fixed or answered. All 15 stages pass on the dirty tree (not a CI run).
- **Waits for maldun:** the signature of report 5 and the two cells "Accepted by" in report 2. Open question of A-80: whether REQ-DGN-026 and REQ-RQR-061 get the same exception in their texts.

**Next:** all stages in a clean checkout and a review of the commits since report 5 only (Opus, fresh session); then Commit, Deploy, Validate as further below.

## Start here (2026-12-25: T-62 for V-22 and the overlay is done and committed)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand`. The sections below are older; where they differ, this one holds.

- **State:** V-21, V-22, V-26 (T-61, T-62) and the overlay finding of T-61 are fixed. Details and stage results: `implementation-log.md`.
- **Open:** V-23 to V-25 and the exception "no warning beside an error" in REQ-DGN-017 and REQ-RQR-050: one amendment (skill `plan-phase`, Sonnet), maldun signs it; V-23 then needs code. The signature of report 5 and the two cells "Accepted by" in report 2.

**Next:** the amendment; all stages in a clean checkout and a review of the commits since report 5 only (Opus, fresh session); then Commit, Deploy, Validate as further below.

## Start here (2026-12-25: T-61 for V-21 and V-26 is done and committed)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand`. The sections below are older; where they differ, this one holds.

- **State:** V-21 is fixed (new module `limits_calls.py`); V-26 and the lambda at the limit have tests. Details and the stage results: `implementation-log.md`, T-61. `examples/` unchanged.
- **Found in T-61, not fixed:** the overlay still matches `limits` by name, so an author's own `limits` called in building code is refused (log, T-61). maldun decides whether it is fixed or accepted.
- **Not touched:** V-22 to V-25, the signature of report 5, the two cells "Accepted by" in report 2.

**Next, in this order:**
1. T-61 is committed (2026-12-25).
2. V-22: a small fix task. V-23 to V-25 and the exception for REQ-DGN-017 and REQ-RQR-050: one amendment (skill `plan-phase`, Sonnet). Or maldun accepts them in report 5.
3. All stages in a clean checkout, and a review of the new commits only (Opus, fresh session). Then Commit, Deploy, Validate as in the section below.

## Start here (2026-12-25: the review of T-59, A-78 and T-60 is done; maldun decides on V-21 to V-26)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand` (`git status -sb` shows what is not pushed yet). The sections below are older; where they differ, this one holds.

- **State:** report `verification-report-g-behavior-demand-5.md`, proposed verdict "Verified with accepted deviations", **not signed**. V-18, V-19 and V-20 are closed. All 15 stages pass on `e997664` in a clean checkout, `smoke` on its own (not a CI run). Only documents changed since.
- **New, all low:** V-21, an author's own `limits` is refused as a wrong call of `snakeoil.limits`. V-22, a setting twice in one call is accepted. V-23, the message for a too deeply nested imported file names the main file. V-24, exit 1 instead of 2 for two limits of the parser. V-25, the highest limit is in no requirement. V-26, no test covers that the condition of an `if` counts for the size.

**Waits for maldun:**
- V-21 to V-26: accept in report 5, or send back; then the signature of its verdict. Proposal of the reviewer: fix V-21 and V-26 before the merge.
- The two cells "Accepted by" in report 2 (scans deferred to G-CONCEPT.DIST), still empty.
- Whether the texts of REQ-DGN-017 and REQ-RQR-050 get the exception "no warning beside an error" (decided with T-59, not in the texts).

**Next, in this order:**
1. What is sent back: V-21, V-22 and V-26 as one small fix task, the next free number (skill `implement-phase`, Sonnet; failing tests first); V-23 to V-25 and the exception above as one amendment (skill `plan-phase`, Sonnet), V-23 with a code change after it. Then all stages in a clean checkout, and a review of those commits only (Opus, fresh session).
2. Then Commit into `goal/behavior` (needs a CI run for `merge_gate.py`, and the phase table in `goal.md` updated), Deploy (P-14; the user documentation should name `--max-parts`, `--recursion-limit` and `limits`), Validate (P-8).

For the stages: links `.venv` and in `third_party/` as in the T-52 section below; remove them afterwards. One after another they take about 12 minutes; run `smoke` on its own (log, T-60). The SysML parse (`sysml_check.py`) takes about 4 minutes more. The checkout used for the review is removed.

## Start here (2026-12-25: T-59 is done and committed; A-78 and T-60 for V-18 are done)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand` (`git status -sb` shows what is not pushed yet). The sections below are older; where they differ, this one holds.

- **State:** V-19 and V-20 are fixed; all 15 stages pass on the dirty tree (not a CI run); `examples/` unchanged. Details, open points and a failure of the pilot steps that came back with T-60 and is not explained: `implementation-log.md`, T-59 and T-60.
- **Decided (maldun, 2026-12-25, chat):** the warnings of REQ-RQR-050 and REQ-RQR-061 follow V-20 too: no warning beside an error of the same requirement.

**Next, in this order:**
1. A-78 (V-18) is signed, installed and committed (2026-12-25). Its 48 red cases are green with T-60.
2. **T-60**, the fix task for A-78, is done and committed. Results: `implementation-log.md`, T-60.
3. All stages in a clean checkout, and a review of the commits since report 4 only, in a fresh session (Opus).
4. Then Commit into `goal/behavior` (needs a CI run for `merge_gate.py`, and the phase table in `goal.md` updated), Deploy (P-14), Validate (P-8).

**Signed (maldun, 2026-12-25):** the verdicts of reports 2 and 4. Report 4 stands for Not verified, because V-18 to V-20 were sent back and its table "Accepted deviations" is empty.

**Waits for maldun:** the two cells "Accepted by" in the table of report 2 (scans deferred to G-CONCEPT.DIST), still empty.

For the stages: links `.venv` and in `third_party/` as in the T-52 section below; remove them afterwards. One after another they take about 12 minutes; the pilot steps side by side about 6. Run `smoke` on its own: beside it the other pilot steps failed twice (log, T-60).

### Prompt for the amendment of V-18 (Sonnet, after T-59)

Start: `cd /home/maldun/prog/Skills/SnakeOIL/.claude/worktrees/behavior-demand && claude --model sonnet`

```
Draft the amendment for V-18 of G-BEHAVIOR.DEMAND (skill plan-phase). Start with the top section of specs/snakeoil/handover.md and the finding V-18 in specs/snakeoil/verification-report-g-behavior-demand-4.md. Use the next free amendment number, checked over all branches, and the form of amendment-a77-unused-name-type-parameters.md. Propose what is measured (the size of a constraint after the local names are replaced), a limit with the measurements behind it, the message and its line, and the test cases; show that no file in examples/ comes near the limit. Stage the protected changes in specs/snakeoil/staging/ with an install script for me. Change no code. Commit only when I ask, by path.
```

## Start here (written 2026-12-24 for the next day: the review of T-57, A-77 and T-58 is done; V-18 to V-20 are sent back)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand` (`git status -sb` shows what is not pushed yet). The sections below are older; where they differ, this one holds.

- **State:** report `verification-report-g-behavior-demand-4.md`, proposed verdict "Verified with accepted deviations", **not signed**. V-15, V-16 and V-17 are closed, except for V-19 and V-20. All 15 stages pass on `17dfe1b` in a clean checkout (not a CI run). Only documents changed since.
- **New:** V-18 (medium, older than these commits): local names that use the one before them twice double the result with every line; 22 lines did not finish in 12 s. V-19 (low): no warning of an unused name if an annotation or the decorator contains the same name. V-20 (low): the warning also appears beside some errors.

**Decided (maldun, 2026-12-24, chat):** V-18 to V-20 are sent back, not accepted. So the goal is **Not verified** for now, as report 4 says for this case; its table "Accepted deviations" stays empty.

**Next, in this order:**
1. **T-59** for V-19 and V-20 (skill `implement-phase`, Sonnet; prompt below).
2. **V-18:** an amendment first (skill `plan-phase`, Sonnet; prompt below), because no requirement states a size limit. maldun signs and installs it; then a fix task of its own.
3. All stages in a clean checkout, and a review of those commits only, in a fresh session (Opus).
4. Then Commit into `goal/behavior` (needs a CI run for `merge_gate.py`, and the phase table in `goal.md` updated), Deploy (P-14: user documentation, deployment record), Validate (P-8: validation criterion).

**Waits for maldun:** "Approved by" in report 4 (for Not verified); the two accepted deviations in report 2; the limit of V-18, in the amendment.

**Later, not decided:** a warning for `if ...: pass`, which demands nothing; the unfitting error at a part above `X(X)`; generics for the overlay.

For the stages: links `.venv` and in `third_party/` as in the T-52 section below; remove them afterwards. Run `run_stages.py` with the system `python3`, in the background: it takes about 12 minutes. The checkout used for the review is removed.

### Prompt for T-59 (Sonnet)

Start: `cd /home/maldun/prog/Skills/SnakeOIL/.claude/worktrees/behavior-demand && claude --model sonnet`

```
Implement the fix task T-59 of G-BEHAVIOR.DEMAND (skill implement-phase). Start with the top section of specs/snakeoil/handover.md and the findings V-19 and V-20 in specs/snakeoil/verification-report-g-behavior-demand-4.md. Add T-59 to plan.md and show it to me before you start; ask me there whether the warnings of REQ-RQR-050 and REQ-RQR-061 shall follow V-20 too. Write the failing tests first. V-18 is not part of it. Then run all stages, write the log entry and update the handover. Commit only when I ask, by path.
```

### Prompt for the amendment of V-18 (Sonnet, after T-59)

Start: `cd /home/maldun/prog/Skills/SnakeOIL/.claude/worktrees/behavior-demand && claude --model sonnet`

```
Draft the amendment for V-18 of G-BEHAVIOR.DEMAND (skill plan-phase). Start with the top section of specs/snakeoil/handover.md and the finding V-18 in specs/snakeoil/verification-report-g-behavior-demand-4.md. Use the next free amendment number, checked over all branches, and the form of amendment-a77-unused-name-type-parameters.md. Propose what is measured (the size of a constraint after the local names are replaced), a limit with the measurements behind it, the message and its line, and the test cases; show that no file in examples/ comes near the limit. Stage the protected changes in specs/snakeoil/staging/ with an install script for me. Change no code. Commit only when I ask, by path.
```

## Start here (2026-12-24: T-58 is committed; a review of T-57, A-77 and T-58 is next)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand` (it is on `origin`; `git status -sb` shows what is not pushed yet). The sections below are older; where they differ, this one holds.

- **State:** V-17 (T-57, `af11eef`), V-15 and V-16 (A-77 `70137cb`, T-58 `36e6b2d`) are fixed; all 15 stages passed before the commit of T-58 (dirty tree, not a CI run); `examples/` unchanged. `58704a4` removed the committed Emacs auto-save file and ignores `#*#`.
- **Next:** all stages in a clean checkout and one review of these commits, in a fresh session (prompt below).
- **Waits for maldun:** the verdict after that review; the two accepted deviations in report 2; whether the unfitting error at a part goes (report 3, way back, step 1).
- **Then:** Commit (into `goal/behavior`; needs a CI run for `merge_gate.py`, and the phase table in `goal.md` updated), Deploy (P-14: user documentation, deployment record), Validate (P-8: validation criterion).
- **Later, not decided:** generics for the overlay, with its meta-programming (not in the core). SysML v2 has no type parameters; its nearest form is a requirement used as a template, which may narrow the subject to a subtype. In SnakeOIL a version with another subject is an error (REQ-RQR-048).
- For the stages: links `.venv` and in `third_party/` as in the T-52 section below; remove them afterwards. Run `run_stages.py` with the system `python3`, in the background: it takes about 12 minutes.

### Prompt for the review (Opus, fresh session)

Start: `cd /home/maldun/prog/Skills/SnakeOIL/.claude/worktrees/behavior-demand && claude --model opus`

```
Review the commits of G-BEHAVIOR.DEMAND after 1cf04f3 (skill verify-phase, these commits only): T-57, the amendment A-77 and T-58. You did not write the code or its tests. Start with the top section of specs/snakeoil/handover.md, T-57 and T-58 in plan.md and implementation-log.md, specs/snakeoil/amendment-a77-unused-name-type-parameters.md, and V-17 in specs/snakeoil/verification-report-g-behavior-demand-3.md. Run all stages in a clean checkout under .claude/worktrees/, show that the new tests fail on the code before their fix, confirm that protected material changed only through A-77, and probe with your own inputs for requirements that are dropped with exit 0 and no message or that keep the translator from ending, and for wrong or missing warnings of an unused name. Judge the open points under T-57 and T-58 in the log. Change no code and no tests. Add the result to a new file specs/snakeoil/verification-report-g-behavior-demand-4.md with a proposed verdict and empty sign-off lines for me, commit only when I ask, by path.
```

## Start here (2026-12-24: T-57 is done and committed; a review of its commit is next)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand`, nothing pushed. The sections below are older; where they differ, this one holds.

- **State:** V-17 is fixed; all 15 stages pass on the dirty tree (not a CI run); `examples/` unchanged. Details and open points: `implementation-log.md`, T-57.
- **Next:** all stages in a clean checkout and a review of that commit only, in a fresh session (prompt below).
- **Decided (maldun, 2026-12-24, chat):** V-15, an unused local name gets a warning; V-16, type parameters on a requirement function are not allowed. Both need an amendment and are not part of T-57. No generics in the core language; they may be considered for the overlay, with its meta-programming (SysML v2 has none; its nearest form is a requirement definition used as a template, by redefinition).
- **Waits for maldun:** the verdict in report 3; the two accepted deviations in report 2; whether the unfitting error at a part goes (report 3, way back, step 1).
- **Then:** Commit (into `goal/behavior`; needs a CI run for `merge_gate.py`, and the phase table in `goal.md` updated), Deploy (P-14: user documentation, deployment record), Validate (P-8: validation criterion).
- For the stages: links `.venv` and in `third_party/` as in the T-52 section below; remove them afterwards. Run `run_stages.py` with the system `python3`, in the background: it takes about 12 minutes.

### Prompt for the review of T-57 (Opus, fresh session)

Start: `cd /home/maldun/prog/Skills/SnakeOIL/.claude/worktrees/behavior-demand && claude --model opus`

```
Review the T-57 commit of G-BEHAVIOR.DEMAND (skill verify-phase, this commit only). You did not write the code or its tests. Start with the top section of specs/snakeoil/handover.md, T-57 in plan.md and implementation-log.md, and V-17 in specs/snakeoil/verification-report-g-behavior-demand-3.md. Run all stages in a clean checkout under .claude/worktrees/, show that the new tests fail on the parent of the commit, confirm that no protected material changed, and probe with your own inputs for requirements that are dropped with exit 0 and no message or that keep the translator from ending. Judge the open points under T-57 in the log. Change no code and no tests. Add the result to a new file specs/snakeoil/verification-report-g-behavior-demand-4.md with a proposed verdict and empty sign-off lines for me, commit only when I ask, by path, and leave out #requirements.md#.
```

## Start here (2026-12-24: the review of T-56 says Not verified; a small fix task T-57 is next)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand`, nothing pushed. The sections below are older; where they differ, this one holds.

- **State:** report `verification-report-g-behavior-demand-3.md` (proposed verdict, not signed). V-12, V-13, V-14, Q-1 and Q-2 are closed; all 15 stages pass on `0be64d6` in a clean checkout (not a CI run).
- **Now: T-57** (skill `implement-phase`, Sonnet), for V-17, high: `class Setting(Attribute)`, then `@requirement(id="R1") class Setting(Setting)`. The requirement vanishes with exit 0 and no message. T-56 caused it. Input, affected kinds, cause and a repair that was tried are in the report.
- **Waits for maldun:** the verdict in report 3; the two accepted deviations in report 2; V-15 and V-16.
- **After T-57:** all stages in a clean checkout and a review of that commit only, in a fresh session (Opus). Then Commit, Deploy and Validate as in the section below.
- Commit only when maldun asks, by path. Leave out `#requirements.md#`.

### Prompt for T-57 (Sonnet)

Start: `cd /home/maldun/prog/Skills/SnakeOIL/.claude/worktrees/behavior-demand && claude --model sonnet`

```
Implement the fix task T-57 of G-BEHAVIOR.DEMAND (skill implement-phase). Start with the top section of specs/snakeoil/handover.md and the finding V-17 in specs/snakeoil/verification-report-g-behavior-demand-3.md. Add T-57 to plan.md and show it to me before you start. Write the failing tests first: every affected kind of definition above X(X), V(X) between the two, and A(X), X(A) below. V-15 and V-16 are not part of it. Then run all stages, write the log entry and update the handover. Commit only when I ask, by path, and leave out #requirements.md#.
```

## Start here (2026-12-24: T-56 is committed as `0be64d6`; a review of that commit is next)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand`, nothing pushed. The sections below are older; where they differ, this one holds.

- **State:** V-12, V-13, V-14, Q-1 and Q-2 are fixed; all 15 stages pass on the dirty tree (not a CI run); `examples/` unchanged. Details and open points: `implementation-log.md`, T-56.
- **Next:** all stages in a clean checkout and a review of `0be64d6` only, in a fresh session (prompt below).
- **Waits for maldun:** the signatures in `verification-report-g-behavior-demand-2.md` (verdict, two accepted deviations); V-15 and V-16.
- **Then:** Commit (into `goal/behavior`; needs a CI run for `merge_gate.py`, and the phase table in `goal.md` updated), Deploy (P-14: user documentation, deployment record), Validate (P-8: validation criterion).
- For the stages: links `.venv` and in `third_party/` (`omg-examples`, `omg-ports`, `tla`; `pilot` is there already) as in the T-52 section below; remove them afterwards. Do not call pytest with `-m` without `not large`.

### Prompt for the review (Opus, fresh session)

Start: `cd /home/maldun/prog/Skills/SnakeOIL/.claude/worktrees/behavior-demand && claude --model opus`

```
Review the T-56 commit 0be64d6 of G-BEHAVIOR.DEMAND (skill verify-phase, this commit only). You did not write the code or its tests. Start with the top section of specs/snakeoil/handover.md, T-56 in plan.md and implementation-log.md, and V-12 to V-14 in specs/snakeoil/verification-report-g-behavior-demand-2.md. Run all stages in a clean checkout under .claude/worktrees/, show that the new tests fail on 26492ae, confirm that no protected material changed, and probe with your own inputs for requirements that are dropped with exit 0 and no message or that keep the translator from ending. Judge the open points under T-56 in the log. Change no code and no tests. Add the result to a new file specs/snakeoil/verification-report-g-behavior-demand-3.md with a proposed verdict and empty sign-off lines for me, commit only when I ask, by path, and leave out #requirements.md#.
```

## Start here (2026-12-24: the second Verify says Not verified; fix task T-56 is next)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand`, nothing pushed. The sections below are older; where they differ, this one holds.

- **State:** report `verification-report-g-behavior-demand-2.md` (proposed verdict, not signed yet). V-1 to V-11 are closed as reported, P-9 is closed. New: V-12 to V-16.
- **Now: T-56** (skill `implement-phase`, Sonnet). It is not in `plan.md` yet: add it and show maldun first.
- **Waits for maldun:** the signatures in the report (verdict, two accepted deviations); V-15 (unused local name) and V-16 (type parameters on a requirement function), which do not block the merge and are not part of T-56.
- **After T-56:** all stages again and a review of that commit only, in a fresh session. Then Commit (into `goal/behavior`; needs a CI run for `merge_gate.py`, and the phase table in `goal.md` updated), Deploy (P-14: user documentation, deployment record), Validate (P-8: validation criterion).
- For the stages: links `.venv` and in `third_party/` as in the T-52 section below; remove them afterwards. Do not call pytest with `-m` without `not large`.
- Commit only when maldun asks, by path. Leave out `#requirements.md#`.

| Item | What is wrong | Where |
|---|---|---|
| V-12, high | `@requirement(id="R2") class A(A):` with no other `A` above it vanishes: exit 0, no message; also with its own subject and constraint, and a version `B(A)` vanishes too (REQ-SYN-046, REQ-RQR-039, NFR-3) | `reader/requirements.py`, `base_not_read`: reports only a base on a greater line, here the line is equal |
| V-13, high | a requirement `Long`, then `class Long(Long)`: endless loop; also `Long`, `S(Long)`, `Long(S)`, and with a further version of it (REQ-SWR-015, NFR-3) | seen in `writer/requirements.py`, `inherited_values`; `inherited` in `reader/requirements.py` follows base names the same way, check it too |
| V-14, low | a part class and a requirement class of one name: the error calls the part "a version of a requirement" and does not name both (REQ-SWR-015, REQ-RQR-051) | `_read_node` in `reader/requirements.py`; `classes` holds names only |
| Q-1 | six T-55 tests lack an `Example:` line of their own (`test_doc_check.py`); names in `verification-evidence-g-behavior-demand-2.md`, section 8 | `tests/unit/` |
| Q-2 | no V-1 test is marked REQ-SRD-127 | `tests/unit/test_demand_reading.py` |

A failing test first for V-12, V-13 and V-14. The tests for V-13 need a time limit, or they hang the run.

### Prompt for T-56 (Sonnet)

```
Implement the fix task T-56 of G-BEHAVIOR.DEMAND (skill implement-phase). Start with the top section of specs/snakeoil/handover.md and the findings V-12 to V-14 in specs/snakeoil/verification-report-g-behavior-demand-2.md. Add T-56 to plan.md and show it to me before you start. Write a failing test first for each finding; give the tests for V-13 a time limit. Q-1 and Q-2 go along. V-15 and V-16 are not part of it. Then run all stages, write the log entry and update the handover. Commit only when I ask, by path, and leave out #requirements.md#.
```

## Start here (2026-12-24: T-55, the fix task, is done and committed; Verify is next)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand`, nothing pushed. The sections below are older; where they differ, this one holds.

- **State:** V-2 to V-6, V-9 (names) and the cases of A-75 are fixed; all 15 stages pass on the dirty tree (not a CI run); `examples/` unchanged. Details and open points: `implementation-log.md`, T-55.
- **Next:** **Verify again** in fresh sessions: mechanical on Sonnet, judgement on Opus.
- **Deferred (maldun, 2026-12-24):** the secrets scan (P-13) and the security scanners (bandit, semgrep, pip-audit) belong to G-CONCEPT.DIST and do not block the merge or a push.
- Still open after Verify: user documentation and the deployment record (P-14), a validation criterion (P-8).
- For the stages: links `.venv` and in `third_party/` as in the section below; they are removed again. Do not call pytest with `-m` without `not large`: it replaces the default filter and starts the container tests.

### Verify prompts (two fresh sessions, in this order)

**1. Mechanical part (Sonnet).** Start: `cd /home/maldun/prog/Skills/SnakeOIL/.claude/worktrees/behavior-demand && claude --model sonnet`

```
Verify G-BEHAVIOR.DEMAND again, mechanical part only (skill verify-phase). You did not write the code. Start with the top section of specs/snakeoil/handover.md. The first run is in specs/snakeoil/verification-report-g-behavior-demand.md and its evidence file; the way back it names is amendment A-75 and task T-55 (commits 277af40 and 08caa86, since the verified 7e6107c). Run all stages of stages.yaml in a clean checkout under .claude/worktrees/, pilot steps included; confirm that protected material changed since 7e6107c only through approved amendments; run the secrets scan (P-13) if a scanner is available, else record it as not run and install nothing without asking me; check the node borders and that the SysML text of all files in examples/ is the same as at 7e6107c, or explain each difference; rebuild the verification matrix for the requirements of V-1 to V-11; for each new test of T-55 and the V-1 fix, show that it fails on the code before the fix. Do not call pytest with -m without "not large". Change no code and no tests. Write the evidence to specs/snakeoil/verification-evidence-g-behavior-demand-2.md, give no verdict, commit only when I ask, by path, and leave out #requirements.md#.
```

**2. Judgement (Opus), after 1.** Start: `cd /home/maldun/prog/Skills/SnakeOIL/.claude/worktrees/behavior-demand && claude --model opus`

```
Verify G-BEHAVIOR.DEMAND, judgement part (skill verify-phase). You did not write the code or its tests. Read specs/snakeoil/verification-evidence-g-behavior-demand-2.md and judge it without repeating the full run; the first verdict is in specs/snakeoil/verification-report-g-behavior-demand.md and stays unchanged. Check that V-1 to V-11 are closed, and review the fix commits since 7e6107c against the requirements and A-75 in both directions. Probe with your own inputs for further cases where something the author wrote is dropped with exit 0 and no message. Judge the open points under T-55 in specs/snakeoil/implementation-log.md, and say what is still open before the merge (P-8, P-9, P-14). The secrets scan (P-13) and the security scanners are deferred to G-CONCEPT.DIST (maldun, 2026-12-24): list them as an accepted deviation for me to sign, not as a blocker. Change no code and no tests. Write specs/snakeoil/verification-report-g-behavior-demand-2.md with a proposed verdict and empty sign-off lines for me, commit only when I ask, by path, and leave out #requirements.md#.
```

## Start here (2026-12-24: the fix task of G-BEHAVIOR.DEMAND is next)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand`, nothing pushed. Start the session **inside the worktree**: from the main folder the rule `Write(.claude/**)` blocks edits here. The sections below are older; where they differ, this one holds.

**State.** Verify says **Not verified** (`verification-report-g-behavior-demand.md`; the four accepted deviations are signed). V-1 is fixed (`277af40`). A-75 (findings V-7 to V-11) and A-76 (step 6 in `decomposition.yaml`) are signed, installed and committed. Fast tests: 1478 pass, 12 fail; the 12 are the new rules of A-75.

**Now: the fix task** (skill `implement-phase`, Sonnet). It is not in `plan.md` yet: add it as T-55 and show maldun. For every item a failing test first; a new test must fail on the code before the fix (P-5 of the report).

| Item | What is wrong | Where |
|---|---|---|
| V-2, **the serious one** | a version written above its base vanishes: exit 0, no message (REQ-SYN-046, REQ-RQR-039, NFR-3) | `reader/requirements.py`, `version`: takes for granted that the base has reported a problem |
| V-3 | `constraint = lambda c: ... if ... else False` gives no warning (REQ-DGN-017, REQ-RQR-050) | the lambda path in `constraint` never fills `false_lines` |
| V-4 | a loop or `return` inside an `if` is reported as a missing `return True` when that is missing too (REQ-DGN-009, REQ-RQR-046) | `reader/demand.py`, `no_final_true` |
| V-5 | `@snakeoil.unsafe` is reported as "has no mark" (REQ-SRD-128) | `reader/structure.py`, the check for `"unsafe"` |
| V-6 | `_single_return` has no caller | `reader/requirements.py` |
| V-9, names | two definitions of one name (two requirements, or a requirement and a part) are written twice; the approved REQ-SWR-015 asks for an error. **No red test exists yet** | `writer/structure.py`, `_Collisions.find` does not look at requirement definitions |
| A-75, 12 red cases | another subject in a version (REQ-RQR-048), extras on a requirement function (031, 034), a value given twice (060), a new value in a version: warning (061), a further base (062) | `reader/requirements.py` |

- The rules of A-75 were tried in a throwaway implementation: all 1490 fast tests passed, so the red cases can be met. The code is not kept. The name clash was tried the same way before the new tests were written, and broke no existing test.
- Lines the tests expect, not stated in A-75: another subject is reported at its `subject = ...` line, a further base at the class line.
- Report the new value of a version (warning) only when the version has no error, otherwise TC-DGN-023 gets a second message.
- Several bases stay an error in the core. Resolving them belongs to the overlay, later: `goals/G-OVERLAY.INHERIT/goal.md`.

**After it, in this order.**
1. **Verify again**, fresh sessions: mechanical on Sonnet, judgement on Opus. All stages with the pilot steps (the pilot has not run since A-75).
2. Before the merge or a push: the secrets scan (P-13; gitleaks is not installed).
3. Commit (into `goal/behavior`), Deploy (user documentation and the deployment record are open, P-14), Validate (needs a validation criterion first, P-8).

**Working notes.** For the stages the worktree needs a link `.venv` to `../../../.venv` and, in `third_party/`, `pilot`, `omg-examples`, `omg-ports`, `tla`; remove the links afterwards. The stage runner skips `integrate`, `accept-pilot` and `smoke` while `accept` is red. Commit only when maldun asks. Leave out `#requirements.md#`.

**Beside this goal.** `README.md` on `main` has the full name and a short guide (`171fb8e`, pushed; the local `main` may need `git pull --ff-only`). Its worktree `.claude/worktrees/readme-main` can be removed. `requirement-mode` reads `Approved by` since its A-51. `CHANGELOG.md` on `main` still says `.pyio`.

## Start here (2026-12-24: Verify says Not verified; V-1 is fixed, not committed)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand`. Report: `verification-report-g-behavior-demand.md` (evidence beside it). The sections below are older; where they differ, this one holds.

- **Next:** one amendment batch for V-7 to V-11 (V-11 is a warning, maldun), then one fix task for V-2 to V-6 and the amended cases, a failing test first for each, then Verify again. Sonnet.
- Commit only when maldun asks. Leave out `#requirements.md#`.

## Start here (2026-12-24: T-54 is done, Verify is next)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand`. Plan Approved (`plan.md`). The sections below are older; where they differ, this one holds.

- **Now: Verify** of G-BEHAVIOR.DEMAND (skill `verify-phase`), in a fresh session that did not write the code.
- T-52 to T-54 are done and committed (`dc8b39f`, `3d3d759`, `21ea724`); stage results are in `implementation-log.md`, T-54.
- For the stages: links `.venv` and in `third_party/` as in the T-52 section below; remove them afterwards.
- Open for Verify: see the T-53 entry (only the first value problem of a requirement is reported).
- Commit only when maldun asks. Leave out `#requirements.md#`.

## Start here (2026-12-24: T-53 is done, T-54 is next)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand`. Plan Approved (`plan.md`). Skill `implement-phase`, Sonnet. The sections below are older; where they differ, this one holds.

- **Now: T-54** (writing demands): `lint` for `level` and `render` in `support/rendering.py`, `SCALAR_TYPES` into `support/writer_constants.py`, no change of the output. After it, Verify in a fresh session.
- maldun accepted the slice 1 relax checkpoint with no amendment.
- For the stages: links `.venv` and in `third_party/` as in the T-52 section below; remove them afterwards.
- Stage results and findings: `implementation-log.md`, T-53.
- Commit only when maldun asks. Leave out `#requirements.md#`.

## Start here (2026-12-23: T-52 of G-BEHAVIOR.DEMAND is done, T-53 is next)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand`. Plan approved (tag `plan-baseline-behavior.demand`): `plan.md`, "Plan: G-BEHAVIOR.DEMAND". Skill `implement-phase`, Sonnet. The sections below are older; where they differ, this one holds.

- **Now: T-53**, reading demands: the 8 red tests and the complexity of the reader. A unit test in `tests/unit/` comes before each fix. T-54 (writing) follows. The list of what fails is in `implementation-log.md` under T-52; maldun accepted the relax checkpoint with no amendment.
- For the stages the worktree needs a link `.venv` to `../../../.venv` and, in `third_party/`, `pilot`, `omg-examples`, `omg-ports` and `tla` from the main tree (without the last three `smoke` fails and pilot tests are skipped). Remove the `.venv` link afterwards: it shows as untracked.
- The stage runner skips `integrate`, `accept-pilot` and `smoke` while `accept` is red: run them directly.
- Commit only when maldun asks. The tracked autosave file `#requirements.md#` shows as deleted: leave it out.

## Start here (2026-12-23: Plan of G-BEHAVIOR.DEMAND is done, Implement starts with T-52)

Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand`. The plan is approved (tag `plan-baseline-behavior.demand`): `plan.md`, "Plan: G-BEHAVIOR.DEMAND". Skill `implement-phase`, Sonnet. The sections below are older; where they differ, this one holds.

- **Now: T-52**, the foundation slice, then the relax checkpoint with maldun. T-53 and T-54 follow.
- The worktree has no `.venv`; the repository's is `../../../.venv` and `stages.yaml` expects `.venv` at the root of the tree. A link `.venv` may not be covered by the ignore rules: check `git status` and do not commit it.
- `decomposition.yaml` is protected: stage the change (node N-2.2 lists `src/snakeoil/reader/demand.py`) in `specs/snakeoil/staging/demand-borders/` with an install script that maldun runs, and try it on a copy first.
- Pilot steps need `third_party/pilot` in the worktree (git-ignored).
- Commit only when maldun asks. The tracked autosave file `#requirements.md#` shows as deleted: leave it out.

## Start here (2026-12-23, test session of G-BEHAVIOR.DEMAND; the section below still holds)

**Red tests written and staged, not installed, not committed.** `staging/demand-tests/` (14 files, 7 of them new); `tests/unit/test_f6_decisions_slice4.py` changed directly. Install from the repository root: `bash specs/snakeoil/staging/demand-tests/install.sh`.

- Tried on a copy: 1428 fast tests pass, 8 fail; the 3 pilot checks pass. Red: TC-DGN-008 (2 cases, requirement name missing), TC-DGN-022 `not 5`, TC-DGN-023 (2), TC-DGN-024 (2), TC-RQR-004 (a `for` loop before `return t.target > 0` is reported as a missing `return True`, not as the loop: REQ-DGN-009, not known before).
- TR-DEM-003: on the source of `b63f62e` the new checks fail (the contract and writer files fail at import). TC-LIB-039 passes there and was shown to fail with a planted `__getattr__` on `Part`.
- `trace_check`: 41 to 6 errors, the 6 older ones (markers of `test_overlay_round0x.py`). No `Verified by:` line needed.
- Settled (maldun, 2026-12-23): the scenario of TC-RQR-032 now says the error for `x = len("a")` names the value (REQ-RQR-056).
- Added to the scenarios and approved (maldun, 2026-12-23): `else` branch (TC-SYN-047), `always` on a condition and parentheses of a conditional operand (TC-RQT-006, 007), marks return the object itself (TC-LIB-038), annotated constraint is the only problem (TC-RQR-032).
- Next: `plan.md` (T-52 to T-54), then the plan gate.

## Start here (2026-12-23, fourth session: Plan for G-BEHAVIOR.DEMAND)

**Where to work.** Worktree `.claude/worktrees/behavior-demand`, branch `goal/behavior.demand` (from `b63f62e`). Start the session inside it:
`cd /home/maldun/prog/Skills/SnakeOIL/.claude/worktrees/behavior-demand && claude --model sonnet`
The handover in the main tree is older; this file is the current one. Nothing is pushed.

**Done.**
- Requirements of the goal written and approved (amendments A-67 to A-74 signed and applied). `contracts/IF-006-requirement-model.md` is version 2.
- Prototype run 07 (`prototype/rounds/07/`): all seven outcomes met (`validation.md`, signed), carry-over signed.
- `binding-map.md` signed: 34 of 71 fixed, `Binding: fixed` written.
- `prototype/reuse-map.md` signed: all eight modules kept, five adapted. No new prototype run for this goal.
- `prototype/demand` merged into this branch (`fc1110f`); the worktree `.claude/worktrees/prototype-demand` is no longer needed.

**State of the code (not verified).** Fast tests: 1338 pass, 11 fail because they expect the behavior from before A-67 to A-72 (one of them, TC-SRD-028, and others are protected). Missing: the errors of A-74 (REQ-RQR-058, 059), the refusal of `not 5` (REQ-SYN-063), the requirement name in the missing-`return True` message (REQ-DGN-008), tests for the new behavior. Over the complexity limit: five functions (ruff) and four (complexipy), mostly in the requirement reader; new constants are not yet in constants modules.

**Since then.** The requirements shared with sibling goals are frozen when the first sibling of DEMAND enters Plan (maldun, option B; note in `goals/G-BEHAVIOR/goal.md`), so `goal_check` keeps reporting GL5. Test spec: 34 new cases and nine changed checks approved in five groups (`test-spec.md`, "Test cases of G-BEHAVIOR.DEMAND"; `review-log.md`). Test requirements TR-DEM-001 to 005 installed and approved (`staging/demand-tr/`).

**Next: the red tests, in a fresh session that did not write the code** (plan-phase, step 4; Sonnet).
- Work from the approved scenarios and TR-DEM-001 to 005. Do not take expected values from the output of the translator or from `prototype/rounds/07/try/`; write them by hand from the requirements (TR-DEM-001).
- New tests for the 34 cases; new expectations for the checks of the table "Checks that change with G-BEHAVIOR.DEMAND". Mark them `@pytest.mark.req("<ID>")`, readable shape of conventions section 5; `test_doc_check.py` must pass.
- `tests/acceptance` and the other protected paths are denied to the agent: stage the test files under `specs/snakeoil/staging/<name>/` with an install script that maldun runs from the repository root, and try it on a copy first. The unit test `tests/unit/test_f6_decisions_slice4.py` can be changed directly.
- TR-DEM-003: show that each new check fails on the source of `b63f62e` (export it with `git archive b63f62e src` into the job's temporary folder) or on a planted change. The code on this branch already has the prototype, so most checks pass here.
- Checks that are expected to stay red after installing, because the code lacks the behavior: REQ-RQR-058, 059 (TC-DGN-023, 024), `not 5` (TC-DGN-022), the requirement name in the missing-`return True` message (TC-DGN-008).
- Add the `Verified by:` lines of the requirements where `trace_check.py` asks for them; that changes requirement files, so show maldun first.
- Then `plan.md`: `T-52` foundation slice, `T-53` reading, `T-54` writing (as named in `prototype/reuse-map.md`), then the plan gate.

**Elsewhere (not part of SnakeOIL).** The fork `~/prog/Lisp/claude-code-ide.el` got a scrollback fix, committed with the older changes on `feat/scrollback-history-menu`. Proposed, not yet done, nothing pushed:
`cd ~/prog/Lisp/claude-code-ide.el && git switch main && git merge --ff-only feat/scrollback-history-menu && git merge --no-edit feat/mcp-instructions fix/ws-send-test-catch`

The rest of the third session's handover, below, still holds (order of the goals, decisions, what waits for maldun).

## Third session (2026-12-23: how a requirement states its demand, and proofs)

**Branch.** `goal/behavior`, pushed up to `0b563ef`. No code in `src` is half done. Uncommitted files that belong to maldun, leave them alone: `input/Concept.md`, `input/snake_oil*`, `specs/mia/`, `specs/snakeoil/staging/poc/`, and the `#...#` and `~` files of the editor.

**Next: Plan for `G-BEHAVIOR.DEMAND`** (Agreed; Sonnet by the model rule; line of work `goal/behavior.demand`, branch not created yet). Input:
- `goals/G-BEHAVIOR.DEMAND/goal.md`: six outcomes, parts only, no states and no events.
- `draft-rule-forms.md`, group A: 17 draft requirements. The four decisions there are signed, the requirements stay Draft; in Plan they move into the proper requirements files and are approved there in small groups (one definition per ID). REQ-DGN-017 came after the signature, confirmed in chat.
- Section 5 of the same file: approved requirements that need an amendment (REQ-RQR-004, 016, 023, 024, 035 and REQ-SRD-127; REQ-RQR-002 only for group B), partly with protected tests.
- **New after the agreement (maldun's yes in chat):** the goal also takes a warning for a function at the top level that has no mark; today it is left out in silence. This needs an amendment of REQ-SRD-027 and the protected TC-SRD-028, and a new requirement; it is in neither `draft-rule-forms.md` nor its section 5. **To ask maldun in Plan:** the marks come only with UNSAFE, so until then nobody can answer the warning. Either DEMAND brings the simplest mark (unsafe) as well, or the warning stays without an answer for a while.
- A requirement written as a function runs into the example run error of A-66 today ("example runs are not supported yet"); the amendment of REQ-SRD-127 has to separate the two. Tried with `ideas/newton-sketch.pyoil`.
- Every decision with its reason: `ideas/alarm-clock-gaps.md`.
- First steps: skill `plan-phase`, own branch and worktree, next free amendment A-67; the first thing maldun sees is a small group of requirements, no code before that.

**Order of the goals (agreed by maldun, 2026-12-22): two lines side by side.** The rows show the order, not equal time. If approvals become the bottleneck, line 1 goes first. At most two goals at once, each in its own session and worktree.

| Step | Line 1: language | Line 2: files |
|---|---|---|
| 1 | G-BEHAVIOR.DEMAND | G-IMPORT.PAIR |
| 2 | G-CONCEPT.JOIN | G-OVERLAY.PLAIN (recommended) or G-IMPORT.PACKAGES |
| 3 | G-BEHAVIOR.EFFECT | G-IMPORT.HIDING |
| 4 | G-BEHAVIOR.EVENT, then G-BEHAVIOR.REPLAY | G-IMPORT.CONCEPT, G-IMPORT.OMG |
| 5 | G-CHECK, G-BEHAVIOR.UNSAFE | G-IMPORT.PROMISE (needs UNSAFE and G-CHECK) |

- G-IMPORT.PACKAGES has to come before G-IMPORT.CONCEPT and needs its threat model first.
- Reading example runs is G-BEHAVIOR.REPLAY (Agreed; runs are also replayed against the model), after EVENT and before RUNS. Without it the alarm clock does not translate (REQ-SRD-127).
- G-CHECK has a goal file now (Proposed, a frame) and the subgoal G-CHECK.NEWTON (Agreed 2026-12-23): the square root by Newton's method, described and proved. It needs only DEMAND, for the procedure EFFECT as well. Its top-level item FR-28 is approved and merged (2026-12-23).
- LIST, MINISIM, RUNS, SELF, G-SNAKE and the rest of G-CONCEPT are not placed yet. **MINISIM is explored in a fresh context (maldun):** do not read `ideas/algorithms-notes.md`, `prototype/theorem/` or the G-CHECK.NEWTON goal for it, and do not propose their forms there.
- NEWTON can be explored at any time (Opus). First questions: how inputs and the result are marked in the class, and how a proof about the sequence reaches the loop that is built.
- Which draft requirement goes to which goal: `draft-rule-forms.md`, section 8.

**Decided by maldun in this session, easy to get wrong.**
- The author writes `return True`; the decorator only marks the function and never changes what it returns.
- "Always" is understood. `b if a else False` and any other written `False` as a result gives a **warning**, not an error; an ordinary comparison gives none.
- Group B (rules about a machine) is built within EVENT, `next_state` and `leads_to` with G-CHECK; group C with G-OVERLAY.PLAIN.
- Helper functions stay allowed but are marked: unsafe, or with a promise (both G-BEHAVIOR.UNSAFE), or as verified (G-CHECK). A helper that only calculates may be unsafe without a promise; a step that changes data may not. No mark: a warning.
- Verified means a proof that a machine has checked, otherwise the run stops with an error. A publication counts as a promise. The prover is open, Lean 4 is not fixed.

**Done.**
- A-66 is installed: an example run at the top level is an error until G-BEHAVIOR.REPLAY.
- `goals/G-BEHAVIOR.SELF/alarm_clock.pyoil` (maldun's model): eight requirements hold in the proof prototype, no warnings. The translator cannot read it yet: it needs groups A and B, EFFECT and EVENT. The agent does not write into this file.
- `prototype/proof/`: z3 (`prove.py`) and TLA+ (`tla.py`, needs the git-ignored `third_party/tla/tla2tools.jar`) check the rules of a model. Throwaway; its README has the limits. `compare.py` plants 13 bugs.
- `prototype/theorem/`: claims written in the language, statements generated from them, proved with Lean 4.36 without Mathlib (convergence of Newton's square root). Throwaway. Findings: `ideas/formal-checks-goal-notes.md`, last three sections. A finished run of Lean is not enough: it ends with exit code 0 when a proof has a gap or assumes the claim.
- The full name of the project is Snake Outcome and Intent Language.

**Changed against the section below.** The alarm clock is the SELF app and is worked on openly; it is no blind test any more. A fully blind test with a fresh example comes later as its own subgoal.

**Also on this branch since 2026-12-22:** `prototype/overlay` is merged (`6e8babd`), and with it `prototype/import` (round 04): rounds 05 and 06 of G-OVERLAY, both signed, with `src/snakeoil/overlay`; time and chance are allowed and refused on request (NFR-2, NFR-13). The section below still calls round 06 not started. The new texts of FR-2 and FR-24 are merged into `top-level-spec.md` (2026-12-23).

**Waiting for maldun.**
- Extending the alarm clock specification for a coder is on hold; no agent writes the app until maldun says so.
- Agreement rows for DEMAND, REPLAY (in G-BEHAVIOR) and NEWTON (in G-CHECK) are empty; `Approved by` in `tls-addendum-proved-calculations.md` is empty although its status is Approved.
- `spec_check` PT9: the top-level spec changed after round 06; maldun enters the new fingerprint in `prototype/rounds/06/run.md`.
- Wish of maldun: a skill or an agent that finds proofs. To be written from what NEWTON teaches.

**`goal_check`: 1586 errors.** 92 came with DEMAND: requirements shared with LIST that are not frozen yet, settled in Plan as in A-42.

## Earlier on 2026-12-22 (second session: G-BEHAVIOR; the section above goes first where they differ)

**Branch.** Work goes on **`goal/behavior`** (created from `9908e07`). `goal/mvp` belongs to the closed G-MVP: no new commits there. It also holds `5d94c80` to `9908e07` of this session, which stay (removing them would need a force push). `main` has none of this.

**Goal.** **G-BEHAVIOR** (Proposed, `goals/G-BEHAVIOR/goal.md`): a model says what happens, not only what exists. It goes first; G-SNAKE (set back to Proposed, its language outcomes moved here) and G-CONCEPT wait (maldun). **G-IMPORT runs in parallel since later on 2026-12-22** (maldun): prototype round 04 for G-IMPORT.PAIR is authorized (`prototype/rounds/04/run.md`, worktree `.claude/worktrees/prototype-import`). **G-IMPORT.PAIR:** round 04 is validated and signed (branch `prototype/import`, `10a62c8`); the overall architecture is in the top-level spec (4.3) since 2026-12-22, so Plan is next (Sonnet). **G-OVERLAY** (new, Proposed): Python builds the model, the core stays strict; round 05 (BUILD) is validated and signed on branch `prototype/overlay` (worktree `.claude/worktrees/prototype-overlay`); round 06 (RULES) is authorized there and not started. **After round 06:** merge `tls-addendum-models-run-as-python.md` (approved; new texts of FR-2 and FR-24), not before, because round 06 is tied to the present requirements. **G-CONCEPT.JOIN** is agreed and starts before G-BEHAVIOR is done: Plan is next (Sonnet). Subgoals of G-BEHAVIOR: EFFECT, EVENT, LIST, UNSAFE, RUNS on the pomodoro app; SELF and MINISIM written by maldun. The split is decided in chat, the Agreement tables are not signed.

**Decided by maldun.**
- Code in a model is allowed but marked: `@effect` is the checkable part, `@effect(unsafe=True, changes=..., ensures=...)` may hold any Python. A missing promise is an error. FR-21 and FR-22 are approved and merged into `top-level-spec.md`.
- SELF: maldun describes an app of their own (not the pomodoro) by model and by prompt; weak builders (a local model, Haiku), blind comparison. "Better" is at least 20 points more sealed example runs passed, and builds that behave the same at least as often (the exact form of this second condition is the agent's proposal). **Do not ask what the SELF app is**, and do not comment on what it should do.

**Done.** Throwaway prototype `prototype/effect/` (README has the findings): assignments, `+=`, `if`/`else` and preconditions become SysML actions, the pilot accepts them. Findings: steps fit best as methods of the part; values that change need `:=` and not `=`; the pilot accepts wrong types, so mypy must be part of the rules. The two corrected SysML forms still need a SysML reader. `ideas/pomodoro-sketch.pyoil` shows the wished language; it does not translate, and its steps still sit in the state machine.

**Next.**
1. **MINISIM, step 1 (maldun):** pick a very simple simulation with a known answer and write only what exists (things, quantities, start values) in `input/minisim/`. The agent then shows what it becomes in SysML, and does not write into maldun's file. The next step starts only when maldun agrees.
2. The lines marked GUESS in the pomodoro sketch and the open questions of G-BEHAVIOR (what silence means, events nobody expects, how much of a list can be checked).
3. EVENT prototype (timers and choices), then Plan for EFFECT.

**`goal_check`: 310 errors.** Most (284) are existing requirements shared by several subgoals of G-BEHAVIOR; they are frozen in Plan, as in A-42. G-SNAKE does not yet mark the import and concept items in or out (12).

**Careful with.** `C-c C-t` on a goal passes through Verified and Validated and writes each into the History. Status lines are not edited by hand; the status tool does not know goal files.

The sections "How we publish" and "How we run the checks" below still hold, with `goal/behavior` in place of `goal/mvp`.

## Earlier on 2026-12-22 (G-MVP closed; the section above goes first where they differ)

**State.** **G-MVP and its subgoals CORE, SNAKE and CORPUS are closed** (Status `Closed`, Validate `done`; `Accepted by` signed 2026-12-21). `goal/mvp` is merged into `main` (`245e71d`) and tagged `v0.1.0`; `main` is at `a97b267` and `goal/mvp` at `154a4d7`, both pushed. Gate: `merge_gate.py --allow-local` PASS on `8601edf` (approved by maldun); the clean ladder (15 steps) ran on `b2b32d3`, the pilot steps are reused by the gate since A-63. No CI and no artifact for G-MVP (decided): distribution is the proposed subgoal G-CONCEPT.DIST. `goal_check`: GL5 and GL7 are gone for G-MVP; the rest (26 errors) belongs to `G-CONCEPT*`, `G-IMPORT` and G-SNAKE (open iteration goals, NFR-8 to NFR-12 and FR-14 to FR-19 not yet in `top-level-spec.md`).

**Signed today (all installed, headings approved).** A-62 (REQ-CHK-015 and 017 frozen in G-MVP), A-63 (`unit-pilot`, `integrate-pilot`, `accept-pilot`, `smoke` are stage 4 with `paths`; `stages.yaml` and `specs/` are not in `paths`), A-64 (VAL-001 to VAL-004 mean one thing in `test-spec.md` and the goal files: VAL-002 is the OMG ports and the Snake model), A-65 (REQ-DIA-007 and REQ-SWR-013 settled for 0.1.0; further names and keywords come as feedback, first from G-CONCEPT.OWN). Threat model: trusted sources only, attacks from a source rated low, no size limit for model files (THR-002), entry points stay out of `decomposition.yaml`. Version `0.1.0`, tag `decomp-baseline` (on `765649c`, pushed). Manual tests M-A to M-D ticked by maldun; M-D ran in a container (all 14 example outputs byte-identical, Ubuntu 24.04 Python 3.12.3 against Fedora Python 3.15.2). `snake_oil.pyoil` (first draft of the specification of SnakeOIL in SnakeOIL) is in `specs/snakeoil/` on `main` (`0ea9e34`); the variants stay in `input/`.

**Deferred (maldun, 2026-12-22), each into a goal.**
- M-E (your own model, VAL-003, VAL-004): **G-CONCEPT.OWN** (maldun writes a small model from scratch, no help from the agent, findings become feedback; independent, any time).
- The test M-D on a real second machine and the build artifact and CI pipeline: **G-CONCEPT.DIST** (after G-CONCEPT.SPLIT; the format is decided in its Explore; needs the draft item NFR-12 in an addendum of `top-level-spec.md`).
- Hardening of the core is no goal of its own: re-evaluate the core after a bigger milestone; the A-55 draft (`amendment-a55-*`, untracked) waits for that.

**Open, in the order I would take it (maldun's to decide or sign).**
1. The concept goals: `G-CONCEPT` (iteration, Proposed) with subgoals TL (first), SPLIT, DIST, OWN, PROOF. Agree the split (GL4 warning), write the addendum for NFR-10, NFR-11, NFR-12 into `top-level-spec.md` (GL3, GL10 errors), then start TL (`input/snake_oil.pyoil` or its core part is the artifact for discussion). G-IMPORT (FR-14 to FR-19, NFR-8, NFR-9, `tls-addendum-model-imports.md`) and G-SNAKE (Agreed) are open too: GL1 allows one open iteration goal.
2. A DOI (Zenodo) for the release (`release_check` S4); optional GitHub release from `release-notes-v0.1.0.md` (publishes text); `date-released` in `CITATION.cff` is `2026-12-21`, the day of the tag.
3. A copy of `third_party/` on another disk.
4. Later: steps 2 to 4 of A-55, the reverse translator (G-REVERSE), G-SNAKE (termination proof, second implementation).

**How we publish (it worked all day).** Commit by path on `goal/mvp`, then `! git push origin goal/mvp && git switch main && git cherry-pick <hashes> && git push origin main && git switch goal/mvp` from the working tree (maldun's modified files travel along). Only commits that touch files `main` has go to `main`: `main` does not carry `goals/G-CONCEPT*` and `G-IMPORT`, nor the commits `3cc5008` (DIST goal), `00eafad` (OWN goal) and `e093995` (ticks of the manual tests, deferral notes); they stay on `goal/mvp` until the concept goals are merged. A cherry-pick that conflicts: `git cherry-pick --skip` or `--abort`. Amendments: staged as `staging/aNN/install-aNN.sh` (tested on a scratch copy, idempotent), maldun runs it, signs the log entry (`Decided by:`/`Date:`), the heading is set to approved at maldun's request, then commit by path.

**How we run the checks.** Clean ladder: a clone of `goal/mvp` in the job's tmp folder with links to `third_party/` and `.venv` (both in `.git/info/exclude`), `PYTHONPATH=<clone>/src python3 ~/.claude/skills/dev-workflow/scripts/run_stages.py --stages stages.yaml --keep-going` (about 12 minutes; `--upto 1` for the fast steps, 20 s). Append the clone's `.stages/log.jsonl` to the repository's, then `merge_gate.py --stages stages.yaml --commit <hash> --allow-local` (add `--approved-by maldun`: yours). The gate counts a run only for the exact commit; the pilot steps are reused if nothing in their `paths` changed since. After a change of a command in `stages.yaml` run the stages by hand.

**Not committed (maldun's or other sessions').** `input/Concept.md` and the Emacs autosave `specs/snakeoil/#requirements.md#` (modified), `G-IMPORT`, `staging/poc/`, `specs/mia/`, `amendment-a55-*`, `staging/a55/`, the `input/` variants. Do not commit them with other changes.

## Earlier in the session of 2026-12-21 (end; superseded by the section above)

**State.** **`goal/mvp` is merged into `main` (`245e71d`, 2026-12-21) and tagged `v0.1.0`; both are pushed.** `goal/mvp` was pushed up to `8601edf`, the commit the gate approved. Gate (`merge_gate.py --allow-local`, approved by maldun): PASS on `8601edf`: the ten stage 1 steps ran on it (clean clone, 20 s), the four pilot steps are reused from the clean ladder on `b2b32d3` (15 steps PASS, 2026-12-21, local, not CI evidence). The accepted deviations of `verification-report-g-mvp-4.md` stand. Closed this session, all signed by maldun: the threat model (trusted sources rated low, no size limit, entry points stay out of `decomposition.yaml`), `quality.md` evidence (`9902a4c`), version `0.1.0`, tag `decomp-baseline` (on `765649c`), **A-62** (REQ-CHK-015 and 017 frozen in G-MVP), **A-63** (the pilot steps `unit-pilot`, `integrate-pilot`, `accept-pilot`, `smoke` are stage 4 with `paths`; the gate reuses their pass if no file of `paths` changed; `stages.yaml` and `specs/` are not in `paths`, so after a change of a command in `stages.yaml` run the stage by hand), `Accepted by` of CORE, SNAKE, CORPUS and G-MVP. `snake_oil.pyoil` (the specification of SnakeOIL in SnakeOIL, first draft) is in `specs/snakeoil/` on `main` (`0ea9e34`); the variants in `input/` stay with maldun. CI is deferred (no artifacts yet). Not committed (maldun's, other sessions): `input/Concept.md`, the Emacs autosave file, `ideas/cross-file-imports-notes.md`, goals `G-CONCEPT*` and `G-IMPORT` (21 `goal_check` errors there), `staging/poc/`, `specs/mia/`.

**Closed since the part below (all signed by maldun, installed, headings approved).**
- M-1: REQ-CHK-013 approved (A-52 complete). M-2: A-53 moved the evidence of REQ-REF-012 into protected acceptance checks (TC-REF-019 to 022).
- M-5, code standard: **A-54**. `src` and `tools` pass ruff (complexity 8, bandit rules `S`), strict mypy, pyright (standard mode), ty, `complexipy` 8 and `constants_check`; constants live in constants modules (`support/` holds the reader and writer ones because of the node borders); `ruff.toml` and `pyrightconfig.json` hold the configuration; `CLAUDE.md` names the standard; the lock has 16 packages with hashes (`complexipy`, `pyright`, `ty`, `nodeenv` added; `sbom.cdx.json` 19 components). `stages.yaml` has the gates `pyright`, `ty`, `constants`, `complexity`. `pip-audit` on the lock: no known vulnerabilities (tool in `~/.cache/snakeoil-tools/v312`, not in the lock).
- M-6 and L-7: **A-59**: REQ-TRN-004 to 008 (output UTF-8, written into, failed write, output is not the model, model file encoding) and REQ-DGN-006 and 007 (integer range, cut at 40 characters), approved; TC-TRN-014 to 018, TC-DGN-006 and 007; the unit checks moved into protected acceptance checks (`test_output_a59.py`, `test_output_encoding_a59.py`, `test_input_a59.py`, `test_numbers_a59.py`, `test_long_names_a59.py`); 1218 fast checks.
- **A-60** (container of the reference check): REQ-CHK-015, no network, all capabilities dropped, no gain of privileges, a read-only root file system and a writable `/tmp` (`CONTAINER_OPTIONS` in `refcheck/constants.py`, TC-CHK-015 fast and TC-CHK-016 large with the real engine); verdicts of the pilot unchanged. THR-006 of `threat-model.md` is closed (residual risk low).
- M-7 in part: `quality.md` (**Approved**) and `threat-model.md` (**Approved**, out-of-scope items accepted by maldun); **A-56** gave 12 requirements a `Quality:` line and added REQ-REP-007 (code standard gates, TC-REP-007, protected check `test_code_standard_a56.py`). `quality_check`: 0 errors.

- **A-61**: `Quality:` lines on REQ-SYN-002, REQ-TRN-005, REQ-TRN-007 (security), REQ-TRN-006 (reliability), REQ-DGN-006 (functional suitability), rows of `quality.md` and the mitigations of `threat-model.md` follow; documents only. REQ-DGN-005 keeps `reliability`. `quality_check`: 0 errors, 0 warnings.
- **A-57 and A-58** (commit `55ef4d7`): names are written as they are, no snake-to-camel conversion; the translator derives no name except the subject reference `_SnakeGame`; `tools/model_names.py` converts the names for the comparison with the OMG originals (REQ-CHK-017). Details and numbers in `implementation-log.md`. Known issue: a module named like a library feature (`docs/deviations.md`).

**Open, in the order I would take it (all maldun's to decide or sign).**
1. Done: full ladder, `quality.md` evidence, size limit decision (none), version, tag, merge, push, acceptances.
2. Left of M-7: no artifact is planned for G-MVP (maldun, 2026-12-22): `deploy/build.sh` is not written, `v0.1.0` is a checkout, CI stays deferred. Both move into the proposed subgoal **G-CONCEPT.DIST** (distribution format first, then a build artifact and a CI pipeline; after G-CONCEPT.SPLIT; `goals/G-CONCEPT.DIST/goal.md`, untracked like the other G-CONCEPT goals). A DOI (Zenodo) for the release, M-4 (d): VAL-001/VAL-002 against `test-spec.md` (Phase 7). Manual tests (`manual-tests.md`, maldun 2026-12-22): M-A to M-D ticked; M-D ran in a container, the test on a real second machine is deferred to G-CONCEPT.DIST (refresh `expected.sha256` first); M-E (own models, VAL-003, VAL-004) is deferred to the proposed subgoal **G-CONCEPT.OWN** (maldun writes a small model from scratch, no help from the agent; findings become feedback). Optional: a GitHub release from `release-notes-v0.1.0.md` (publishes text: maldun's call).
3. Rerun the clean ladder when something under `src`, `tools`, `tests`, `examples`, `docs`, `containers` or the lock changes (use a clean clone with links to `third_party/` and `.venv`; append the clone's `.stages/log.jsonl` to the repository's log for the gate).
4. `goal_check` on `main`: GL1 ends with the merge; the other errors belong to `G-CONCEPT` and `G-IMPORT`.
5. The older `Accepted by` and merge items below are done.
6. A copy of `third_party/` on another disk.
7. A-57 and A-58 are done (REQ-CHK-017 and TR-A57-001 approved, REQ-SWR-014 withdrawn into REQ-SWR-007, A-55 updated and committed). Next: steps 2 to 4 of A-55 and the reverse translator (G-REVERSE). **Hardening of the core is not a goal of its own (maldun, 2026-12-22):** fix what a milestone needs and re-evaluate the core after a bigger milestone.
- `pyright` downloads Node at its first run; that download is not hash-pinned (noted in the lock header).
- **Idea, not planned:** importing parts and other objects from another `.pyoil` file does not work today (warning, then "undefined type"); see `ideas/cross-file-imports-notes.md`.
- Other sessions work in this repository: untracked `amendment-a55-*` (a draft: its derived-name rows are gone with A-57/A-58 and need an update, and it waits for the re-evaluation of the core after a bigger milestone), `staging/a55/`, `staging/poc/`, `specs/mia/` and the files in `input/` (maldun's work in progress: `snake_oil.pyoil`, the corrected copy) are not part of the commits; do not commit them with other changes.

## Earlier in the session of 2026-12-21 (first part)

**State.** Branch `goal/mvp`, 447 commits ahead of `main`, 130 not pushed to `origin/goal/mvp`; no CI. The whole goal is **verified with accepted deviations** (`verification-report-g-mvp-4.md`, signed); both of its conditions are closed in the records (B-1 by A-46, B-2 by A-49). The Verify rows of G-MVP and G-MVP.CORE are `done` (`77aefdc`). Last green run of all 11 stages: clean clone at `cab714f` (1209 fast checks, accept-pilot 51, integrate-pilot 13, smoke 18, unit-pilot 6; local and dirty, so not CI evidence).

**What this session did (amendments, all signed by maldun, installed, headings approved).**
- A-45 licence check (REQ-REP-005), A-47 its `ruff format`.
- A-46 retroactive approval of six changed protected checks (B-1).
- A-48 graph comparison of translations and OMG originals (`tools/model_graph.py --port <name>`, REQ-REF-015/016, 18 large checks).
- A-49 maldun's SysML review of the nine OMG ports (B-2); the `X` of row 7 in `manual-tests.md` stands in the wrong column (maldun: same structure).
- A-50 goal records describe the work (M-4 a to c); A-51 record of the batch approval of 2026-12-20 (M-3).
- A-52 hashes for lock file, downloads and base image, bill of materials `sbom.cdx.json`, REQ-ENV-009/010, REQ-CHK-013/014, REQ-REP-006 (M-1, part of M-7). `CITATION.cff` and `docs/ai-use.md` (M-7). Backup of `third_party/` (M-8) at `~/prog/Skills/SnakeOIL-third_party-backup-2026-12-20` (same disk). M-9: merge request, release notes and current state refreshed.

**Open, in the order I would take it (all maldun's to decide or sign).**
1. **REQ-CHK-013 is still `Draft`** (`nodes/N-5-reference-check/requirements.md`); the other four requirements of A-52 are approved. M-1 is closed in the records once it is approved and committed (`model_sync --write` afterwards, commit the three `specification.sysml` files too).
2. Medium findings still open: M-2 (evidence of REQ-REF-012 in unprotected unit tests), M-5 (code standard: constants 56, `complexipy` 15, pyright 2, ty 3), M-6 (behaviour without a requirement), M-7 rest (`quality.md`, `threat-model.md`, CI, `decomp-baseline` tag, `deploy/build.sh`, version `0.0.0`), M-4 (d) (VAL-001/VAL-002 against `test-spec.md`, Phase 7). Not done in A-52: `pip-audit` on the hashed lock.
3. CI decision (`merge_gate.py` counts only CI runs), then push, then merge `goal/mvp` into `main`.
4. `Accepted by` of the four goals, signed together at the merge: CORE, SNAKE, CORPUS, then G-MVP. No script touches those lines.
5. A copy of `third_party/` on another disk (the OMG ports exist only there, untracked).

**Careful with.**
- Commit by path, never `git commit -am`: the repository tracks the Emacs autosave file `specs/snakeoil/#requirements.md#` (modified while `requirements.md` is open), and lock files `.#requirements.md` are untracked. `specs/mia/` is untracked and not part of this project's work.
- After approving requirements in Emacs: run `python3 ~/.claude/skills/dev-workflow/scripts/model_sync.py --spec-dir specs/snakeoil --write` from the repository root (`--spec-dir .` gives a wrong package name) and commit the regenerated `specification.sysml` files with the approvals.
- Protected paths change only through staged scripts (`staging/aNN/`) that maldun runs; each amendment has a heading patch (`install-aNN-headings.sh`) to run before its main install.
- Two Gwenview windows from my session may still be open; close them if you like.

## Earlier state (2026-12-20: the whole goal verified a fourth time, report signed; B-1 and B-2 closed)

**State.** Branch `goal/mvp`. The whole goal was verified a fourth time by a fresh session: `verification-report-g-mvp-4.md` (tree `c71080b`, commit `0b7aba0`, signed `1b9b116`): **verified with accepted deviations**, on two conditions that only maldun can close, B-1 (retroactive approval of the changed protected checks, now also `651a3a7`) and B-2 (SysML review of the OMG ports); both are closed in the records (A-46, A-49, signed). 0 Blocker, 0 High, 9 Medium, 11 Low, 4 Info. The Verify rows of G-MVP and G-MVP.CORE name it (`2367428`) and stay `in progress`: the state word is maldun's to change now that both conditions are closed. No CI. Next for maldun: the Medium findings M-1 (A-52, once REQ-CHK-013 is approved), M-3 (closed by A-51), M-4 (closed by A-50 except item d), M-7 (partly: A-52), M-9 (refreshed 2026-12-21), M-8 (done: backup of `third_party/`; a copy on another disk is still yours), M-1, M-2, M-5, M-6, M-7 (go to Phase 2 or 3 when you decide) and the goal acceptances.

**Evidence of the verification (clean clone at `b8f1c65`, not CI).** Protected diff `cfad8e3..HEAD` empty; 1190 fast checks, ruff and strict mypy clean; all 10 stages pass (accept-pilot 33, integrate-pilot 13, smoke 18, unit-pilot 6 with the probe check TC-SWR-090); 14 examples byte-identical to `cfad8e3`; every A-35 reproduction I could rebuild is fixed; new probes (state machines, `connect`/`flow` ends, derivation ends) found no hidden names and no false errors. Install dry run in a copy: both scripts idempotent, then `trace_check` 0 errors and `model_sync` clean.

**Low findings of the report**
- L-1: **closed** (`f68bd34`). Two mutants of `writer/hiding.py` survived: line 305 (`type_port` against `type_attribute`) is now killed by `test_a_port_definition_and_an_attribute_definition_ask_their_own_set`; line 157 (derivation end kind) is equivalent, because the reader requires one `Original` and at least one `Derived` end. 1191 fast checks pass now.
- L-2: one Java stack trace from `tools/model_compare.py` while the stage ladder ran in parallel; not reproduced in 3 re-runs. Look again if CI shows it.
- L-3: only the large check TC-SWR-090 compares `writer/library_features.py` with the pilot (see the decision below).
- Not run by the verifier: the A-35 mutant sets, `Dump.java` and table mutants, the security and static tools (`bandit`, `semgrep`, `vulture`, `pip-audit`, `gitleaks`, `pyright`, `ty`, licences).
- Pitfall: a mutant that changes one character and is undone within the same second leaves a stale `.pyc`; delete `__pycache__` between mutants.

**Where things are**
- `src/snakeoil/writer/hiding.py`: the scopes and `captured(scope, place, ...)`; `writer/requirements.py` `report_captured`; `writer/library_features.py` is generated, do not edit by hand.
- `tools/probe_library_features.py --write` regenerates the sets from the pinned pilot (about 6 minutes, needs podman and `snakeoil-dev`); `--check` compares them (large test `tests/unit/test_library_features.py`). Run `--write` when `tools/pins.toml` moves to another pilot release, then `ruff format`.
- `tools/Dump.java`: `signature()`, `dump(e, indent, inKey)`.
- Tests: `tests/unit/test_hidden_names_a35_findings.py`, `test_library_features.py`, `test_model_compare_a35_findings.py` (large).
- Staging: `specs/snakeoil/staging/a35/` and `a36/` (install scripts, idempotent; A-35 first), already installed; `staging/install-a35-a36.sh` runs both plus the follow-up checks.
- Reports: `verification-report-a35.md`, `verification-report-a36.md`; the brief `verification-brief-a35.md` is stale (A-35 commits, a scratchpad that is gone).

**Pitfalls learned**
- The Check JVM overflows its stack over hundreds of files: the tool runs `java -Xss512m` with chunks of 400.
- `pgrep -f` or `pkill -f` with a pattern that is in your own command line kills your shell (exit 144). Find the PID with `ps -eo pid,args | grep "[p]attern"`.
- A probe of the pilot must switch the hiding rules off (`mock.patch` of `report_hidden` and `report_captured`), or the writer refuses the probe.
- A clone for `run_stages.py` needs `third_party/` and a `.venv` link, and `PYTHONPATH=<clone>/src`.
- Scratch probes of the A-36 verification: `/tmp/claude-1000/s/213902045373/scratchpad/v36/`; not durable.

**Done today (2026-12-20)** (commits in `git log`, newest first)
- Node borders closed: A-38 (code map, trust decisions), A-39 (shared helpers in `src/snakeoil/support/`), the refactoring `57455cb` (N-2 and N-3 wire their children), A-40 (`node-borders` step). `node_boundary_check`: 0 errors (was 10); `decomp_check`: 0 errors, 1 warning (N-3.1 leaf exception). All signed (`84b445e`); 1191 fast checks pass; the pilot stages were not run after the refactoring.
- A-37 installed and committed (`7199ec7`), signed (`3c6c246`): REQ-WRT-012 to 014 and REQ-CHK-012 refine REQ-STR-041 to 043 and REQ-REF-012; REQ-SWR-063 to 067 re-parented; REQ-REF-011, 013, 014 whole-node (`decomposition.yaml` step 6 decides them). `decomp-check`: 0 errors, 14 warnings.
- `architecture.sysml` rewritten (`81bb9b9`, `bb146a1`): part tree = node tree, one port def `<'IF-nnn.port'>` and connection per interface, binds for boundary ports. Picture of the tree: `architecture-tree.png`, drawn by `architecture-tree.py` (`9c30e37`); the requirement-mode renderer shows no nesting yet (prompt: `/home/maldun/prog/Lisp/requirement-mode/docs/prompt-structure-view-nesting.md`).
- All 315 Draft requirements and test requirements Approved, signatures A-31, A-33 to A-36 and the reports A-30 to A-36 (`22ce812`); A-35/A-36 test requirements installed (`6e18fe7`); slice proposals moved to `specs/snakeoil/history/` (`cc84e0a`); L-1 of the A-36 report closed (`f68bd34`).

**Waiting for maldun**
1. (done, `24946a7`) N-5 document approval and the model mirror after the A-37 approvals.
2. (done, `3c6c246`) A-37 signed in `amendment-a37-parent-links.md` and in the log entry.
3. (done) Heading states of A-29 to A-43 are `approved` in `implementation-log.md`; `spec-form` has no findings. The 12 old fragments `test-requirements-aNN` (A-22 to A-36) moved from `staging/aNN/` to `history/` as `.txt` (they are data of the install scripts, which read them there; as `.md` files `spec-form` warned about their `Status: Draft` lines).
4. (decided by signing A-37) REQ-CHK-012 stays under N-5; the amendment text still lists the N-5 or N-6 question as open. If you meant N-6: move REQ-CHK-012 into the N-6 requirements by a new amendment.
5. (done) A-38 (`04ef6e5`), A-39 (`d66ffe1`) and A-40 (`ec6d6ea`) are installed, committed and signed (`84b445e`). `node-borders` is a stage-1 step now; it needs the system python with PyYAML and `~/.claude/skills`, so it is local until CI exists.
6. (decided 2026-12-20) The generated table `writer/library_features.py` stays compared with the pilot by the large check TC-SWR-090 (about 6 minutes) only; the writer does not ask the pilot at run time. Revisit if the table drifts after a pilot update.
7. G-SNAKE is **Agreed** (`eb7589c`), but the MVP comes first (maldun, 2026-12-20): no work on G-SNAKE yet. Notes for later, all in `goals/G-SNAKE/goal.md`: OC-2 is the same model, scenarios and a **fixed seed** giving the same states and result, written so that a second implementation can be checked (Python first). Follow-up goals, only noted: (a) **termination proof** as a subgoal, a showcase of behavioural proof in both directions (the claim fails with a counterexample, a looping snake; a counter that ends the game after W*H steps without food closes the hole; then a variant proof holds); it needs the full-board transition to `over`; (b) **second implementation in Rust**, Rattle (an Anthropic research preview of 2026-12-17, x86-64 Linux, not maintained) at a later point, to check reproducibility. Still open from this item for the MVP: the review of `tests/helpers/references/` and the owner items of the sections below.
8. `goal_check` for G-MVP (2026-12-20): 134 errors. 132 are GL5, 66 requirements in the scope of two subgoals that are not frozen: **A-42** is staged (`staging/a42/`, four slices `syn`, `ref`, `srd`, `nodes`, or all with no argument): run `staging/a42/install-a42.sh`, commit, sign the entry. Then left: GL4 (G-MVP.CORPUS has not agreed to the split, `Agreement` line), GL1 (G-MVP and G-SNAKE both open; ends with G-MVP), 4 GL11 and 1 GL10 warnings. The verdict of `verification-report-a36.md` is signed; the goal tables record the Verify phase (`2367428`).
9. Run the renderer prompt in the requirement-mode project, if you want the tree drawn in Emacs.

**Stage run after A-52 (2026-12-21, clean clone at `cab714f`, not CI: the clone had a `.venv` link and `third_party/`, so the run counts as dirty).** All 11 steps pass: format, lint, types, node-borders 0 errors, unit 465, accept 723, integrate 21 (1209 fast checks), accept-pilot 51 (282 s), integrate-pilot 13 (58 s), smoke 18 (98 s), unit-pilot 6 (268 s). Before: the run at `9de6caf` (after A-48) passed with 1203 fast checks; the earlier runs are listed below it.

**Stage run after A-45 to A-48 (2026-12-20, clean clone at `9de6caf`, not CI: the clone had a `.venv` link and `third_party/`, so the run counts as dirty).** All 11 steps pass: format, lint, types, node-borders 0 errors, unit 464, accept 718, integrate 21 (1203 fast checks), accept-pilot 51 (282 s; 33 before A-48 plus the 18 large cases of the graph comparison), integrate-pilot 13 (59 s), smoke 18 (83 s), unit-pilot 6 (404 s, with TC-SWR-090). Earlier runs: `60f4eb2` (after A-47) all 11 passed with 1194 fast checks and accept-pilot 33; `8d843fd` failed only `format` (the A-45 check was not formatted, fixed by A-47); `e945edb` (refactoring) 10 steps passed.

**Installed and signed (2026-12-20).** A-42 (`01fc1fc`, signed `bef3a69`), A-43 (`e366ec9`, signed `28ac5e3`) and the heading states of A-42 and A-43 (`staging/a44`, `8dc5ad9`) are in; `spec-form` has no findings. The merge request, the release notes and `deployment/current-state.md` are brought up to date with report 4 (`52d96c8`, `10404a9`).

**A-45, the licence of the files (2026-12-20, done).** After the change to MPL-2.0 (`33b9f48`) nothing checked the licence. New REQ-REP-005 (parent HR-003, status **Approved** by maldun) and TC-REP-005 with TR-A45-001; the check is `tests/acceptance/devenv/test_licence_a45.py` (3 checks: every `.py`, `.pyoil`, `.toml`, `.java`, `.el` file of `src/`, `examples/` and `tools/` has `SPDX-License-Identifier: MPL-2.0` in its first 3 lines; the scan reports a file without it and one with another identifier; `LICENSE`, `pyproject.toml` and the README name MPL-2.0, no `COPYING`). It found 11 files without the line (`model.py`, nine files of `refcheck/`, `tools/pins.toml`); fixed in `514d14e`. Installed and signed `368c3d6`, heading `approved` `3f655d5`, requirement approved `7f1ba91`. The tests (protected, acceptance, smoke, integration, helpers; `tests/unit` partly) carry no identifier by decision of maldun; `test-spec.md` stays `Draft` as a document (an approval of the whole file was reverted, `f34c03c`). 1194 fast checks pass.

**A-48, graph comparison (2026-12-20, done).** maldun's idea for B-2: compare the models as graphs. `tools/model_graph.py` (9 unit checks) builds a graph from the pilot's dump (nodes by kind and attributes, no names; edges for ownership and references; a chain by its parts), compares by colour refinement and confirms with an exact match ("not decided" if the search is too long), and lists the names that differ between matched elements. Accepted deviations are counted edits (`tests/helpers/omg_patterns.toml`: D-16 import of `ScalarValues`, the documentation of the Flashlight port (A-18), D-7 inline, D-11 typing). It is a second step beside TC-REF-014. REQ-REF-015 and 016 (approved, frozen like REF-011 to 014), TC-REF-023 to 025, TR-A48-001; 18 large cases (the nine ports, each with one edit left out, eight planted changes, renames and order). Result on the nine OMG pairs: equal after the edits; the only differing names are package names (D-4). Signed, installed `9f4a378`, requirements approved `0969668`, heading `a1e470a`. REQ-REP-005 got a `Whole-node` line and step 1 of N-0 decides it (a `decomp_check` error of A-45 that I had missed). Later uses of the graph (integration of nodes, reverse translation, version changes) are noted in `amendment-a48-graph-comparison.md`; the code stays in `tools/` until a second use exists. For B-2 the review of the five Flashlight differences can use the same tool.

**A-52, supply chain and bill of materials (2026-12-21, installed `cab714f`; M-1 and part of M-7).** `requirements-dev.lock` lists 12 packages with 266 hashes and the image installs with `--require-hashes`; the Containerfile names the base image by digest (`06c1f157…`, the image the checks ran with); `tools/pins.toml` has `kernel_sha256` (the pilot zip) and `examples_sha256` (the uncompressed examples tar), checked by `src/snakeoil/refcheck/checksum.py` before anything is unpacked (a pin file without a value checks nothing; the committed one has both). `tools/make_sbom.py` writes `sbom.cdx.json` (CycloneDX, 15 components); `docs/ai-use.md` and `CITATION.cff` (author `alias: maldun`, `date-released` is a placeholder to set at the tag) came before it. New: REQ-ENV-009, REQ-ENV-010, REQ-CHK-013, REQ-CHK-014, REQ-REP-006, TC-ENV-009, TC-ENV-010, TC-CHK-013, TC-CHK-014, TC-REP-006, TR-A52-001; changed protected checks: TC-ENV-002 and TC-REP-004. Four of the five requirements are approved (`REQ-CHK-013` still `Draft` on disk when I wrote this: maldun to approve). `release_check`: 0 errors (was 3), warnings S2 (SPDX line in tests) and S4 (no DOI). Real files: the new code accepted the real examples archive and the real pilot zip; the image builds and has the pinned tools. Not done: `pip-audit` on the hashed lock; I did not run the new checks red against the old files. M-7 is only partly closed: no `quality.md`, `threat-model.md`, CI, `decomp-baseline` tag, `deploy/build.sh`, and `pyproject.toml` still says `0.0.0`.

**A-50, goal records (2026-12-20, done; closes M-4 a to c).** The records now say what happened: the work of CORE, SNAKE and CORPUS was done in the line `goal/mvp`, no branch `goal/mvp.snake` or `.corpus` exists. CORPUS `Agreed`; Plan, Implement, Verify `done` and Commit `in progress` for CORPUS and SNAKE; G-MVP Plan and Implement `done`, Commit `in progress`; the Agreement names read `Mal'Dun Finsterschreck`. Signed, heading patch and script installed by maldun, `87420bc`. `Accepted by` of the four goals is untouched: maldun signs them at the merge into `main`, in the order CORE, SNAKE, CORPUS, G-MVP. Open: M-4 (d) VAL-001/VAL-002 against `test-spec.md` (Phase 7); GL1 ends with the merge.

**A-51, batch approval (2026-12-20, done; closes M-3).** Record of the 315 items approved in one batch (`22ce812`: 271 requirements, 40 test requirements, 4 high-level items) for M-3; `review-log.md` is not edited. maldun signed with option 1: the batch was a deliberate approval, this entry is its record (heading approved).

**B-2 closed (2026-12-20).** A-49 (`db5fe4d`, signed) records maldun's review of the nine OMG ports in `manual-tests.md` M-A: same structure, example 1 with accepted deviations (D-7 and the others the graph check lists), nothing outside `docs/deviations.md`; the `X` of row 7 stands in the wrong column (maldun: misplaced, means same structure; the cells were left as entered). What the review rested on: `tools/model_graph.py --port <name>`, the Flashlight pictures `review/1-flashlight/7-graph-*.png` and the diagrams (the `^` marks of the translated diagrams are D-7; the 8 and 5 `^` marks of the original's tree and interconnection diagrams were not looked at). The statuses of D-4, D-5, D-8, D-9, D-13, D-14, D-15 in `docs/deviations.md` stay as they are until maldun says so. The heading patch `staging/a49/install-a49-headings.sh` is staged. The backup of `third_party/` was refreshed (1834 files, checksum equal).

**B-1 closed (2026-12-20).** A-46 (`cec0f4f`, corrected `7471c5a`) records the six changes of protected checks without an approval record (`536ae2d`, `b025adf`, `8da283b`, `48e95b3` twice, `651a3a7`) and the cut-off approval line before A-18; signed `4116c21`, heading `approved` `f91cba5`. **B-2 is open** (SysML review of the OMG ports): `manual-tests.md` is open for maldun; the table is empty. maldun looked at the Flashlight: five translated elements are extra (definition `IlluminateRegion` and its typing, import of `ScalarValues`, the documentation comment), which `docs/deviations.md` lists. Idea of maldun for an automatic second step: compare the models as graphs. A spike on the nine dump pairs of `third_party/manual-tests/review/` (script and pictures in the job's scratch folder, not kept) finds exactly those elements; it is not committed. Open: decide whether it becomes an amendment (A-48). The backup of `third_party/` (M-8) is done (2026-12-20): `~/prog/Skills/SnakeOIL-third_party-backup-2026-12-20` (390 MB, 1830 files, the checksum of all files equals the original; outside the repository, on the same disk, so no protection against a disk failure).

**Verification of the whole goal (2026-12-20):** brief `verification-brief-g-mvp-4.md`, report `verification-report-g-mvp-4.md`, signed by maldun (see State); the Verify rows of G-MVP and G-MVP.CORE name it (`2367428`) and stay `in progress` until B-1 and B-2 are closed. The stale statements it listed are corrected in the merge request, the release notes, `current-state.md` and here. Counts now: 415 commits ahead of `main`, 98 not pushed (2026-12-20).

**Open for the agent**
- Nothing is in progress. Candidates, if maldun wants them:
  - `@pytest.mark.req` markers for REQ-RQR-034, REQ-SYN-012 to 042 and the four new requirements (36 `trace_check` warnings; markers in `tests/unit` are possible, in `tests/acceptance` the file is protected).
  - The not-run parts of the A-36 verification: the A-35 mutant sets, `Dump.java` and table mutants, `bandit`, `semgrep`, `vulture`, `pip-audit`, `gitleaks`, `pyright`, `ty`, the licence check.
- Not fixed from the A-35 report: L-3 (dead rules of `hiding.py`), L-4, L-5, L-6, and the A-34 list: G-1, G-2, and the older list: M-2 (no reference for state machines and constraints), G-3, G-4, L-1, L-3 to L-6 of `verification-report-a30-a32.md`.
- The brief `verification-brief-a35.md` is stale (A-35 commits, a scratchpad that is gone). The documents `merge-request-g-mvp.md`, `release-notes-v0.1.0.md` and `deployment/current-state.md` were refreshed on 2026-12-20; the release notes still need the numbers of report 4 if wanted (for example the time for 50,000 parts: 4.9 s, not 15 s).

## Earlier start (2026-12-20: A-35 verified once, A-36 fixes its findings; superseded)

A-36 (`96e153e`) fixed the findings of `verification-report-a35.md`: `writer/library_features.py` written from the pinned pilot, one set for each place of the writer; package names and aliases; the comparison names unnamed elements by their full content and place. Verified in the section above.

## Earlier start (2026-12-16: A-34 baseline committed, fix not implemented; superseded)

**State.** Branch `goal/mvp`; the commit of this handover is the newest. No CI. **14 fast checks
fail on purpose**, and the pilot checks of TC-REF-017 too: they wait for A-34. Everything else
passed before the baseline (1079 fast). All 10 stages last passed at `ad5f46a`.

**Next step: implement A-34** (`amendment-a34-hidden-names-and-comparison.md`)
- The tried change is in `staging/a34/trial/`: from the repository root
  `git apply specs/snakeoil/staging/a34/trial/trial.patch` and
  `cp specs/snakeoil/staging/a34/trial/hiding.py src/snakeoil/writer/`.
- On a clone, with the patch: the 17 new cases, 1093 fast and 33 large acceptance checks pass;
  all examples and OMG ports translate. The other large checks and the stage ladder were not
  run with it.
- Then: run all checks and stages, CHANGELOG, log entry, commit. Then have it verified.
- maldun was asked whether to implement it, and asked for this handover first; ask again.

**Since the section below (2026-12-15 and 16)**
- A-29 (members of a usage context), A-30 (output keeps the order of the model file), A-31
  (translations compared with reference models, `tools/model_compare.py`), A-32 (hidden
  names), A-33 (`examples/snake_game.pyoil`) implemented. Licence now MPL-2.0 (`LICENSE`).
- `verification-report-a30-a32.md`: proposes A-32 and A-31 **Not verified** (H-1 to H-3, the
  reason for A-34), A-30 and the licence verified with findings. The verdict is maldun's.
  A-33, its correction and A-34 are not verified.
- Goal **G-SNAKE** proposed (`goals/G-SNAKE/goal.md`): the Snake game and the language
  extensions belong there. Explore notes `ideas/snake-goal-notes.md`; central question: does a
  model that describes behavior become a program?
- Throwaway prototype `prototype/snake/` (played and accepted by maldun), with
  `DECISIONS.md`: what the model leaves open. `python3 specs/snakeoil/prototype/snake/play.py`.

**Waiting for maldun**
- Signatures (empty `Decided by:`): the A-31, A-33 and A-34 entries of `implementation-log.md`,
  `verification-report-a30-a32.md`. Headings of signed amendments still say `proposed`.
- REQ-SWR-021, 028, 031, 034 are Approved and describe the grouping that A-30 removed; new
  texts in `amendment-a30-source-order.md`.
- (done 2026-12-20: all Approved, see the top section)
- G-SNAKE: agree the goal (`M-x requirement-agree-goal`); `goal_check` reports GL1 while G-MVP
  is open.
- Review of `tests/helpers/references/` (`rules.md` was written by the implementer, so for
  several SysML forms the references are not independent).
- From before: M-A table in `manual-tests.md` is empty; the verdicts and records listed in the
  section below, as far as they are still open.

**Open for the agent after A-34**
- Verification report: M-1 (mutants that survive in A-30 and the type names of A-32), M-2 (no
  reference for state machines and constraints), G-3, G-4, L-1, L-3 to L-6.
- `merge-request-g-mvp.md`, `release-notes-v0.1.0.md`, `deployment/current-state.md` are stale,
  also on the licence.

**Careful**
- `third_party/` (OMG ports, originals, pilot, `manual-tests/`) exists on maldun's machine only
  and is never committed. The OMG checks skip without it, and `accept-pilot` fails on a skip.
- Protected paths are changed only by maldun running a staged install script (`bash ...`;
  a `.py` patch with `python3`). After an install run
  `model_sync.py --spec-dir specs/snakeoil --write`.
- `rules.md`, the reference files and `omg_rewrites.toml` are inside `tests/helpers/`.

## Earlier start (2026-12-13, end of day: fixes verified, manual review started; superseded)

**State.** Branch `goal/mvp`, code at `144c9a3`, pushed; the commit of this handover comes on top. No CI. All 10 stages of `stages.yaml` pass locally (last run on the tree of `144c9a3`, before its commit). The check of the goal as a whole still stands at **Not verified** (`verification-report-g-mvp-3.md`: B-1, B-2, H-3, H-4 open); the verdict is maldun's.

**Done since the section below**
- The fixes of the third report were verified (`verification-report-g-mvp-3-fixes.md`, proposal *Verified with findings*); its findings N-1, N-3 to N-7 were fixed (`b52a01d`).
- `b52a01d` was verified (`verification-report-g-mvp-3-fixes-2.md`, proposal *Verified with findings*, three medium, from writing `-o` through a temporary file). Fixed in `144c9a3`: the output is written into again, a failed write puts the old content back, a closed standard output gives no traceback. **`144c9a3` is not verified by a second session.**
- Manual test sheet `manual-tests.md`. For its test M-A each of the 9 OMG examples has a check program that compares the model of the original with the model of the translation; all 9 pass.
- Explore note for the formal checks goal (TLA+, implementation experiment): `ideas/formal-checks-goal-notes.md`. Not a goal yet.

**Next, owner (maldun)**
1. M-A, the SysML review of the OMG ports (closes B-2): run `python3 third_party/manual-tests/review/<n>-<name>/check.py` and judge the listed differences; the table in `manual-tests.md` is still empty. Main question: D-1 (Flashlight, `context` is only a part definition). Seen on the way: the Flashlight port's header comment becomes a `doc` (remove it from the port file if unwanted); the OMG derivation example itself binds `r1_2 ::> req1_1`.
2. Approvals: the empty "Approved by" of the `stages.yaml` record (end of `implementation-log.md`); B-1, the retroactive record for the changed protected checks; H-3, H-4 (goal records); verdicts on the A-24 to A-27 and the two fix reports.
3. Proposed requirement texts in `implementation-log.md` (output encoding, port values, integer limit, trigger rule, `REQ-RQR-035`).
4. Decide: statements in the body of a `@port` method stay ignored? `tests/unit` as a protected path? The six questions at the end of the explore note.

**Next, agent**
- Include `144c9a3` in the next verification of G-MVP.
- Open: W-6 (a very long number in `@requirement` arguments or an action body gives a traceback), W-7 (some file name and path errors); `-o /dev/stdout >> log` empties the log before writing, as before `b52a01d`; the other items of the M-2 row; L-6; `test_doc_check` 10 older errors.
- `merge-request-g-mvp.md`, `release-notes-v0.1.0.md` and `deployment/current-state.md` predate `b52a01d` and `144c9a3`.

**Careful**
- The check programs live in `third_party/manual-tests/`, which is gitignored: they are on maldun's machine only and quote OMG (EPL-2.0) elements. Running one rewrites the files 3 to 6 of its folder. They need podman, the image `snakeoil-dev`, the pilot and the ports.
- Run the stages with `python3 ~/.claude/skills/dev-workflow/scripts/run_stages.py --stages stages.yaml` (not with `.venv/bin/python`).

## Earlier start (2026-12-13, after the third verification of G-MVP; superseded)

**State.** Branch `goal/mvp`, pushed to `origin` up to `85c9245` (2026-12-13), no CI. `verification-report-g-mvp-3.md` (brief `verification-brief-g-mvp-3.md`, verified `856526a`, `62bec52`) proposes **Not verified**. The verdict is maldun's. Since the report: H-1 (output encoding, `3e63680`), H-2 (stages for `tests/unit`, `2e311a5`) and M-1 (port defaults and values, `06d3b25`) are fixed and committed; M-2 (integers the pilot cannot read) and `trigger=None` are fixed and committed too. None of these is verified by a second session. All 10 stages pass locally.

**Next, owner (maldun)**
1. H-2: the stages `unit` and `unit-pilot` are installed (maldun, `staging/unit-stage/`; all 10 stages pass locally). `tests/unit` itself is still not a protected path: a deny rule in `.claude/settings.json` is yours to decide.
2. B-1: one retroactive approval record for the changed protected checks, or revert. B-2: a SysML-literate review of the OMG ports (OC-1).
3. H-3, H-4: goal records (CORPUS agreement, GL5) and approvals. Verdicts on the A-24 to A-27 reports.
4. Proposed requirement texts in `implementation-log.md`: output encoding ("H-1"), port values ("M-1"), integer limit ("M-2"), trigger rule (part 13), `REQ-RQR-035` (part 12).
5. Decide: should statements in the body of a `@port` method stay ignored (M-1; the thermostat examples write `raise NotImplementedError` there)?

**Next, agent:** the release documents (M-6, M-7; `handover-commit-phase.md`). Left from the report: the other items of the M-2 row (accepted with pilot warnings or silently), L-6, `test_doc_check` 10 older errors. Then a second verification of the fixes above by a fresh session.

## Earlier start (2026-12-13, after a computer crash and A-26 part 13; superseded)

**State.** Branch `goal/mvp`, nothing pushed, no CI. The crash lost nothing: the last session had ended at `b62fae7` with a clean tree. Part 13 is committed (`dad0a61`), and so is the `ruff format` layout of the three slice 8 test files (installed by maldun): `ruff format --check src tools tests` passes.

**Done:** parts 11 and 12 verified (`verification-report-a26-parts11-12.md`, proposal *Verified with findings*); P-1 to P-4 fixed test first (log "A-26, part 13"): the `trigger=` lambda drops nothing silently. 1008 fast checks pass (own run); the 50 large checks passed at `b62fae7`, not repeated after part 13.

**Commit phase:** start with `handover-commit-phase.md` (review: `review-before-commit-phase.md`; G-MVP is not ready to merge yet).

**Next**
1. **Owner (maldun):** verdicts on `verification-report-a26-a27.md` and the parts 11-12 report; proposed Texts for `REQ-RQR-035` (log part 12) and the trigger rule (log part 13); the review log entries and tags of the list below.
2. **Agent:** verify part 13 with a fresh session if wanted; then the commit phase (`CHANGELOG.md`, merge request and release notes predate A-22 to A-27; `deployment/current-state.md` is stale).

The **Careful** notes of the next section still hold.

## Earlier start (2026-12-12, after the second A-26/A-27 verification; its Next items 3 to 5 are done except the commit phase)

**State.** Branch `goal/mvp`, nothing pushed, no CI, working tree clean apart from this file. HEAD `4f6a468`.

**Done in this session**
- A-26 and A-27 verified again by a session that had not written the fixes: `verification-report-a26-a27.md` (verified `fcbbf31`, verdict proposal *Verified with findings*, no blocker, V-1 to V-9). The verdict is maldun's and is not given yet (`98026bd`).
- V-3 (a second error for a repeated part base used as a subject) and V-1 (weak checks) fixed test first (`56786e1`, log "A-26, part 11", `tests/unit/test_lost_constructs_f10.py`).
- V-4 to V-7 fixed test first (`4f6a468`, log "A-26, part 12", `tests/unit/test_lost_constructs_f11.py`). After it (own runs): 998 fast and 50 large checks pass, ruff and strict mypy on `src` and `tools` clean, `trace_check` 0 errors, the 23 examples and ports translate, `test_doc_check` 10 older errors. Parts 11 and 12 are not verified by a fresh session.
- Approvals: the batch approval `fec493f` had set more than intended. The 77 older requirements (49 in N-2.1, 28 in N-2.2) and the Status of `requirements.md` are Draft again (`8b179dc`); the 24 of A-24 to A-27 stay Approved. maldun then signed `TR-A24-001` to `003` and `TR-A25-001`, `002` (`a4e1674`). This replaces the "Draft items are signed" statement below.
- One claim of the report is wrong: under V-3 it says `v = V()` gives a second error. A valid part class gives the same error, so that is no finding.

**Next**
1. **Owner (maldun):** give the verdict on the report; decide whether the review log gets entries for the A-24 to A-27 items (the rest of V-2); tags for A-26 and A-27 if wanted.
2. **Owner (maldun):** the new Text proposed for `REQ-RQR-035` (parameter list rules of a constraint, log "A-26, part 12"; the Text is Approved and not edited).
3. **Agent:** the `trigger=` lambda of a transition drops a default, `*a` and keyword-only parameters without a message (`lambda g=1: True` is accepted); not one of the findings. TC-SRD-126 still asserts no line.
4. **Stage 0:** `ruff format` fails on three protected slice 8 test files, so `merge_gate.py` cannot pass. Stage reformatted copies with an install script for maldun.
5. **Then:** verify parts 11 and 12 with a fresh session, commit phase (`CHANGELOG.md`, merge request and release notes predate A-22 to A-27; `deployment/current-state.md` is stale).

**Careful**
- `requirement-approve-drafts` approves every Draft item of a file: in the two N-2 files that is the 77 again; in `test-requirements.md` the 25 Draft items `TR-SL5-004` to `TR-SL9-005`. Sign single items with `C-c r S`.
- V-8, GL4, GL5, `tests/unit/test_runner_concurrency.py` in no stage: left open.

**Rules that still hold:** as listed in the next section.

## Earlier start (2026-12-11, after A-26 part 10; superseded)

**State.** Branch `goal/mvp`, nothing pushed, no CI. HEAD `ffe0872` (code and docs of part 10 in `96346a6`). A-27 test requirements are installed (`911032a`); `trace_check` 0 errors, 32 warnings (older REQ-SYN markers only); `@pytest.mark.req` markers for REQ-SRD-120 to 125 and REQ-RQR-035 are in. F-A1 (low part, `V(Lamp, Lamp)`) and F-A8 (5, `docs/deviations.md`) are fixed, log entry "A-26, part 10". Evidence (agent's own runs, not verification): 960 fast pass; ruff and strict mypy on `src` and `tools` clean; the full large run (50) passed again at `fec493f` (3 min 26 s, 2026-12-11), after part 10.

**Next**
1. **Owner (maldun):** `staging/a28/install-tools-lint.sh` is run (2026-12-11; `tools` is in the steps format, lint, types; F-A6 (4) closed; `stages.yaml` is changed in the working tree, commit it). A-26 and A-27 are signed (`Decided by` in the log, headings `approved`, 2026-12-11; F-A7 a closed, tag them if you want). The Draft items are signed too (F-9 closed, 2026-12-11: 101 items in the three N-2 node files, with the older Drafts of those files, and the Status of `requirements.md`; mirrors regenerated, `trace_check` 0 errors, `model_sync --check` clean).
2. **Agent:** verify A-26/A-27 again with a fresh agent (brief: `verification-brief-a26-a27.md`); then the commit phase (`CHANGELOG.md`, merge request, release notes are drafts that predate A-22 to A-27).
3. **Left out on purpose, still open:** `@private @private` repeats lose nothing; TC-SRD-115 exempts the action in its protected code; `ruff format` fails on three protected test files; `tests/unit/test_runner_concurrency.py` is in no stage; GL4, GL5; the owner items of earlier sessions below.

**Other sessions.** A requirement-mode command that approves an amendment is requested in `/home/maldun/prog/Lisp/requirement-mode/specs/requirement-mode/patches/request-approve-amendment.md` (another session works on it); nothing in SnakeOIL waits for it.

**Rules that still hold:** protected paths (`tests/acceptance`, `tests/helpers`, `tests/smoke`, `tests/integration`, `stages.yaml`, `test-requirements.md`, `decomposition.yaml`, `plausibility.yaml`, `deferred.md`) are staged in `specs/snakeoil/staging/<name>/` with an install script that maldun runs from the repository root; scratch files go to the session scratchpad; use "maldun"; regression test first, red then green, then log; no `git stash`/`git checkout` in the working tree; Approved, Verified and Validated are set by people only; commit messages end with the Co-Authored-By line; a verifier is a fresh agent that did not write the fixes.

## Earlier start (2026-12-11, after the A-26 verification and its fixes; superseded)

**State.** Branch `goal/mvp`, nothing pushed, no CI. A-26 was verified by a fresh agent: `verification-report-a26.md` (verified `4026b46`, verdict proposal *Verified with findings*, no blocker, 2 medium and 6 low findings F-A1 to F-A8). Since then (log: A-26 parts 8 and 9, A-27): F-A1, F-A2 (code), F-A3, F-A4 (a, b, d), F-A5 (tests), F-A6 fixed test first; F-A8 docs refreshed; A-27 (proposed, not approved) splits REQ-SRD-122 into 122 to 125, words REQ-SRD-120 as "class or method of a class", adds REQ-RQR-035, with scenarios TC-SRD-127 to 130, TC-RQR-037. Evidence (agent's own runs): 959 fast pass; ruff and strict mypy on `src` and `tools` clean; the full large run (50) passes at `911032a`, after all fixes of this session.

**Next**
1. **Owner (maldun):** run `specs/snakeoil/staging/a26/install-a27-test-requirements.sh` from the repository root (protected `test-requirements.md`; until then `trace_check` has 4 errors, the four new checks have no test requirement). Approve A-26 and A-27 (heading says "proposed"; tag or record in a commit of your own, F-A7 a) and sign the Draft items of A-24 to A-27 (F-9). Decisions already taken today: action return is `None` only, the Text names entry and exit actions, REQ-SRD-122 is split.
2. **Agent after that:** `trace_check` and `req_lint` again; mark the unit tests with `@pytest.mark.req` for the new requirements (needs your OK, files under `tests/`).
3. **Open findings of `verification-report-a26.md`:** the low part of F-A1 (a repeated base of a requirement class `V(Lamp, Lamp)` gives two messages); F-A6 (4) `tools/` is in no lint stage (needs a change of the protected `stages.yaml`, stage it); F-A8 (5) `docs/deviations.md` does not mention the new errors; F-A7 (a) approval records (yours). Then verify A-26/A-27 again with a fresh agent (new brief; the old one is `verification-brief-a26.md`), then the commit phase (`CHANGELOG.md`, merge request, release notes are drafts that predate A-22 to A-27).
4. **Left out on purpose, still open:** `@private @private` repeats lose nothing; TC-SRD-115 exempts the action in its protected code; `ruff format` fails on three protected test files; `tests/unit/test_runner_concurrency.py` is in no stage; GL4, GL5; the owner items of earlier sessions below.

**Other sessions.** A requirement-mode command that approves an amendment is requested in `/home/maldun/prog/Lisp/requirement-mode/specs/requirement-mode/patches/request-approve-amendment.md` (another session works on it); nothing in SnakeOIL waits for it.

**Rules that still hold:** protected paths (`tests/acceptance`, `tests/helpers`, `tests/smoke`, `tests/integration`, `stages.yaml`, `test-requirements.md`, `decomposition.yaml`, `plausibility.yaml`, `deferred.md`) are staged in `specs/snakeoil/staging/<name>/` with an install script that maldun runs from the repository root; scratch files go to the session scratchpad; use "maldun"; regression test first, red then green, then log; no `git stash`/`git checkout` in the working tree; Approved, Verified and Validated are set by people only; commit messages end with the Co-Authored-By line; a verifier is a fresh agent that did not write the fixes.

## Earlier start (2026-12-07, after the A-26 fixes; superseded)

**State.** Branch `goal/mvp`. Fresh-agent verification of A-24, A-25, T-50, T-51 is done: `verification-report-a24-a25.md` (verified `1fd625a`, verdict proposal *Verified with findings*, no blocker, 9 findings; the report and `CHANGELOG.md` are still untracked). Amendment **A-26** (proposed, not approved; log entries "A-26" and parts 2 to 6 in `implementation-log.md`) fixes F-1 to F-7 test-first, all committed, nothing pushed: F-2 `0e33c4c` (F-1 tool and F-2), F-3 `e0c6270`, F-4 `41e0f5b`, F-5 `9eb0e9e`, F-6 `4e0ba4d`, F-7 (this commit). Evidence (agent's own runs, not verification): 922 fast and 50 large checks pass (the large run was last repeated after F-6; F-7 touched `reader/requirements.py` and `reader/states.py` and the large run is not repeated), ruff and strict mypy on `src` clean, all examples and OMG ports translate.

**What A-26 did.** F-1: `tools/no_skips.py` (a skipped check fails a stage). F-2: extra arguments of `@requirement(...)` and non-name assignment targets in a part are errors. F-3: type parameters, arguments of `@on_entry`/`@on_exit`, repeated or mis-annotated `initial`, second `subject`, guard/constraint/entry-action signatures, defaults of port members, repeated bases are errors. F-4: only the plain name or `snakeoil.<mark>` counts as a class mark (one error, not two). F-5: keyword errors name the keyword. F-6: tests for 11 of 17 mutation survivors (six are equivalent mutants). F-7 (code part): wording of two messages.

**Next**
1. Owner (maldun): (install-a26.sh done 2026-12-11: `tools/no_skips.py` is now in the step `accept-pilot` of `stages.yaml`; still to do: add a line to TR-A24-003, then F-1 is closed). Decide `staging/a26/requirement-wording-proposal.md` (changed Texts, new REQ-SRD-120, 121, REQ-RQR-034, and what REQ-RQR-033 should be); approve A-26; sign the Draft items of A-24, A-25, A-26 (F-9); the earlier owner items below stay.
2. Agent after those decisions: write the accepted requirements and scenarios (TC for each new rule; the new unit tests are free and may be promoted), regenerate mirrors (`model_sync.py --write`), run `trace_check.py` and `req_lint.py`.
3. Docs still stale (F-8): `deployment/current-state.md` (State line names slices 1 to 9 and A-21 only), the old "After T-50 ... Next" section below, "(proposed)" headings of A-24 and A-25 in `implementation-log.md`, `CHANGELOG.md` (untracked; its "Known limits" should list what is still not an error). Commit the verification report and the changelog when you want them in the history.
4. Verify A-26 with a fresh agent after approval (this session also wrote the fixes). Equivalent mutants and the decisions of the F-6 entry are listed in its log entry.
5. Not touched: F-3 items that were left (`@private @private` repeats lose nothing), TC-SRD-115 still exempts the action in its code (protected), `ruff format` of three protected test files, `tests/unit/test_runner_concurrency.py` in no stage, GL4/GL5, the owner items of earlier sessions.

**Rules that still hold:** protected paths are staged in `specs/snakeoil/staging/<name>/` with an install script; scratch files go to the session scratchpad; use "maldun"; regression test first, red then green, then log; no `git stash`/`git checkout` in the working tree.

## Earlier start (2026-12-05, after T-51, A-25)

A-25 (attribute forms of the class marks, `plan-baseline-a25`, `b36aac9`) is implemented by T-51 (`5bd67dc`): 841 fast and 50 large checks pass (agent's own runs). The open question of T-50 is closed. Still open: sign the Draft requirements of A-24 and A-25, and verify A-24, A-25, T-50 and T-51 with a fresh agent. Brief for that agent: `verification-brief-a24-a25.md`. Below: the state after T-50.

## After T-50, fixes of A-24 (superseded by the start section above; its Next list is done or moved)

**State.** Branch `goal/mvp`, HEAD at the T-50 commits (code `aafaad9`) on top of `2333d7c` (`plan-baseline-a24`). The second verification of G-MVP (`verification-report-g-mvp-2.md`, verdict proposal *Not verified*, verified `8a980e1`) found G-1 (constructs dropped without a message) and G-2 (no stage ran the large acceptance checks). A-24 addresses both; T-50 implements it (committed).

**Evidence** (agent's own runs, not verification): 830 fast and 50 large checks pass (real pilot); ruff check and strict mypy on `src` clean; stage 0 `format` fails on three protected test files (F-9, older than T-50).

**Next**
1. Owner (maldun): decide the open question in the T-50 entry of `implementation-log.md` (`@snakeoil.private` and the like are errors now, they were honored before); sign the new requirements of A-24 (Draft).
2. Verify A-24 and T-50 with a fresh agent (the drafting session also did the second verification and the implementation).
3. The other findings of both reports stay as listed below and in `verification-report-g-mvp-2.md`.

## Previous state (after amendment A-23)

**State.** Branch `goal/mvp`, HEAD `8a980e1`, tags up to `plan-baseline-a23`. Not committed: the commit-phase drafts of the ninth session (`CHANGELOG.md`, `merge-request-g-mvp.md`, `release-notes-v0.1.0.md`, `deployment/current-state.md`) and this handover. Nothing merged, tagged for release or pushed.

**Since the verification of G-MVP** (`verification-report-g-mvp.md`, verdict proposal *Not verified*, five blockers; it verified `379fc95`):

| Finding | State |
|---|---|
| F-1 classes without a base dropped | fixed (A-22, T-49) |
| F-2 OMG examples not shown | ports and pilot check added (A-22, TC-REF-010), deviations D-15, D-16; confirmation by a SysML reader still open |
| F-3 29 requirements without check, F-4 integration missing | checks, stand-ins, contract suites and TC-INT-001 to 015 added (A-23) |
| F-8 ruff findings in the examples | examples fixed (T-49); how `.pyoil` files are style-checked is not documented (open) |
| F-13, F-15 | protected checks and architecture links added (A-23) |
| F-5 to F-7, F-9 to F-12, F-14, F-16 to F-18 | open |

**Evidence** (agent's own runs, not verification): on the installed A-23 tree 771 fast and 50 large checks pass (real pilot, nine ports present); after the status commits 771 fast pass, large not re-run (only status lines, history notes, mirrors and the log changed). Ruff and strict mypy clean, `trace_check` 0 errors (31 warnings), `decomp_check --require-files` 0 errors (10 warnings), `sysml_check` 0 errors (run before installation), `goal_check` 121 errors.

**A-23 in short** (details: `implementation-log.md`). State machine requirements moved to the new nodes N-2.3 (REQ-SRD-047 to 058) and N-3.3 (REQ-SWR-030 to 036), IDs unchanged; new IF-001, 003, 005, 007, 008; REQ-STR-002 reworded to "first import"; all A-23 items Approved. Limits: the new checks could not be red first (each was shown to fail against broken copies, TR-A23-004); an integration step cannot swap one reader or writer inside a running translation (TR-A23-003). Tests were written directly by the agent.

**Next**
1. Verify G-MVP again with a fresh agent that did not see the A-22 and A-23 sessions: write `verification-brief-g-mvp-2.md` (briefs of earlier slices are templates), it writes only its report. It should recompute rather than trust this handover, and look at the A-23 checks critically (written by the same agent as the amendment).
2. Owner (maldun): F-5 retroactive amendment record; F-6 review and Status lines (259 of 423 requirement blocks and 25 of 64 test requirements are still Draft), PRT-18 and PRT-19, the truncated `Approved by: maldun, 2026-11-2`; F-7 goal records; F-9 CI; F-11 stray files (E12); F-17 back up `third_party/omg-ports/` (untracked, only on this machine); the open items of `decisions-needed.md`.
3. Agent, Phase 2 or 3 after decisions: F-10 documents, F-12 `quality.md`, F-14 unspecified behaviour, F-16 release material.
4. Before the merge: bring the commit-phase drafts up to date (their figures predate A-22 and A-23).

**Rules:** the "Rules that bit us" list in the eighth session section below still holds; `tests/integration/**`, `decomposition.yaml` and `stages.yaml` are protected too.

## Update 2026-12-05 (ninth session): commit-phase drafts

Drafted, nothing merged, tagged or pushed: `merge-request-g-mvp.md`, `release-notes-v0.1.0.md`, `CHANGELOG.md`; stale slice 9 lines in `deployment/current-state.md` and `prototype/status.md` corrected. Checks at `379fc95` as below (also 657 passed in a clean worktree). Corrections to the list below, details in the merge request draft: `goal/mvp.core` is already contained in `goal/mvp` (nothing to merge there); `Draft` Status lines are not limited to slices 4 to 9; `goal_check` has 128 errors (GL4, GL5; the 15 "frozen, but changed" are only the added `Frozen:` line); VAL-001/VAL-002 of the goal files do not match `test-spec.md`; no report verifies G-MVP as a whole; there is no CI for `merge_gate.py`.

## Eighth session state (2026-12-01)

**State.** Branch `goal/mvp`, HEAD `16150fc`, working tree clean. Slices 1 to 9 are implemented and each verified independently (reports `specs/snakeoil/verification-report-slice*.md`, `-a20-a21.md`); the A-20/A-21 re-verification and the slice 9 verification found no blocker and all their findings are fixed (regression tests in `tests/unit/test_verification_findings_slice9.py` and `test_reverification_a20_a21.py`). Evidence: 657 fast and 21 large checks (real pilot, container engine) pass; `.venv/bin/ruff check src tests`, `.venv/bin/mypy src` clean; `trace_check.py` shows only the 30 older errors; `model_sync.py` clean. Requirements of slices 4 to 9 are all `Draft`.

**What the project is.** SnakeOIL: Python dialect (`.pyoil`) that compiles into SysML v2 text; goal G-MVP with subgoals CORE (Flashlight), SNAKE (state machine) and CORPUS (six more OMG examples: training 01 to 05 and RequirementDerivationExample, all now translate and the real pilot accepts them). Read the sections below for history; the workflow is the seven-phase `dev-workflow` (plan first, test first, fresh-agent verification, the owner approves gates).

**What is left for G-MVP (all of it is the owner's, maldun; nothing is blocked on the agent):**
1. Paste PRT-18 and PRT-19 from `specs/snakeoil/prototype/proposed-prototype-test-prt18.yaml` into the protected `prototype-tests.yaml` (results are already in `prototype-results.yaml`).
2. Review the Draft requirements of slices 4 to 9 in batches (`req_review.py`), then set the Status lines; log approvals (`req_review.py mark ... --by maldun`).
3. `decisions-needed.md`: E10 (D-13), E11 (sign GL4, GL5 scope of the slice 8 and 9 requirements), E12 (housekeeping), section F (slice 9 forms, D-14); also confirm D-4, D-5, D-7 to D-9, and complete the truncated line `Approved by: maldun, 2026-11-2` in `implementation-log.md`.
4. The goal acceptance of G-MVP.CORPUS, G-MVP.SNAKE (branch name, baseline), then the commit phase: merge `goal/mvp.core` into `goal/mvp`, then into `main`, tag a version (the owner merges; `commit-phase` skill; `goal_check.py --parent-ref` before a subgoal merge).
5. Optional cleanups the verifiers left: `ruff format` of three slice 8 test files and `Example:` lines in some protected test docstrings (protected: staged by the agent, installed by the owner), requirement groups over 10 items.

**If you are an agent continuing:** do not start new slices without the owner. Useful work that needs no decision: prepare the commit-phase material (merge request draft, changelog, release notes; see `merge-request-g-mvp-core.md` for the format used for CORE), or explore the next goal ("patterns", `ideas/patterns-goal-notes.md`, explore phase, after the owner answers its open decisions). Bugs found later: write the failing regression test in `tests/unit/` first, then fix; log in `implementation-log.md`.

**Rules that bit us (keep them):**
- Protected paths (`tests/acceptance`, `tests/helpers`, `tests/smoke`, `contracts/`, `test-requirements.md`, `prototype-tests.yaml`, `stages.yaml`, `.claude/**`) are denied to agent edits. Stage changes in `specs/snakeoil/staging/<name>/` with an install script; the owner runs it. A defect in an installed protected file is corrected by a staged `fix-*.sh`, never by working around the denial.
- Never `git stash` / `git checkout` in the working tree while background checks run (it once hid the working tree); use a scratch copy or `git worktree` in the scratchpad (and remove it afterwards).
- Scratch files go to the session scratchpad, not `/tmp`. Use the nickname "maldun" for the owner in documents.
- Fresh-agent verification: write a brief (`verification-brief-*.md`), spawn a general-purpose agent in the background, it writes only `verification-report-*.md`; then fix the findings test-first. Briefs of slices 5 to 9 and A-20/A-21 are in `specs/snakeoil/` as templates.
- The forms of the language by slice are in `corpus-design.md`, `slice4-design.md` to `slice6-design.md` and `docs/deviations.md` (D-1 to D-14); the code is in `src/snakeoil/` (`vocabulary.py`, `model.py` = IF-002 v8, `reader/`, `writer/`, `translate.py`, `refcheck/`).

**Slice 9 in one paragraph.** Forms: `class R(Requirement)`, `class D(Derivation)` with `Original[R]` / `Derived[R]`, `x = T(a=A())` (keywords are nested usages), `@usage class C(Part)` with `x = ref(x)`, `r = satisfy(R, by="x.a")` and a call `D(end=r, ...)` (bare = anonymous). Written as `requirement def`, `#derivation connection def`, `part x : T {...}`, `ref :>> x;`, `satisfy requirement`, `#derivation connection : D { end e ::> r; }` plus `private import RequirementDerivation::*;`. Code: `reader/derivations.py`, `writer/derivations.py`. Accepted limits (REQ-SRD-105): the type of a declaration is not compared with the end's type. A plain function call at module level is still only a warning.

Updated 2026-12-01 (eighth session: T-43 done; slice 9 (RequirementDerivationExample) planned, implemented (T-44 to T-48), verified with findings and the findings fixed, see "Eighth session"; seventh session: the slice 8 findings are worked off. Amendment A-20 approved and installed, T-42 fixed F-1 to F-4, F-6 and F-10; amendment A-21 (docstrings of all elements, IF-002 v7) approved and installed, **T-43 done 2026-12-01, all checks green**). See "Seventh session" below. Earlier: slice 8 implemented and verified with findings in the sixth session (`verification-report-slice8.md`; `handover-after-verification-slice8.md` is the older short version, superseded by this file); slice 7 2026-11-29; slice 6 2026-11-28. Every open decision is in `specs/snakeoil/decisions-needed.md` (section E for slice 8). Read this first, then `specs/snakeoil/plan.md` and `implementation-log.md`.

## What the project is

SnakeOIL is a Python dialect for modeling that compiles into SysML v2 textual notation (`.pyoil` files in, `.sysml` out). The aim: models precise enough that a coding agent can implement the program from them, and as much formal checking as possible. Concept: `input/Concept.md`. License: LGPL-3.0-or-later (`COPYING.LESSER`, GPL text in `COPYING`). Owner: maldun.

## Where things stand

| Goal | State |
|---|---|
| G-MVP (iteration goal), subgoals G-MVP.CORE, G-MVP.SNAKE, G-MVP.CORPUS | CORE and SNAKE agreed 2026-11-16; **CORPUS agreement pending (owner; `goal_check` reports GL4 until then)** |
| G-MVP.CORE: structure, requirements, diagnostics, Flashlight | Slices 1 to 4 implemented and verified independently (reports `verification-report-slice1..4.md`, `verification-report-slice4-fixes.md` (verdict proposed Verified, V-1 and V-2 closed), `-a07.md`, `-amendments-a04-a06.md`). **Slice 5 (Flashlight actions) is implemented and verified with findings** (see below) |
| G-MVP.SNAKE: states, transitions, guards, the Snake model | Slice 6 implemented (T-29 to T-33) and verified with findings (F-1 to F-3, F-5, F-7 fixed); baseline commit and goal acceptance open |
| G-MVP.CORPUS: six further OMG examples (FR-10) | **Slice 9 (derivation forms) implemented and verified with findings (2026-12-01); only the goal acceptance is open.** Slice 7 (structure forms, OMG training 02 to 05) implemented (T-34 to T-38) and verified with findings; slice 8 (packages, imports, aliases, comments, documentation: OMG training 01) implemented (T-39 to T-41) and verified with findings; slice 9 (RequirementDerivationExample) and the goal acceptance not started. The owner agreed to the goal in chat 2026-11-29 but has not signed the goal file (`goal_check` GL4) |

Slice numbering (confirmed by the owner 2026-11-25): 4 = Flashlight structure, 5 = Flashlight actions (`action`, `perform`, `succession flow`), 6 = Snake.

What `translate` does today: reads a `.pyoil` model (parts, attributes, ports in several forms, attribute and port definitions, typed and conjugated ports, nested part usages, interfaces via `connect`, unit types, requirement classes with prose and constraints) and writes SysML v2 text that the real OMG pilot accepts. Actions (definitions, usages, parameters, succession flows, performs) are translated too (slice 5), and state machines (slice 6: `state def` with a `ref` to the subject, states, entry and exit actions, transitions with a condition).

Slice 4 (structure half of Flashlight): library names `Attribute`, `PortDef`, `Conjugate[P]`, `Interface`, `connect` (T-19), reader (T-20, T-21), writer (T-22), translate and the Flashlight port (T-23). Forms and deviations: `slice4-design.md`, `docs/deviations.md` (D-1 to D-5; D-4 and D-5 were added by me, confirm them). `Conjugate[...]` stays (owner decision, mypy rejects `~P`). Amendment A-10: TC-SWR-018 expects `out 'state' : String;` because `state` is a SysML keyword.

Evidence (my own runs at `3a4c794`): 394 fast tests pass; the 10 large checks pass against the real pilot (including SMOKE-TRN-002 and TC-REF-004 with the Flashlight structure port in `third_party/omg-ports/`, untracked). Ruff and strict mypy clean. The slice 4 fixes (`tests/unit/test_verification_findings_slice4.py`, `test_f6_decisions_slice4.py`) were written by me and are not yet verified independently. Amendment A-11 (owner approved 2026-11-25) put the F-6 behavior into the requirements (REQ-SRD-018, 020, 023 to 028, REQ-SWR-008, 019; TC-SRD-023 to 029, TC-SWR-023); the requirements stay `Draft`. Trace check: 39 errors, 41 warnings, all older gaps (BEH, DGN, REF, REP, STR-001..010, SYN, and TR-SL4-001/002 whose group names are missing in the protected `test-requirements.md` Groups table).

## Slice 5 (Flashlight actions): implemented, verified with findings

Written 2026-11-28. T-24 to T-28 are implemented on `goal/mvp` (`55cc1d2`, `488b94f`, `b8f30cf`, `d72d707`, `9e53d74`); plan in `plan.md` (Slice 5), design in `slice5-design.md`, deviations D-7 to D-9 in `docs/deviations.md`. The protected checks were installed by the owner (`98bcec7`, tag `plan-baseline-slice5`, set after the implementation, so it marks the installed checks, not a red baseline); amendment A-12 (`Interface.perform`, IF-002 v3) is approved. The whole Flashlight port (`third_party/omg-ports/flashlight.pyoil`, untracked) translates and the real pilot accepts it.

Forms: `class X(Action)` is `action def`, `x = X()` is the usage `perform` paths need; nested `class A(Action)` is a nested action; `p: Param[Out, T]` or bare `In`/`Out`; `f = flow(A.p, B.q)`; `perform(u.A, p=port.feature)  # noqa: F821` as a statement in a part (D-8); `connect(X.p, Y.q, perform=u.f)`. Code: `reader/actions.py`, `writer/actions.py`, `vocabulary.py`, IF-002 v3 in `model.py`.

Independent verification (fresh agent, 2026-11-27, verified commit 6697b96): `verification-report-slice5.md`, verdict proposal **Verified with findings**. All acceptance checks green (423 fast, 12 large). Findings fixed after the report with regression tests first (`tests/unit/test_verification_findings_slice5.py`): F-1 (usage names in performs), F-2 (repeated keywords), F-3 (usage against package definitions is an error), F-4 (reserved names of action members warn), F-5 (a part class is no parameter type), F-7 (documents). Fast suite 430 passed. **Open for the owner:** F-3 to F-5 behavior needs wording in the requirements (amendments A-13 to A-15 in `implementation-log.md`, approved by maldun 2026-11-28; wording applied in REQ-SWR-012, REQ-SWR-029, REQ-SRD-004, REQ-SRD-031, REQ-SRD-032, REQ-SRD-038, scenarios TC-SWR-032, TC-SWR-033, TC-SRD-042 to 046; these items come back in the review); F-6 (test requirements for the unit-level TC ids of slice 5, `satisfy` link of REQ-SRD-041, mirror `specification.sysml` stale, PRT-09 stale after requirement changes); F-8 (behavior only the code defines, to be written into requirements or the log); O-1 (a bare scalar part member `q: float` is written `part q : Real` and the pilot rejects it; predates slice 5). The Status lines of the slice 5 requirements are for people to set.

Prototype tests: PRT-09, PRT-10, PRT-11 are run and recorded; PRT-01..08 were re-run on 2026-11-27 (results and fingerprints in `prototype-results.yaml`), and their declaration is **proposed** in `specs/snakeoil/prototype/proposed-prototype-tests-prt01-08.yaml`: the owner pastes it into `prototype-tests.yaml` (which now holds only PRT-09) and fills in the waivers (`decided_by`, `decided`). Review of the slice 5 scenarios and TR-SL5-001..003 is logged (`3491f7d`).

## Slice 6 (Snake): implemented, verified with findings, fixes done

Written 2026-11-28. T-29 to T-33 are implemented on `goal/mvp` (`cb6a229`, `53e560c`, `853d4c5`; the work stayed on `goal/mvp` by decision of maldun, the goal file of G-MVP.SNAKE still names `goal/mvp.snake`). Plan: `plan.md` section "Slice 6"; design: `slice6-design.md`.

**What exists.** Forms: `class GameFlow(StateMachine)` with `subject = SnakeGame`; nested `class Idle(State)` with `initial = True` (or `initial: bool = True`); `@on_entry` / `@on_exit` methods in a state (at most one of each); `@transition(Idle, Running, trigger=lambda g: ...)` on a machine method whose single `return` is the guard; **each such method carries `@staticmethod` below the decorator** (strict mypy rejects a method without `self`; D-10). Guards read typed attributes of the subject (a guard comparing a port with a string fails strict mypy, so `key_in` is `attribute[str]`). The SysML has `state def` with `ref <subject> : <Part>;` (A-16), `entry; then <initial>;`, states, `entry action x; // body`, `transition t first a if cond then b;` (trigger and guard joined with `and`). Code: `vocabulary.py`, `model.py` (IF-002 v4), `reader/states.py`, `writer/states.py`, collisions and reserved names in `writer/structure.py`. Example: `examples/snake.pyoil` (translates to `tests/helpers/golden/snake.sysml`, accepted by the real pilot, PRT-12).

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

**Staged 2026-11-29 (third session):** red acceptance tests of slice 7 in `specs/snakeoil/staging/slice7/` (contract v5, vocabulary, reader, writer, translate, smoke, five golden files accepted by the real pilot, `install-slice7.sh` which copies them into `tests/`); the four examples `examples/corpus_*.pyoil` are written (free files, not yet type-checked: the vocabulary does not exist). Decisions inside them: field order and defaults of IF-002 v5 as in `if-002-v5-proposal.md` (multiplicity 1 to 1 = none written, so an explicit `Literal[1]` is not distinguished), an empty part ends with `;`, reader errors are asserted by line and by the names in the message, not by wording.

**Next for the agent (slice 7), done 2026-11-29 (kept for the record):** the owner steps first (see `decisions-needed.md`: reinstall script, TR-SL7 and IF-002 v5 patch scripts, baseline tag `plan-baseline-slice7`); then the review batches of the slice 7 requirements (marking is yours); then the open findings F-4 to F-6 and F-10 to F-12 of `verification-report-slice7.md` as you decide; then plan slice 8 (training 01 and the requirement derivation example). T-34 to T-38 are done (`plan.md`); the examples `examples/corpus_*.pyoil` and the verification are described in the report.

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

**What exists.** Forms: `from snakeoil.lib.isq import TorqueValue` and `from snakeoil.lib import isq` (then `isq.TorqueValue`; module table `isq` to `ISQ`, `scalar_values` to `ScalarValues`), `public_import(...)` for a public import, `Car = Automobile` (alias, written `alias Car for Automobile;`, D-13 proposed), `comment("...")` unnamed or `Name = comment("...", about=X)`, docstrings of part, attribute and port definitions and of the module as `doc` (A-18: nine older goldens gained `doc` blocks), `@private` / `@public` on definitions. Code: `vocabulary.py`, `lib/isq.py`, `lib/scalar_values.py`, `reader/packages.py`, `writer/packages.py`, IF-002 v6 in `model.py`. Examples: `examples/corpus_packages.pyoil`, `corpus_comments.pyoil`, `corpus_documentation.pyoil` (goldens in `tests/helpers/golden/`, accepted by the real pilot, SMOKE-TRN-006). Protected checks installed by maldun (`fe5fd27`, tag `plan-baseline-slice8`), A-19 corrections installed (`4869586`).

**Specification.** REQ-SYN-030..037, REQ-STR-028..034, REQ-REF-008, REQ-LIB-030..033, REQ-RDR-015, REQ-SRD-071..086, REQ-WRT-010, REQ-SWR-044..053 (all `Draft`, review batches not logged); scenarios TC-LIB-030..033, TC-RDR-015, TC-SRD-071..086, TC-SWR-048..057, TC-WRT-010, TC-TRN-008, TC-REF-008, SMOKE-TRN-006; TR-SL8-001..006.

**Independent verification** (fresh agent, `verification-report-slice8.md`, `d4b93c6`): verdict proposal Verified with findings; 578 fast, 20 large, mypy clean, ruff 2 findings in protected tests (F-10). Findings: F-7 (mirror, approval of A-18/A-19) and F-9 (stale documents) fixed 2026-11-30; F-1 to F-4, F-6 and F-10 fixed by A-20 and T-42; the docstring part of F-3 is A-21 / T-43 (see "Seventh session"); F-8 (GL4, GL5, G7, review batches, Status lines) is the owner's (E11). Decisions: `decisions-needed.md`, section E. The probe models and mutation scripts of the verifier are kept in `.stages/verification-slice8-probes/` (untracked, ignored).

## Seventh session (2026-11-30): A-20, T-42, A-21

**A-20** (slice 8 findings, decided by maldun as E3 to E9 of `decisions-needed.md`; an alias before its target is an error). New Draft requirements REQ-SRD-087..094 and REQ-SWR-054, widened REQ-SRD-073, 077, 078, 079, REQ-SWR-047, 050; scenarios TC-SRD-087..098, TC-SWR-058, 059. Proposed `45588d0`, approved and installed by maldun (`f430de3`, tag `plan-baseline-a20`; staging in `staging/a20/`).

**T-42 done** (`e57400b`): `lib/__init__.py` `library_members(module)` reads the classes and type aliases of a stub as syntax; `reader/packages.py` checks library members (import and `<alias>.<name>`), one set of taken names (definitions, imports, aliases, named comments), "defined later (line N)" for alias targets and `about=`, warning on a second doc of an alias, error for any other qualified form (`isq.A.b`); `reader/structure.py` warns about strings after the first statement of the module or a class body (not in requirement classes), warns about foreign and relative imports (`snakeoil`, `typing`, `__future__` are silent), reports an alias used as a type or base, `@private`/`@public` on a nested part class and both marks on one class. The unprotected unit test `tests/unit/test_f6_decisions_slice4.py` now uses `import typing` instead of `import os`. At `e57400b`: 597 fast, 20 large, ruff and strict mypy clean, `trace_check` 30 errors (all older). Unspecified behavior logged for review (end of the T-42 log entry).

**A-21** (E5: docstrings of unit types, nested parts, actions, nested actions, state machines and states are written as `doc`). Widened REQ-SRD-080 and REQ-SWR-049 (no new requirement), IF-002 v7 (`doc: list[str]`, default empty, last field of the six types), scenarios TC-SRD-099, TC-SWR-060, TR-SL8-007 (changed goldens differ by doc blocks only). Proposed `731118f`, approved and installed by maldun (`e32e626`, tag `plan-baseline-a21`; staging in `staging/a21/`). The four amended goldens (`thermostat`, `thermostat_structure`: `attribute def Celsius :> Real { doc /* ... */ }`; `lamp_actions`: Illuminate; `snake`: GameFlow, doc before `ref`) and the text of TC-SWR-060 were accepted by the real pilot.

**State now (after T-43):** 605 fast and 20 large pass. Before T-43: 24 failed, 581 passed. The red checks are exactly those of A-21: `test_if_002_v7.py` (6), the field lists in `test_if_002_slice4/5/6.py`, `test_if_002_structure_model.py` (stand-in and reader), `test_read_structure_a21.py`, `test_write_structure_a21.py`, the golden comparisons of TC-TRN-001, 005, 006, TC-RQT-002, TC-WRT-004, 007, 008, TC-SWR-011 and the stand-in model checks TC-WRT-001, 002, 005 (the mocks now pass `doc=` to `UnitType`).

**T-43 done 2026-12-01 (see implementation-log); was the next task:** (`plan.md`). A throwaway implementation made all of them green in a scratch copy, so the recipe is known:
- `model.py`: `doc: list[str] = field(default_factory=list)` as the last field of UnitType, NestedPart, ActionDef, NestedAction, StateMachineDef, StateDef.
- Readers: pass `doc_lines(ast.get_docstring(node, clean=False))` (from `reader/packages.py`) at the six constructions: `reader/structure.py` (UnitType, NestedPart: `self.documentation(node)`), `reader/actions.py` (ActionDef, NestedAction), `reader/states.py` (StateMachineDef, StateDef).
- Writers (`doc_block` from `writer/packages.py`): `writer/structure.py` `unit_type` (a body only when there is documentation) and the NestedPart branch of `member_lines` (doc first); `writer/actions.py` `_nested` and `action_block`; `writer/states.py` `_state` (`state x;` only without actions and documentation) and `state_machine_block` (doc right after the head, before `ref`).
- Adjust the unprotected `tests/unit/test_behavior_scenarios.py` TC-BEH-002: it expects `ref` as the first line of the machine body (now the second in the Snake model).
- Green when: whole suite, `-m large`, strict mypy, ruff; then a log entry, update `prototype/status.md` and `deployment/current-state.md`.

After T-43: the owner items E10 (D-13), E11 (GL4, GL5 scope of slice 8, review batches, Status lines), E12 (housekeeping), and the truncated line `Approved by: maldun, 2026-11-2` in `implementation-log.md` (before the A-18 entry; maldun to complete). Then slice 9 (RequirementDerivationExample) and the acceptance of G-MVP.CORPUS. A re-verification of A-20/T-42 and A-21/T-43 by a fresh agent is advisable before the goal acceptance.

## Eighth session (2026-12-01): slice 9 planned, T-43 done

T-43 is done (`6978b8a`). Slice 9 (RequirementDerivationExample) is planned: design `corpus-design.md` "Slice 9 design"; requirements REQ-SYN-038..042, REQ-STR-035..040, REQ-REF-009, REQ-LIB-034, 035, REQ-RDR-016, REQ-WRT-011, REQ-SRD-095..107, REQ-SWR-055..062 (Draft); scenarios in `test-spec.md`; `plan.md` "Slice 9" (T-44..T-48); example `examples/corpus_derivation.pyoil`; staging `staging/slice9/` (red tests, golden, `install-slice9.sh`, `patch-if-002-v8.sh`, `patch-test-requirements-slice9.sh`, `model-v8.patch`, README); PRT-18, 19 run and recorded. **Waiting for the owner (`decisions-needed.md` section F):** review, then run the install scripts and tag `plan-baseline-slice9`. **Then the agent:** T-44 (vocabulary, apply `model-v8.patch`), T-45, T-46 (reader), T-47 (writer), T-48 (translate, pilot, docs), then verification by a fresh agent. Forms: `class R(Requirement)`, `class D(Derivation)` with `Original[R]` / `Derived[R]`, `x = T(a=A())`, `@usage class C(Part)` with `ref(x)`, `satisfy(R, by="a.b")` and a call of `D(end=name, ...)`. Do not use `git stash` with long-running background checks (it hid the working tree once).

**Slice 9 result.** T-44 to T-47 (`48e95b3`..`45bedce`), golden correction `8da283b`, verification `verification-report-slice9.md` (`cab0a3c`, Verified with findings, no blocker). F-1 (a plain function call at module level stays a warning; only part classes, aliases and class-like names are read as usages), F-2 (repeated names in ends, nested usages, derivation keywords), F-3 (end with a value, `@usage` base), F-4 (f-string docstring), F-6 (survivors: quoting, doc of a derivation) are fixed with regression tests first (`tests/unit/test_verification_findings_slice9.py`); F-5 is an accepted limit written into REQ-SRD-105 (type of a declaration not compared with the end). Deviation D-14 (agent's, to be confirmed). **Open for the owner:** paste PRT-18 and PRT-19 into `prototype-tests.yaml` (F-7a); the review batches and Status lines of slice 9; GL4/GL5 (E11, F4). Then the re-verification of A-20/T-42 and A-21/T-43 (optional, advisable) and the acceptance of G-MVP.CORPUS.

**Re-verification of A-20/T-42 and A-21/T-43** (fresh agent, `verification-report-a20-a21.md`, verified `8f5057e`): Verified with findings, no blocker; slice 8 findings F-1 to F-4, F-6, F-7, F-10 confirmed fixed. New findings fixed with regression tests first (`tests/unit/test_reverification_a20_a21.py`): an alias of, or a comment about, a context or an upper-case usage is an error (the SysML name is lower case; the pilot rejected it), a comment name is compared after lowering, a definition with the name of an import is an error, an alias as the type of a derivation end is named, and pinning tests for `Ref[B]`, `Many[B]`, `Conjugate[B]`, relative imports and `*/` in doc blocks. Left as they are: three slice 8 test files not `ruff format` clean and docstrings without `Example:` in protected tests (the owner may fix them), groups over 10 items, GL4/GL5 and the other owner items. **The only step left for G-MVP.CORPUS is the owner's:** E10 to E12, F1 to F4 (`decisions-needed.md`), then the goal acceptance.

## Try it

```bash
./dev venv                  # once: .venv with Python 3.12 and the pinned tools
./dev image                 # once: development image (JDK 21 + Python 3.12), needs podman or docker
export PYTHONPATH=src
.venv/bin/python -m snakeoil translate examples/thermostat.pyoil -o /tmp/out.sysml
.venv/bin/python -m snakeoil.refcheck check /tmp/out.sysml         # real pilot: ACCEPTED or REJECTED
.venv/bin/python -m snakeoil.refcheck fetch                         # OMG examples into third_party/ (untracked, EPL-2.0)
```
The first `check` downloads the pinned pilot kernel (126 MB, release 2026-09.1) into `third_party/`. Exit codes: 0 fine, 1 the model or file has an error, 2 the tool itself failed. Details: `specs/snakeoil/deployment/current-state.md`.

## Layout

- `src/snakeoil/`: `vocabulary.py` (names a model imports), `model.py` (data classes of the contracts IF-002 and IF-006), `diagnostics.py`, `reader/` (structure and requirements, `ast` only, never executes a model), `writer/` (structure, requirements, names), `translate.py`, `refcheck/` (runs the pilot in the container).
- `examples/`: original example models (`thermostat.pyoil`, `thermostat_structure.pyoil`), shipped under our license. OMG examples are never committed.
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

See "Start here" at the top: everything left is the owner's (reviews, signatures, install of PRT-18/19, goal acceptance, the merge to `main`). The checks before the merge: `.venv/bin/ruff format --check src; .venv/bin/ruff check src tests; .venv/bin/mypy src; .venv/bin/python -m pytest -q; .venv/bin/python -m pytest -q -m large`.

Tool notes: `.venv/bin/*` is the only environment (`./dev venv` builds it); agent edits to `test-requirements.md` and other protected files are blocked, so stage them in the scratchpad for the owner. Use the nickname "maldun" for the owner in new documents.

## Pointers

`input/Concept.md`; `specs/snakeoil/top-level-spec.md` (what and why, FR/NFR); `high-level-spec.md` (technology, DR-1..6, dependencies); `goals/*/goal.md`; `prototype/rounds/01..03` (syntax sketches and risk spikes); `research.md`; `review-log.md` (who approved what); skills used: `dev-workflow`, `explore-phase`, `plan-phase`, `decomposition`, `implement-phase`, `verify-phase`.
