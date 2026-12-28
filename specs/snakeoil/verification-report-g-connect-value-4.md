# Verification report 4: A-88 (relations and formulas, variant 3)

**Goal:** G-CONNECT.VALUE (subgoal of G-CONNECT), supervised
**Branch:** goal/connect.value @ `ac6c247`   **Reviewed:** `0b2ac08` to `ac6c247` (plan, protected tests, code); `76cc59a` passed the gate and is merged into `goal/connect`; `ac6c247` changes only `handover.md`
**Earlier runs:** `verification-report-g-connect-value.md`, `-2.md`, `-3.md`; this run looks only at A-88 (T-76 to T-81).
**Date:** 2026-12-27   **Reviewers:** maldun (human, not yet), Claude Opus 5.6 (AI; signs this report as the verifier; did not write the code or the tests)

Sign with: M-x requirement-sign

## Verdict
**Proposed: not verified.** The forms work in ordinary part classes, and all stages pass. But two findings give a wrong model with exit code 0 and no message, and the pilot accepts both:
- F-25: in a `@usage` class a relation written as a method becomes `{ true }`, and a formula disappears.
- F-26: a member named `result` in a relation means something else in the SysML text.

Both need a fix with a regression test. F-27 to F-34 can be accepted as deviations or go to an amendment. The code is already in `goal/connect`, so the fix has to follow there.

Proposed by: Claude Opus 5.6, 2026-12-27.

Approved by: Mal'Dun Finsterschreck, 2026-12-27

## Findings
| # | Finding | Severity | Destination |
|---|---|---|---|
| F-25 | **In a `@usage` class relations become `{ true }` and formulas are dropped**, exit code 0, no message. Details below. | blocking | Phase 3, regression test first |
| F-26 | **A member named `result` or `that` in a relation is taken for the constraint's own feature.** Details below. | blocking | Phase 2 (which form or message), then Phase 3 |
| F-27 | The docstring of a method under `@assert_constraint` is dropped without a message. For a requirement function it is written as `doc`. | major | Phase 2: write it as `doc`, or warn |
| F-28 | The overlay loses a relation called under a name that is local to a function (`ac = assert_constraint` inside `make`), or as `vocabulary.assert_constraint`: exit code 0. REQ-DGN-050 is not met there. An alias at module level is found. | minor (rare form) | Phase 3 |
| F-29 | REQ-DGN-049 asks for an error at every other place. No message: a call in the body of a `@port` method. Only the general warning "has no mark and is left out": a call in a helper function, and `@assert_constraint` on an `async def` at module level. | minor | Phase 3, or narrow the requirement |
| F-30 | **A relation that is not a truth value is accepted**: `assert_constraint(lambda g: g.speed + 1.0)` gives `assert constraint { speed + 1.0 }`. mypy, pyright and ty report nothing, because `g` is `Any`. The pilot warns for `{ speed }`, not for `{ speed + 1.0 }`. Not named in the log. | major | Phase 2: extend REQ-DGN-047 |
| F-31 | Arithmetic with a text (named in the log): `total: attribute[float] = Expression(lambda g: g.label + g.speed)` is written; the pilot accepts it, Python would fail. Also not told: `(g.label if g.open else g.speed) == g.speed`. | major | Phase 2, together with F-30 |
| F-32 | Relations that say nothing or can never hold (partly named in the log): `lambda g: True` is accepted, but the method form refuses `return True`. `False` gets no message in either form; a requirement gets a warning. | minor | Phase 2 |
| F-33 | Ten planted faults are found by no test, see below. The weightiest: of several `assert`s only the first is written (P-4). | major (tests) | Phase 3, unit tests |
| F-34 | Records and small things, see below. | minor | maldun, next amendment |

### F-25: `@usage` class
```python
@usage
class Scene(Part):
    limit: attribute[float]

    @assert_constraint
    def holds(self) -> bool:
        return self.limit > 0.0
```
- Result: `assert constraint holds { true }`. The same for `r = assert_constraint(lambda g: ...)`.
- `x: attribute[float] = Expression(lambda g: g.m.speed)` gives `attribute x : Real;`, without the formula.
- The content is not looked at: a method with `while True` or an unknown member, and `Expression(1, 2)`, also pass.
- Only the bare call `assert_constraint(...)` stops, with a misleading message ("is no derivation definition of the model").
- Cause: `_Reader.read` calls `read_formulas` before `read_derivations`. The formulas of the contexts are collected afterwards and never read; the placeholder `Const(True)` stays. The branch "a usage context" in `read_formulas` is not reached for them.
- The log says that this case is an error. The unit test "usage context" uses the bare call, passes because of the other message, and does not check which message comes.
- Suggestion: a placeholder that cannot be written, so that an unread formula never gives a valid text.

### F-26: names of the constraint scope
```python
class Adder(Part):
    first: attribute[float]
    second: attribute[float]
    result: attribute[float]
    assert_constraint(lambda a: a.result == a.first + a.second)
```
- Written: `assert constraint { result == 'first' + second }`; exit code 0, the pilot accepts it without a warning.
- Inside a constraint SysML finds the constraint's own `result` (its truth value) first, not the attribute of `Adder`.
- Proof: with a part `result: W` and `g.result.w > 0.0` the pilot reports "Couldn't resolve reference to Element 'w'". The same path as the value of an attribute resolves.
- Silent in both tools: `result`, `that`, `startShot`, `subperformances`. For `self`, `this`, `isDispatch`, `dispatchScope`, `runToCompletionScope` and `incomingTransfers` the pilot at least warns about the duplicate name; SnakeOIL warns only for `self`. Other names were not tried.
- Formulas at a declaration are not affected.
- The pilot accepts `Box::result.w` in the constraint and resolves it. That is a possible form; an error for these names is the other one.

### F-33: planted faults
Seventeen faults in a clone, each with the new acceptance and unit tests; if these passed, with both whole suites without the pilot. 7 found, 10 not.

| # | Fault | Found by |
|---|---|---|
| P-1 | text compared with a number accepted | acceptance, unit |
| P-2 | type of the declaration not checked | acceptance |
| P-3 | a formula may name its own attribute | acceptance |
| P-4 | of several `assert`s only the first is written | **not found** |
| P-5 | several `assert`s joined with `or` | **not found** |
| P-6 | no limit of parts for a lambda | **not found** |
| P-7 | no warning for an unused local name | **not found** |
| P-8 | the message for a usage context removed | **not found** (F-25) |
| P-9 | the message for a nested part class removed | unit |
| P-10 | name of the relation not written | acceptance |
| P-11 | name of the relation not quoted (`constraint = assert_constraint(...)`) | **not found** |
| P-12 | overlay does not see the decorator | **not found** |
| P-13 | the parameter of the method may have any name | **not found** |
| P-14 | a lambda parameter with a default accepted | **not found** |
| P-15 | unit type not followed to its base | unit |
| P-16 | `@assert_constraint` on a module function not reported | **not found** |
| P-17 | formula as an end of `bind` | acceptance |

For all ten the code itself does the right thing today, except P-8.

### F-34: records and small things
- `prototype-tests.yaml` has neither a test nor a waiver for the nine new requirements in `requirements.md`; `review-log.md` has no entry for the new test code. Same kind as F-23.
- `goal.md`, Phases: Implement and Verify still say that variant 3 is not planned.
- A-88 asks for "exactly one error" (TR-CON-013); the installed text says "an error". The tests check exactly one.
- A path to a relation or a nested part class is refused with "unsupported member 'r' (port)"; it is no port.
- `decomp_check.py`: 13 of its 45 errors name requirements of A-88 (no parent one level up, or not refined); the kind of F-11.

## Choices and gaps of the log entry "T-76 to T-81"
| Item | Judgement |
|---|---|
| Error in a nested part class | right, tested; needs a sentence in a requirement |
| Error in a `@usage` context | right as a choice, but the code does not do it (F-25) |
| Unused local name is a warning | fits REQ-RQR-063; no test (P-7) |
| Several `assert`s joined with `and` | as signed in A-88, point 1; no test (P-4, P-5) |
| `always(...)` means the same as without | acceptable for a relation. `Expression(lambda g: always(g.speed))` is also accepted and makes no sense; refuse it with F-30 |
| Gap: arithmetic with a text | should be closed (F-31): the result looks valid (NFR-3) |
| Gap: relation that is never true | a warning as for requirements (F-32) |
| Gap: two formulas that name each other | can stay: both equations are written as the author stated them. A warning would help |

Not in the log, and in no requirement: a truth value compared with a number is an error (REQ-DGN-047 names only text and number; A-88, point 2, can be read so); the limit of parts holds for relations; `Expression` of a real number for an `int` attribute is accepted (A-88, point 2).

## Protected material
| Question | Result |
|---|---|
| Protected files changed since `0b2ac08` | `test-requirements.md`, three test files and `tests/helpers/relation_models.py`, in `e0fd24f`; `test_relations.py` again in `92adddb`. `stages.yaml`, `decomposition.yaml`, `plausibility.yaml`, `deferred.md`, `.claude`, smoke and integration tests, tool configuration and lock file: unchanged |
| Amendment | A-88, signed in `20aa279` before the staging. The repository cannot prove who typed an approval |
| Install repeated in a clone of `62a61bf` | the same as `e0fd24f`, except status and history of the new entries |
| `92adddb` | order of the imports, and the search for `part def A :> G {` instead of `part def A {`. No check is weaker. Named in the log; equal to the staged copy |
| Counter-cases for TC-CON-033 and 035 (`62a61bf`) | make the tests stricter |
| `skip`, `xfail`, `noqa`, `type: ignore` in the added lines | none (two tests check that the example has none) |

## Verification matrix
| Requirement | Evidence | Result |
|---|---|---|
| REQ-SYN-076 | TC-CON-031, own models, P-10 | met in a part class; F-25, F-26 |
| REQ-SYN-077 | TC-CON-031, own models | met in a part class; F-25, F-27; several `assert`s only by own models |
| REQ-SYN-078 | TC-CON-031, own models | met in a part class; F-25 |
| REQ-LIB-043 | TC-CON-031 (Python and the four tools) | met |
| REQ-SRD-135, REQ-SRD-136 | TC-CON-031, IF-002 v12, own models | met in a part class; F-25 |
| REQ-SRD-137 | TC-CON-032, own models (imported general class, class of the same name in two files) | met by the reader; F-26 in the text |
| REQ-SWR-070 | TC-CON-031, own models with the pilot | **not met** for the names of F-26 |
| REQ-SWR-071 | TC-CON-031, TC-CON-038 | met |
| REQ-DGN-046 | TC-CON-033, own models | met; message, see F-34 |
| REQ-DGN-047 | TC-CON-034, P-1, P-2, P-15 | met as tested; F-31 |
| REQ-DGN-048 | TC-CON-035, P-3 | met |
| REQ-DGN-049 | TC-CON-036, own models | **not met** in `@usage` classes and in the places of F-29 |
| REQ-DGN-050 | TC-CON-037, own models | met, except F-28 |
| REQ-STR-047 | TC-CON-038 with the pilot | met |

| Test requirement | Result |
|---|---|
| TR-CON-003, TR-CON-011 (TC-CON-038) | met: real pilot; the original is read, a missing file fails |
| TR-CON-010 | met: a temporary folder for each check |
| TR-CON-012 | met as far as visible: the lines agree with A-88. A-88 shows parentheses around both sides of `implies`, the test does not; the meaning is the same |
| TR-CON-013 | met for TC-CON-033 to 036 |
| TR-CON-014 | met |

**Architecture.** `reader/relations.py` is in N-2 and is wired in `reader/__init__.py`, as A-88 plans; `node-borders` passes. IF-002 v12 is as specified.

**Own models.** About 230 small models and 15 overlay runs, about 65 outputs checked with the pilot. Right, among others: precedence and parentheses, chained comparisons, `if`/`else` in the longer form, local names, keywords as names, `snakeoil.assert_constraint`, aliases (refused), inherited and overridden members, diamonds (warning of REQ-DGN-045), formulas read by requirements and `bind`, two faults in one model. A class that writes a relation again under the same name adds a second one in SysML, while Python replaces it; that fits "holds for every such part".

## Automated checks
Fresh clone of `ac6c247`, environment of the main checkout, links to `third_party`. Local, no CI. The stage log marks the clone as dirty because of the link `.venv`.

| Check | Result |
|---|---|
| Stage 0 and 1 | all 11 pass; unit 974 passed, acceptance 1030 passed, integration 21 passed |
| Stage 4 | all 4 pass: `accept-pilot` 62, `integrate-pilot` 13, `smoke` 18, `unit-pilot` pass |
| `trace_check.py` | 6 errors, the known ones of the overlay markers |
| `binding_check.py` | 0 errors; the new requirements are in the map; 53 % of the root node is fixed |
| `model_sync.py` | no findings |
| `sysml_check.py` | 0 errors, 0 warnings |
| `req_lint.py` | 0 errors; two warnings for A-88 (REQ-DGN-050 does not name its subject; REQ-SYN-077 has 37 words) |
| `goal_check.py` | 3279 errors (third report: 3177); the open kind of that report, not looked at one by one |
| `decomp_check.py` | 45 errors, see F-34 |
| `test_doc_check.py` | 109 errors, none in the files of A-88 |
| `req_prototype_tests.py` | 0 errors; F-34 |
| `agent_config_diff.py` | no change |

## Not checked
- gitleaks, semgrep, vulture, bandit, pip-audit, jscpd, import-linter, license check: not run (ruff `S` is clean, the lock file is unchanged). The merge gate was not run.
- That the new tests were red before the code.
- Which further names of the SysML libraries behave as in F-26.
- Whether `bind` has the gap of F-28 too.
- Variants 1 and 2, the ports, A-86 and A-87.
- Who typed the approvals.

## Notes for Phase 7
- `deployment/current-state.md` has no run of variant 3.
- `result` is a likely name for a computed value; users will meet F-26 early.
