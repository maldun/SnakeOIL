# Verification report 3: A-86 (`connect` checks its ports) and the merge with G-BEHAVIOR.DEMAND

**Goal:** G-CONNECT.VALUE (subgoal of G-CONNECT), supervised
**Branch:** goal/connect.value @ `927defd`   **Parents of the merge:** `2c83461` (goal/connect.value), `6d986ff` (goal/behavior.demand); merge base `b63f62e`
**Earlier runs:** `verification-report-g-connect-value.md`, `verification-report-g-connect-value-2.md`; this run looks only at A-86 (part A) and the merge commit (part B).
**Date:** 2026-12-26   **Reviewers:** maldun (human, not yet), Claude Opus 5.6 (AI; signs this report as the verifier; did not implement)

Sign with: M-x requirement-sign

## Verdict
**A, amendment A-86: verified with accepted deviations.** The code does what REQ-DGN-043 and 044 say, except for one rare form of inheritance (F-19). This holds only if maldun accepts the deviations below.

**B, merge `927defd`: verified with accepted deviations for the code; two documents need a repair.** No code, test, requirement or scenario of either parent is lost or changed. But two signed plans are mixed in `plan.md` (F-20), and one of the two signed binding maps is no longer checked (F-21). Proposal: repair both before variant 3 is planned, because that work reads both files.

No finding is blocking.

Proposed by: Claude Opus 5.6, 2026-12-26.

Approved by: Mal'Dun Finsterschreck, 2026-12-26

Scope: the rest of both goals was verified earlier and was not looked at again. G-CONNECT.VALUE stays open (variant 3, formulas, VAL-005, relax checkpoint).

## Findings
| # | Part | Finding | Severity | Destination |
|---|---|---|---|---|
| F-19 | A | **With a diamond of general classes, `connect` checks the wrong port.** It refuses a right model and accepts a wrong one. Details below. | minor (rare form) | Phase 3, regression test first |
| F-20 | B | **The plans of both goals are mixed in `plan.md`.** Details below. | major (signed document; no effect on code) | document repair, seen by maldun |
| F-21 | B | **`binding_check.py` no longer checks the binding map of G-CONNECT.VALUE.** Details below. | major (a check is lost without an error) | Phase 2: one table, or the checker reads both |
| F-22 | A | TR-CON-009 "A warning is counted" applies only to TC-CON-024. TC-CON-025 and 029 count warnings since A-86 and are not listed. Their tests do what TR-CON-009 asks. A-86 itself does not name this entry. | minor | Phase 2, next amendment |
| F-23 | A | Records are missing. `review-log.md`: the approved test code of TC-CON-025 has changed since its approval (`req_review.py status` lists it as changed), and TC-CON-028 and 029 have no entry; the same kind as F-18. `prototype-tests.yaml`: REQ-DGN-043 and 044 have neither a test nor a waiver; REQ-DGN-042 has one. | minor | maldun |
| F-24 | A, B | Two planted faults are not found by any test (P-11, P-15 below). The code is right in both places. P-15 is in the hand-combined code: without the special text, the overlay would tell the user to write `bind` "at the top level", where it is an error. | minor | Phase 3, unit tests |

### F-19: diamond of general classes
```python
class G(Part):
    x: P
class K(G):
    pass
class L(G):
    x: Conjugate[P]
class A(K, L):
    pass
class B(Part):
    y: P
class Box(Part):
    a: A = A()
    b: B = B()
    l = connect(a.x, b.y)
```
- Python takes `x` of `L` (order A, K, L, G), so exactly one end is conjugated. SnakeOIL takes `x` of `G` and stops: "with neither conjugated: exactly one of the two needs Conjugate[P]", exit code 1. At `0e1d887`, before A-86, this model translated.
- With `y: Conjugate[P]` both ends are conjugated, and the model is accepted without a message.
- With `class A(L, K)` the result is right.
- If `L` has `x: Conjugate[Q]`, the error of REQ-DGN-043 comes in place of the warning of REQ-DGN-044.
- The pilot accepts the output of the two forms that translate, with a warning about the duplicate name `x`. It gives that warning for every redeclared port, also without a diamond.
- Cause: `inherited_features` in `reader/connections.py` goes depth first. It is older than A-86, and `bind` has the same fault (tried). A-86 makes it visible in `connect`.
- Way round it for a user: declare `x` again in `A`.

### F-20: `plan.md`
- The heading `# G-CONNECT.VALUE` (line 597) is followed at once by `# Plan: G-BEHAVIOR.DEMAND` (line 609). The deployment section, the task list, the tasks T-64 to T-71 and the signature of the G-CONNECT.VALUE plan (lines 615 to 727) now stand under the title of G-BEHAVIOR.DEMAND.
- The two sections "Deployment and feedback (M51)" became one list. It holds two environments, two deploy commands, two refresh cadences and two different "Slice 1" (T-64 to T-68, and T-52 and T-53). Nothing says which line belongs to which goal.
- No line of text is lost except one of the two headings.
- `handover.md` says "Both sides are kept, section by section". That is not true for this file.

### F-21: binding map
- `binding-map.md` holds two maps one after the other. `binding_check.py` reads only the first one, that of G-BEHAVIOR.DEMAND.
- It now warns "fixed but not in the binding map" for the fixed requirements of G-CONNECT.VALUE, among them REQ-DGN-043 and 044.
- Reproduction: in a clone, set the cell of REQ-DGN-043 to `open`. At `2c83461` the checker gives the error "map says open, the requirement is fixed". At `927defd` it gives only the warning that is there anyway.
- The text of both maps and both signatures are unchanged.

## Part A: amendment against the installed text
| Question | Result |
|---|---|
| Requirements, scenarios, tests against A-86 | equal: texts, rationales, parent, priority, `Verified by`, TC-CON-025, 028, 029. The entries in `test-requirements.md` are not worded in A-86 (F-22) |
| Staged patches (`57c04d8`) against the install (`3c7180c`) | applied to a clone: the same result. Only the status of the amendment and the generated mirror come on top, both made by `install.sh` |
| Approval | A-86 has a filled `Approved by` line and a date in `2e855e8`, before the staging. `f743c7e` changes only status and history of the two requirements. The repository cannot prove who typed an approval |
| Protected files since `0e1d887`, own line | `test-requirements.md`, `test_connect_omg.py`, `test_connect_problems.py`: all in A-86 |
| Specified and missing | nothing, except F-19 |
| Done and not specified | nothing that needs a requirement. The implementation log names four decisions (same port after the ends are resolved; name of the definition without its module in the error; no word about directions in the warning; an unknown end is reported alone). They fit the requirements |

**Own models.** About 75 models: conjugated and not, ends by class, nested classes, inherited and overridden ports, several general classes, definitions from imported files (singly, by module, two files deep), same-named definitions and same-named parts, `perform=`, unknown ends and ends without a value together with a wrong direction, several `connect` in one part, faults in imported files, own ports, `Port[...]` and `@port`, the overlay. All as specified, except F-19.
- An alias in an import (`from base import P as R`) is refused by an older rule; `import base as b` works.
- `Port[...]` and `@port` ports are no ends of `connect`, as before (REQ-SRD-020); the message is the old one.

**Messages.** The error says what to write. The warning names both ends and both definitions, and the modules if the names are equal. It does not say what to do; A-86 does not ask for it. Nothing was reported twice. A `connect` in a model for the overlay gives its warning once in the overlay run and once when the plain model is translated; these are two commands.

**Reference tool.** The pilot accepts the output of every model tried that gets only the warning, single and with `--together`. The 76 `.pyoil` files of `examples/`, `ideas/`, the goals, the prototypes and the OMG ports: none gets a message from A-86, and every output that existed at `0e1d887` is the same byte for byte. `ideas/my_drive.pyoil` (a copy) translates without a new message.

## Part B: the merge
| Question | Result |
|---|---|
| Files changed on one side only | equal to that side, all of them |
| Files changed on both sides (30 with the 16 conflicts) | compared line by line with both parents, and section by section. Differences: the new group numbers, new headings and the first section of `handover.md`, `overlay/run.py`, and `plan.md` (F-20) |
| Code that git merged alone (`structure.py`, `model.py`, `model_set.py`, `vocabulary.py` and others) | each holds exactly the changes of both sides |
| Protected files | every one is equal to one parent, or holds exactly both changes (`decomposition.yaml`, `test-requirements.md`; there only the group number 13 became 14) |
| Tests | 1938 collected. Six test IDs of one parent are missing; each was removed or renamed by the other parent on its own line |
| Contradictions | no doubled requirement, test requirement, amendment or task number. IF-002 v11 and the new IF-006 do not touch each other. No text refers to the old group numbers |
| Signed texts | content unchanged; place changed in `plan.md` (F-20) |

**`_unseen` and `_lost`.** Equivalent to both parents. Fourteen models were run in the overlay of all three commits: `bind` by name, by module and under an alias, a function of the model named `bind`, `comment`, `doc`, `public_import`, `limits` at the top and in a helper, a `bind` that is kept, `bind` with `comment`, requirement function, version without the decorator. The `bind` cases give the same exit code, line and text as at `2c83461`, the `limits` and requirement cases the same as at `6d986ff`, and `comment`, `doc` and `public_import` the same as in both. Where the parents differ, the merge has the stricter result: a requirement function and a version without the decorator as at `6d986ff`, a `bind` without an import as at `2c83461`.

**Both lines in one model.** A part with `bind`, a declared value, `connect` (one with the warning) and ends by class, and on it a requirement function with `assert` and `if`, a requirement class with a value, a version of it, `always`, `implies`, `limits` and `unsafe`. It was tried in one file, split over three files, and through the overlay with building code. All translate, the pilot accepts all results without a warning. The single file also passes `mypy --strict` and runs in Python. With a wrong direction and a misspelt path together, each fault is reported once.

## Planted faults
Seventeen faults in clones, each run with the unit and acceptance suites without the pilot. 14 were found, one has no effect, two were not found.

| # | Fault | Found by |
|---|---|---|
| P-1 | two conjugated ports accepted | acceptance, unit |
| P-2 | different definitions are an error | acceptance, unit |
| P-3 | same direction is only a warning | acceptance, unit |
| P-4 | definitions compared by written name | unit only |
| P-5 | check for the same port removed | acceptance, unit |
| P-6 | the same port compared by its declaration | unit only |
| P-7 | "both" and "neither" swapped in the text | unit only |
| P-8 | no warning if only one end is conjugated | acceptance, unit |
| P-9 | interface dropped at a warning | acceptance, unit |
| P-10 | interface kept after an error | not found; no effect, nothing is written after an error |
| P-11 | problem placed at the second end, not at the statement | **not found** (F-24); it shows only if the call has several lines |
| P-12 | the two definitions swapped in the warning | unit only |
| P-13 | the two ends swapped | acceptance, unit |
| P-14 | a second message for the same port | acceptance, unit |
| P-15 | overlay: `bind` gets the general text for the place | **not found** (F-24) |
| P-16 | overlay: `comment`, `doc`, `public_import` not refused | unit only |
| P-17 | overlay: `bind` not refused | unit only |

## Automated checks
Two fresh clones of `927defd`, environment of the main checkout, links to `third_party`. Local, no CI.

| Check | Result |
|---|---|
| Stage 0 and 1 | all 11 pass; unit 907 passed, acceptance 1010 passed, integration 21 passed |
| Stage 4 | all 4 pass: `accept-pilot` 61, `integrate-pilot` 13, `smoke` 18, `unit-pilot` 2 |
| `trace_check.py` | 6 errors, the same as in both parents |
| `goal_check.py` | 3177 errors (parents: 2380 and 2191). 240 of the lines are in neither parent; all are "shared requirement not frozen", because the requirements of one goal now fall into the scope of the other. The kind that maldun left open until G-CONNECT.LINK is planned |
| `binding_check.py` | 0 errors, but F-21. Also new: 50 % of the root node is fixed (warning of the tool) |
| `sysml_check.py` with the pilot parser | 0 errors, 0 warnings |
| `model_sync.py --check` | no findings |
| `req_lint.py`, all 13 files | 0 errors, no new finding |
| `decomp_check.py` | 30 errors, the same as `2c83461`; the two for REQ-DGN-043 and 044 came with A-86 and belong to F-11 |
| `test_doc_check.py` | 115 errors, none that neither parent has; A-86 adds none |
| `req_prototype_tests.py` | 0 errors; F-23 |
| `agent_config_diff.py` | no change |
| `refactor_check.py` from `0e1d887` | one error for `21ea724`, a commit of G-BEHAVIOR.DEMAND, outside this scope |
| Added lines searched for secrets, `noqa`, `skip`, `xfail` | nothing new in the code of A-86 or of the merge |
| **Not run** | gitleaks and semgrep (not installed); vulture, bandit, pip-audit, autopep8, import-linter, jscpd: `tool_env.sh` stops without gitleaks (ruff `S` is clean, the lock file is unchanged); license check; merge gate |

## Verification matrix
| Requirement | Evidence | Result |
|---|---|---|
| REQ-DGN-043 | TC-CON-028, `test_connect_ports_checked.py`, own models, P-1, P-3, P-7 | met, except F-19 |
| REQ-DGN-044 | TC-CON-025, TC-CON-029, `test_connect_ports_checked.py`, own models with the pilot, P-2, P-8, P-9, P-12 | met, except F-19 |
| REQ-SRD-020, REQ-SRD-025, REQ-SYN-016, REQ-SYN-072 (unchanged) | their tests, own models, P-5, P-14 | met |

| Test requirement | Result |
|---|---|
| TR-CON-007 (TC-CON-028) | met: each fault alone, with a good form that translates |
| TR-CON-009 (TC-CON-025, 029) | met by the tests, not listed (F-22) |
| TR-CON-010, TR-CON-011 | met; the original of the OMG example is read, not skipped |

## Proposed deviations (for maldun to accept)
| Deviation | Reason | Accepted by |
|---|---|---|
| F-19: wrong port in a diamond of general classes | rare; `x` can be declared again in the class | owner |
| F-20, F-21: `plan.md` and `binding-map.md` are repaired after this verdict | no effect on the code; to be done before variant 3 is planned | owner |
| F-22 to F-24 | no wrong result; next amendment, records and unit tests | owner |

## Not checked
- The rest of both goals, and the open findings F-8, F-9, F-12 to F-17.
- That the new tests of A-86 were red before the code: not repeated; the planted faults stand for it.
- Who typed the approvals.
- The tools named under "Not run".

## Notes for Phase 7
- `deployment/current-state.md` still names `4dce32a` as the deployed commit, with the runs of G-CONNECT.VALUE below it. That commit does not have `bind`, and no record exists for `927defd`.
- Every translation of a model with different definitions shows the warning; it cannot be turned off. Whether that disturbs in practice only users can say.
