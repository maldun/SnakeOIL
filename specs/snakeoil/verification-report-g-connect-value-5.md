# Verification report 5: fixes to report 4, and A-89

**Goal:** G-CONNECT.VALUE (subgoal of G-CONNECT), supervised
**Branch:** goal/connect.value @ `337956d`   **Reviewed:** the commits after `ebcb2f0` (`f1368cb` to `337956d`)
**Earlier runs:** `verification-report-g-connect-value.md`, `-2.md` to `-4.md`. This is a short run: only the fixes and A-89.
**Date:** 2026-12-27   **Reviewers:** maldun (human, not yet), Claude Opus 5.6 (AI; signs this report as the verifier; did not write the code, the tests or report 4)

Sign with: M-x requirement-sign

## Verdict
**Proposed: verified with accepted deviations.**
- F-25, F-26, F-27 and F-30 to F-33 are closed. Both blocking findings of report 4 (F-25, F-26) are gone.
- All 15 stages pass in a clean clone. No model file in the repository translates differently than before.
- One new finding should be fixed soon: F-35, a wrong warning for relations that are right. The SysML text is correct there.
- F-28 and F-29 are unchanged; F-34 is unchanged and has grown a little. F-36 to F-38 are minor.

Proposed by: Claude Opus 5.6, 2026-12-27.

Approved by: Mal'Dun Finsterschreck, 2026-12-27

## Findings of report 4
| # | State | Evidence (own models) |
|---|---|---|
| F-25 | **closed** | In a `@usage` class each of these is one error at its line, with no output: a method (also with a faulty body), a named and a bare call, wrong arguments, `Expression`, and the `snakeoil.` forms. Two faults give two errors. |
| F-26 | **closed** | `result`, `portions`, `predecessors`, `snapshots`, `self`, `this`, `localClock` are errors in a relation; also inherited, inside a nested expression, and through a local name. Free, and accepted by the pilot: `a.result`, a relation called `result`, a formula at a declaration. The list has 64 names. The 45 names that only the lists of other places have were tried in one relation each: the pilot resolves all of them to the attribute, so none is missing from that group. |
| F-27 | **closed** | The docstring is written as `doc` in the constraint. Tried with the pilot: several paragraphs, `*/` in the text, unicode, a quoted name, `if`/`assert` bodies; no error, no warning. An empty docstring writes nothing. |
| F-30 | **closed** | A number or a text as relation is an error, also as a branch, under `always(...)`, and as a path (`g.m.t`). |
| F-31 | **closed** | Text in arithmetic, a wrong condition, branches of two kinds: each is an error. |
| F-32 | **closed**, but see F-35 | `True` is an error, `False` a warning, in both forms. |
| F-33 | **closed** | The ten faults were planted again, one at a time: all ten are found now. |
| F-28 | unchanged | `ac = assert_constraint` inside `make`, or `vocabulary.assert_constraint(...)`: exit code 0, and the relation is missing from the class. Only for a call without a name; with `r = ...` the overlay stops, with another message. |
| F-29 | unchanged | A call in the body of a `@port` method: no message. A call in a helper function, or `@assert_constraint` on an `async def` of the module: only the general warning. |
| F-34 | unchanged, larger | `prototype-tests.yaml` and `review-log.md` have no entry for REQ-DGN-051 either; `goal.md` still calls variant 3 not planned; a path to a relation is still called a "port"; `decomp_check.py` has 46 errors (45 before, the new one is REQ-DGN-051). |

## New findings
| # | Finding | Severity | Destination |
|---|---|---|---|
| F-35 | **"The relation 'r' can never hold" is said of relations that can hold.** Details below. | major | Phase 3, regression test first |
| F-36 | The interface document `contracts/IF-002-structure-model.md` is still v11. `AssertConstraint`, `AttributeDef.formula` (v12) and `doc` (v13) are missing. Report 4 overlooked this for v12. Same kind as F-7. | minor | Phase 3, documents |
| F-37 | Six planted faults in the new code are found by no test, see below. The code does the right thing in all but the one of F-35. | minor (tests) | Phase 3, unit tests |
| F-38 | Records and small things, see below. | minor | maldun, next amendment |

### F-35: a wrong warning
```python
assert_constraint(lambda g: implies(g.open, False))            # holds when not open
assert_constraint(lambda g: False if g.open else g.speed > 1.0)  # holds when speed > 1

@assert_constraint
def r(self) -> bool:
    if self.open:
        assert False                                           # holds when not open
    return True
```
- Each is written correctly, with exit code 0, and gets the warning "the relation 'r' can never hold". That is false.
- Cause: `is_false` was made for REQ-DGN-017, "has the constant False as a **possible** result". REQ-DGN-051 says "**constantly** false".
- The warning is new with A-89; before, these models had no message.
- Suggestion: warn as REQ-DGN-017 does ("fails in this case"), or only for a relation that is false in every case. The first needs a word in REQ-DGN-051.

### F-37: planted faults
Fourteen faults in the code of the fixes and of A-89, beside the ten of F-33. Eight are found. Not found, with both suites without the pilot:

| Fault | Behaviour today |
|---|---|
| condition of `a if c else b` not checked (the test uses an `if` statement, which is another path) | right |
| `-x` of a text or a truth value not refused | right |
| kind of `a if c else b` forgotten, so `g.speed if g.open else 1.0` passes as relation | right |
| `True and True` not refused as a relation | right |
| "can never hold" also for a declared truth value `False` | right |
| no warning for `implies(a, False)` | F-35 |

### F-38: records and small things
- `CHANGELOG.md` says nothing of the names refused in a relation, the new errors and the `doc`. The entry for A-88 is there.
- The rationale of REQ-SWR-067 lists the places of library names; "relation" is not among them.
- `amendment-a89-formula-faults.md`: the title begins with a stray `h * `, and the text still says "Status: proposed". The signature is there.
- A name of F-26 that occurs twice in one relation gives the same error twice.
- `goals/G-MVP/goal.md` has no entry for the change of REQ-SRD-080, see the next section.

## Protected material
| Question | Result |
|---|---|
| Protected files changed since `ebcb2f0` | only in `862aa28`: `test-requirements.md`, two new test files, and `test_if_002_v12.py`. `stages.yaml`, `decomposition.yaml`, `plausibility.yaml`, `deferred.md`, `.claude`, helpers, smoke and integration tests, tool configuration and lock file: unchanged |
| Amendment | A-89, signed in `a6e6b55`, before the staging (`0cc65d5`) and the installation. The repository cannot prove who typed an approval |
| Install repeated in a clone of `0cc65d5` | the same as `862aa28`, except status and history of REQ-DGN-051 |
| `test_if_002_v12.py` | one field more and its default; not weaker; named in A-89 |
| Removed unit test | the warning of F-27, in `4eb995d`; TC-CON-040 replaces it, as the log says |
| `skip`, `xfail`, `noqa`, `type: ignore` in the added lines | none |

**REQ-SRD-080 (`Frozen: G-MVP`): acceptable, with a record missing.**
- G-MVP froze it because CORE and CORPUS share it: "changed only by joint amendment". `goal_check.py` against `ebcb2f0` reports the change.
- A-89 names the requirement and its new words, and maldun signed it. G-MVP, CORE and CORPUS are closed, so no running goal relies on the old text.
- The change only adds "and of each relation". Its older checks (TC-SRD-080, TC-SRD-099) pass, and no example changes. So I see no unapproved change and no blocker.
- What is missing is the form: A-89 does not say that the requirement is frozen, and the table "Joint amendments" in `goals/G-MVP/goal.md` is empty. A-75 did the same with REQ-SRD-077, but there only the rationale changed; here it is the text. Accepting this verdict can settle it; a row in that table would be better.

## A-89 against the code
| Rule of A-89 | Result |
|---|---|
| number or text as relation; text in arithmetic; wrong condition; branches of two kinds | met |
| constant `True` is an error | met |
| constantly `False` is a warning | met for `False`; F-35 for the others |
| `always(...)` in an `Expression` | met |
| docstring as `doc` | met |
| two formulas that name each other: no message | not tried again |
| unknown kind: no message | met. A library type as relation (`lambda g: g.torque`) is written; the pilot warns "Bound features should have conforming types" |

| Requirement | Evidence | Result |
|---|---|---|
| REQ-DGN-047 | TC-CON-034, TC-CON-039, about 60 own formulas | met |
| REQ-DGN-049 | TC-CON-036, own models | met in `@usage` classes; F-29 stays |
| REQ-DGN-051 | TC-DGN-051, own models | **partly met**: F-35 |
| REQ-SRD-080, REQ-SWR-049 | TC-CON-040, own models with the pilot | met |
| REQ-SWR-067 | unit tests, probe with the pilot (`unit-pilot`), own models | met |

**Behaviour that no requirement states:**
- "Constantly true" is only `True`, or several of them joined with `and`. `not False`, `g.open or True` and `1.0 < 2.0` get no message; nor do `not True`, `g.open and False` and `1.0 > 2.0` on the other side. The log names the choice. It is reasonable, but REQ-DGN-051 can be read more widely.
- Two texts joined with `+` are refused (`g.label + g.label`), although Python allows it. This follows from "a text in arithmetic" in A-89. The message "'label' is a text, where a number is needed" is clear.
- A truth value in arithmetic (`g.open + 1`) is an error. The rationale of REQ-DGN-047 covers it.

## Regressions
- All 71 `.pyoil` files in the repository were translated with the code of `ebcb2f0` and of `337956d`: same text, same messages, same exit code. The 21 files in `examples/` all give exit code 0.
- Right models that were tried and stay accepted: unit types, ISQ types in sums and branches, attribute definitions, chained comparisons, `int` in a `float` attribute.
- New messages for right models: only F-35. The errors of F-26 are intended.

## Automated checks
Fresh clone of `337956d`, environment of the main checkout, links to `third_party`. Local, no CI. The log marks the clone as dirty because of the link `.venv`. The clone is removed.

| Check | Result |
|---|---|
| Stage 0 and 1 | all 11 pass; unit 991 passed, acceptance 1040 passed, integration 21 passed |
| Stage 4 | all 4 pass: `accept-pilot` 63, `integrate-pilot` 13, `smoke` 18, `unit-pilot` 2 |
| `trace_check.py` | 6 errors, the known ones of the overlay markers |
| `binding_check.py` | 53 % of the root node is fixed; REQ-DGN-051 is in the map |
| `model_sync.py` | no findings |
| `sysml_check.py` | 0 errors, 0 warnings |
| `req_lint.py` | 0 errors |
| `goal_check.py` | 3287 errors (report 4: 3279); the open kind of the third report, not looked at one by one |
| `decomp_check.py` | 46 errors, see F-34 |
| `test_doc_check.py` | 109 errors, as in report 4 |
| `req_prototype_tests.py` | 0 errors; F-34 |
| `agent_config_diff.py` | no change |

## Not checked
- gitleaks, semgrep, vulture, bandit, pip-audit, jscpd, import-linter, license check: not run (ruff `S` is clean, the lock file is unchanged). The merge gate was not run.
- That the new tests were red before the code.
- Names of the SysML libraries that are in none of the lists.
- Whether `bind` has the gap of F-28 too.
- Everything before `ebcb2f0`: variants 1 and 2, the ports, A-86, A-87, and A-88 beyond the findings above.
- Who typed the approvals.

## Notes for Phase 7
- `result` is a likely name for a computed value. The error now says "rename it"; users may ask for another way.
