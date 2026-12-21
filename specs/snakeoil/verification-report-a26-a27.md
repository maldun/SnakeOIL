# Verification report: amendments A-26 and A-27 (second verification, after the fixes)

**Verdict proposal: Verified with findings.** No blocker. The code fixes of F-A1, F-A2 and F-A3 work, all checks that I ran on the tests and the pilot pass, and the protected changes equal the staged scripts. Three medium findings: the new unit checks still cannot fail for the right reason for three of the new requirements (V-1), the approval records do not cover the test requirements and reach further than the amendments (V-2), and part 10 added a second error in one case (V-3). The verdict is for people (maldun). I changed no code, test, requirement or Status line.

- Reviewer: AI reviewer (Claude Sonnet 5.5), a session that wrote none of the A-26 or A-27 changes; it read `handover.md` and the brief first. 2026-12-12. Owner: maldun.
- Verified commit: `fcbbf31` on `goal/mvp` (working tree clean at the start). Range `4026b46..fcbbf31`. Nothing is pushed, there is no CI: every result is a local run, not merge-gate evidence.
- Environment: clone of HEAD with the repository's `.venv` and a copy of `third_party/`; `git worktree` of `4026b46` for same-probe comparisons; a clone without `third_party/`; podman and the real pilot. Probes, mutation script and translations are in the session scratchpad `/tmp/claude-1000/s/588477202653/scratchpad/` (`p/probe.py`, `p/probe2.py`, `p/repro.py`, `mutate.py`, `extra_muts.py`, `ex/`). The scratchpad may be cleared by a reboot.

## F-A1 to F-A8 of `verification-report-a26.md`

| Finding | Result | Evidence |
|---|---|---|
| F-A1 duplicate errors | **fixed**, one new case (V-3) | method type parameters: one error on part, nested part, async and guard methods (old: two). `V(Attribute, Attribute)`, `V(PortDef, PortDef)`, `V(State, State)`, `V(float, float)`, `V(Lamp, Lamp)` plain and attribute form: one error |
| F-A2 action annotations, weak checks | **partly** | code: fixed for entry and exit (string, dotted, `Final`, union, `int`, `-> int`, `-> bool`, `-> 'None'` each error; unannotated and `-> None` accepted). Checks: exact cases for TC-SRD-130 only; TC-SRD-127, 128, 129 and TC-RQR-037 are still `assert errors` (V-1) |
| F-A3 stale mirror | **fixed** | `model_sync --check`: 0 errors, 1414 items |
| F-A4 (a) functions with type parameters | **partly** | top-level and nested functions are silent again; a class inside a function or method is still an error, while the Rationale of REQ-SRD-120 says it gives none (V-4) |
| F-A4 (b) `@snakeoil.port` | **fixed** | "write @port, not @snakeoil.port" (the `async def` form keeps the generic message) |
| F-A4 (c) constraint rules not stated | **partly** | REQ-RQR-035 states default, return annotation and parameter annotation, not extra, keyword-only, positional-only or zero parameters (V-5) |
| F-A4 (d) message for positional-only | **partly** | actions fixed; guard and constraint keep a wrong message (V-5) |
| F-A5 mutation survivors | **partly** | killed now: methods list, async type parameters, positional `@requirement` argument, the attribute pair. Still surviving: positional-only constraint and guard, `*a` beside a parameter of an action (V-1) |
| F-A6 (1, 2) xfail, reasons | **fixed** | "skipped or xfailed" with one reason per case; without `third_party/` exit 1 |
| F-A6 (3) caller's `--junitxml` | **partly** | `--junitxml=path` is kept; `--junitxml path` (two arguments) is silently not written (probe: exit 0, no `mine.xml`) |
| F-A6 (4) `tools/` in no stage | **fixed** | `stages.yaml`, steps format, lint, types; ruff and mypy clean on `tools` |
| F-A7 (a) approval records | **partly** | see V-2 |
| F-A7 (b) split of REQ-SRD-122 | **fixed** | see "Split" below |
| F-A8 (1) `current-state.md` | **not fixed** (stale again) | says "A-26 and A-27 proposed, not approved", 959 fast checks, title "A-24 to A-26" |
| F-A8 (2) A-24, A-25 headings | **fixed** | "approved by maldun" |
| F-A8 (3) `handover.md` | **partly** | "Start here" names HEAD `ffe0872` and says `stages.yaml` is uncommitted (it is in `65d25af`) |
| F-A8 (4) `plan.md` T-50 | **fixed** | "Done when" names skipped and xfailed |
| F-A8 (5) `docs/deviations.md` | **fixed**, two rows not fully true | row "base named twice: one error" (V-3); row "type parameters of a class or method" does not say that classes inside functions are reported too (V-4) |

## Protected material

| Item | Result |
|---|---|
| `git diff 4026b46 HEAD` of `tests/acceptance`, `helpers`, `smoke`, `integration`, `decomposition.yaml`, `contracts` | **empty** |
| `stages.yaml` | three lines (`tools` in format, lint, types) |
| `test-requirements.md` | two "Applies to" lines (TC-SRD-128 to 130, TC-RQR-037) |
| Content against `staging/` | the hunks match the purpose of `install-a27-test-requirements.sh` and `install-tools-lint.sh`; I compared by reading, not by re-applying the scripts |
| Older unit tests | `f2`, `f3`: only `req` markers added |

## Re-run table

| Command | Result |
|---|---|
| `pytest -q` | **960 passed**, 50 deselected |
| `pytest -q -m large` (real pilot) | **50 passed** (238 s) |
| `ruff check src tests tools` | all checks passed |
| `ruff format --check src tests tools` | **fails**: 3 protected slice 8 test files (known). This makes the stage 0 step `format` red, so `merge_gate.py` cannot pass as long as they stay |
| `mypy --strict src tools` | no issues (37 files) |
| `translate` of 13 examples and 10 ports, `4026b46` against HEAD | all exit 0, **byte-identical** |
| `snakeoil.refcheck check` on the 23 translations | **23 accepted, 0 rejected** |
| `tools/no_skips.py tests/acceptance -m large`, clone without `third_party/` | exit 1, reasons listed |
| `trace_check.py` | 0 errors, 32 warnings |
| `req_lint.py` | new in range: REQ-SRD-120 (44 words), 125 (48), REQ-RQR-035 (40) over the 35-word limit |
| `req_graph.py` | G7 errors on REQ-SYN (known) |
| `goal_check.py` | GL4 once, GL5 120 times (known), GL11 three warnings |
| `sysml_check.py` (pilot engine) | 0 errors |
| `model_sync.py --check` | 0 errors |
| `decomp_check.py --require-files` | runs, prints the integration order |
| `test_doc_check.py` | **22 errors** (10 at the last report): the 12 new ones are in `test_lost_constructs_f8.py` (V-6) |
| `spec-form` (requirement-mode) | 5 warnings on status lines of other files, none on the amendment headings |
| Probe models, about 190, on `4026b46` and HEAD | used above and below |
| Mutations of `structure.py`, `states.py`, `requirements.py`, `no_skips.py` (full fast suite per mutant, baseline 960 green) | 38 mutants: 26 killed, 12 survived (V-1) |

Not done: `run_stages.py` as a whole, `bandit`, `vulture`, `semgrep`, `pip-audit`, license bill, `check.py`, `quality_check.py`.

## Split of REQ-SRD-122 and the new texts

REQ-SRD-122 (`initial`), 123 (second `subject`), 124 (arguments of the marks) and 125 (signatures) together hold everything the old 122 held; "or method" is back in REQ-SRD-120. I found no contradiction with REQ-SRD-027, 115, 117, 119 or REQ-RQR-030 to 034, apart from the Rationale of REQ-SRD-120 against the code (V-4). Parents and `satisfy` links are present and plausible (`structureReader`, `behaviorReader`, `requirementReader`). The `initial` once/`bool` rule is still stated in both REQ-SRD-116 and 122.

## Verification matrix

| Requirement | Check | Result |
|---|---|---|
| REQ-SRD-120 | TC-SRD-125: `f3`, `f8` | pass; `f3` asserts only "some error"; V-3, V-4 |
| REQ-SRD-121 | TC-SRD-126: `f2` | pass (line not asserted) |
| REQ-SRD-122 | TC-SRD-127: `f3` | behaviour pass (probes), **check weak** (V-1) |
| REQ-SRD-123 | TC-SRD-128: `f3` | behaviour pass, **check weak** |
| REQ-SRD-124 | TC-SRD-129: `f3` | behaviour pass, **check weak** |
| REQ-SRD-125 | TC-SRD-130: `f8`, `f9` | pass for actions; guard positional-only and `*a` beside a parameter not asserted |
| REQ-RQR-035 | TC-RQR-037: `f3`, acceptance TC-RQR-006 | behaviour pass for all four Given cases (probes), but **`-> None` has no check** and extra parameters have none |
| TR-A24-002 (complete list of problems by kind and line) | TC-SRD-126 to 129, TC-RQR-037 | **not met** |

## Findings

| ID | Severity | Requirement | Finding | Proposed destination |
|---|---|---|---|---|
| V-1 | medium | REQ-SRD-122 to 125, REQ-RQR-035, TR-A24-002 | TC-SRD-127, 128, 129 and TC-RQR-037 are covered only by `test_f3_a_construct_that_was_dropped_is_an_error`, which asserts `errors` non-empty, not count, name or line. That one parametrized test carries **six** `req` markers (120, 122 to 125, RQR-035), so each case counts as evidence for requirements it does not touch. Surviving mutants: `requirements.py` `function`: the checks for the number of arguments, `*args`, `**kwargs`, keyword-only, positional-only and `-> None` can all be removed with 960 green. `states.py`: guard positional-only; action `*a`; the positional-only branch ignoring other arguments or defaults; any constant as action return (`-> 'None'`). `no_skips.py`: exit code kept when a run both fails and skips. The `f9` guard test ends in `"'go'" in m or "go" in m`, which adds nothing | Phase 3: exact cases (count, line, name) for TC-SRD-127 to 129 and TC-RQR-037, one marker per case |
| V-2 | medium (process) | P9, TR-A24-001 to 003, TR-A25-* | (a) The amendments are signed, but `TR-A24-001` to `003` (changed by A-26 and A-27) are still **Draft**; the handover says the Draft items are signed. (b) `review-log.md` has no entry for any A-24 to A-27 requirement, scenario or test requirement that I spot-checked (REQ-SRD-109, 110, 116, 120, 125, REQ-RQR-030, 035, TC-SRD-125, TR-A24-002). (c) The batch `fec493f` set 101 items to Approved: 24 of A-24 to A-27 and **77 older ones** (49 in N-2.1, e.g. from REQ-SRD-059; 28 in N-2.2, from REQ-RQR-001), with only "Approved in batch" as history. No tag for A-26 or A-27 | maldun: confirm the 77 older items were meant, decide the TR statuses, log the review or say that the batch replaces it |
| V-3 | medium | REQ-SRD-120 | **New since `4026b46`** (part 10, `classify` returns "bad"): a part class with a repeated base used as a requirement subject now gives two errors. Repro: `class V(Lamp, Lamp): pass`, then `@requirement(id="R") class Low: subject = V; constraint = lambda v: True` gives "'V' names a base class more than once" and "undefined type 'V'" (old: the first only). Used as a member (`v = V()`) there is a second error in both versions | Phase 3: regression test first |
| V-4 | low | REQ-SRD-120, REQ-SRD-027 | `def f(): class B[T]: pass` (and a class inside a method) is an error "'B' has type parameters". The Rationale says classes inside functions are not read and give no error; `type_parameters` walks the whole tree. No test has this case | Phase 3 (or change the Rationale) |
| V-5 | low | REQ-SRD-125, REQ-RQR-035 | Messages and texts: a guard `def go(a, /, lamp)` says "has a default value"; a constraint `(a, /, lamp: Lamp)` says "a parameter with a default"; `def go(lamp, /)` says "exactly one parameter is needed", against the Rationale of 125 which gives only that other message to actions. REQ-RQR-035 does not state the rules for extra, keyword-only, positional-only or missing parameters that the code has. A lambda constraint with a default (`lambda lamp=1: ...`) is accepted and the default dropped (also at `4026b46`) | Phase 2 wording, Phase 3 messages |
| V-6 | low | M31 / test docs | `test_lost_constructs_f8.py`: 12 `test_doc_check` errors (no docstring, no `Example:`, no Given/When/Then) | Phase 3 |
| V-7 | low | TR-A24-003 | `no_skips.py --junitxml path` (two-argument form, also `--junit-xml`) is replaced without a message | Phase 3 |
| V-8 | low | REQ-SRD-120 | A repeated base of a nested part, action, nested action, machine or nested state gives "must derive from X only", which does not name the repetition; a nested state `class Off(State, State)` also gives "no initial state" (both as at `4026b46`) | backlog |
| V-9 | low | docs | `current-state.md` (State, Date, title) and `handover.md` stale (table above). `CHANGELOG.md` predates A-22 to A-27: "Added" and "Changed" say nothing about the constructs that are errors since A-24; only "Known limits" mentions A-26. The merge request and release notes drafts are older still | commit phase |

## The points the brief left open

- `@private @private` and `@on_entry @on_entry` lose nothing: I agree to leave them.
- TC-SRD-115 exempting the action: fine for now, `test_lost_constructs_f5.py` covers the action.
- `ruff format` of three protected files: **I do not agree that it can wait**, it keeps stage 0 red and so blocks the merge gate. Stage the reformatted files for maldun.
- `tests/unit/test_runner_concurrency.py` in no stage: it runs in my `pytest -q`; a stage for `tests/unit` would be better, outside A-26.
- GL4, GL5: owner items, unchanged.

## Suggested order

V-3 and V-1 test first, then V-4, V-5, V-7, V-6; the owner decides V-2 and stages the `ruff format` change; then the commit phase (V-9).
