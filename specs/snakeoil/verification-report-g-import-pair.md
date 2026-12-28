# Verification report: G-IMPORT.PAIR

**Goal:** G-IMPORT.PAIR (subgoal of G-IMPORT), supervised
**Branch:** goal/import.pair @ `1d23d45`   **Parent line of work:** goal/connect.value (merged at `02b5b4e`; now `12e37c9`, two newer commits, documents only)
**Plan baseline:** `7315583` (the signed plan; no tag was set)
**Date:** 2026-12-28   **Reviewers:** maldun (human, not yet), Claude Opus 5.6 (AI; signs this report as the verifier; worked from the plan, the code and the log, without the implementation chat)

Sign with: M-x requirement-sign

## Verdict
**Proposed: not verified.** One fixed Must requirement is met only in part (F-1). A second defect lets a wrong result through without a message (F-2). Both look like small fixes; everything else holds.

- OC-1, OC-2, OC-3 and OC-5 hold for the engine/car pair and the listed faults. VAL-006 is open and belongs to Validate.
- 25 of 26 requirements are met. All 28 scenarios pass.
- Protected files changed only through A-91.
- FB-01 is fixed: all six rows of its table are right now.

If maldun prefers to accept F-1 and F-2 as deviations, nothing else here blocks the merge.

Proposed by: Claude Opus 5.6, 2026-12-28.

Approved by:

## After this report
maldun ordered the fixes of F-1 and F-2 on 2026-12-28. The session that wrote this report made them, so **they need a check by another session**. The verdict above is about `1d23d45`, without them. F-2 also needs the signature of A-93 (`amendment-a93-requirements-that-hide-an-import.md`). F-3 to F-7 are open.

## Findings
| # | Finding | Severity | Destination |
|---|---|---|---|
| F-1 | **An error that only the writer finds in an imported file does not say who imported it** (REQ-IMP-015) | major | Phase 3, regression test first |
| F-2 | **A requirement with the name or id of an import translates without a message, and the pilot rejects the result** | major | Phase 2 (REQ-IMP-013 and 017 speak of classes and usages only), then Phase 3 |
| F-3 | `redefines(Sport.engine)` with an inherited `engine` is refused, and the message is not true | minor | maldun decides; fits FB-04 |
| F-4 | Behaviour that no requirement states, partly without a test | minor | Phase 2, or accept |
| F-5 | Planted faults that no test finds | minor (tests) | Phase 3, unit tests |
| F-6 | Three small wrong or missing messages | minor | Phase 3 |
| F-7 | Records | minor | with the next commit |

### F-1: the chain is missing for errors of the writer
`car.pyoil` is `from engine import Engine` and a car with that engine. In `engine.pyoil` a requirement function has the name of a class:

```python
@requirement(id="R")
def Engine(c: K) -> bool: ...     # engine.pyoil also has `class Engine(Part)`
```
- Translating the car gives `engine.pyoil:15:1: error: 'Engine' and 'Engine' in the package both become 'Engine'`, exit code 1, and nothing is written. No message names `car.pyoil`.
- The rationale of REQ-IMP-015 says: "It holds for every error in the imported file, not only for its imports."
- Cause: the chain is added while the files are read (`model_set.py`, `ImportStopped`). The writer runs afterwards, over all files (`translate.py`, `_write`), and has no chain. It reports errors in `writer/structure.py`, `writer/hiding.py` and `writer/requirements.py`.
- TC-IMP-015 tries two errors, both of the reader. That is why it is green.

### F-2: a requirement that hides an import
`car.pyoil` has `from engine import Engine` and `motor: Engine`. The pilot was run on each set:

| In `car.pyoil` | Translator | Pilot |
|---|---|---|
| `@requirement(id="R-1")` on `def Engine(c: Car)` | exit code 0, no message about it | rejected: "Couldn't resolve reference to Feature 'power'" |
| `@requirement(id="Engine")` on `def q(c: Car)` | the same | rejected, the same error |
| `@requirement(id="engine")` on `def q(c: Car)` | the same | rejected: "Couldn't resolve reference to Membership 'engine::Engine'" |
| control: `id="R-1"` on `def q(c: Car)` | exit code 0 | accepted |

- With both definitions in one file, the first case is an error ("both become 'Engine'"). The second is accepted by the pilot with two warnings. So the faults come with the imports.
- A class of any kind (also a requirement class) or a usage with an imported name is refused, and so is a requirement *function* named like the module. Only the function with an imported name and the two ids get through.
- Suggestion: extend REQ-IMP-013 and 017 to "a definition, a usage or a requirement id". Both are frozen for G-IMPORT, so this is a joint amendment.

### F-3: a member that the named class inherits
`Sport` derives from `Car`, which declares `engine`; `X(Sport)` has `engine: E = redefines(Sport.engine)`.
- Refused with "which is no part member of a general type". `Sport` is a general type, and in Python `Sport.engine` exists.
- It is the same in one file and older than this goal. REQ-SRD-070 ("has no such part member") can be read both ways.
- **Question for maldun:** accept it, or keep the refusal with a message that says to write `redefines(Car.engine)`?

### F-4: not specified
| Behaviour | Protected by a test |
|---|---|
| A `private` definition cannot be imported ("'Engine' is private in the module"). REQ-IMP-009 names three cases; this is a fourth. The guide does not mention it. | no |
| `-o out/engine.sysml` for a car that imports `engine`: exit code 2, "is also the result of an imported file" | no |
| An output that would overwrite an imported model file: exit code 2 | no |
| `my-engine.pyoil` lies there while `my_engine` is imported: the message suggests to rename it | no |

All four are sensible; I suggest one amendment that states them.

### F-5: planted faults
18 faults were planted in the import code, one at a time. Eleven are found. These seven survive the full unit and acceptance suites without the pilot (2139 tests). The code is right in each case.

| Fault | Worth a test? |
|---|---|
| `private` is not checked | yes, F-4 |
| the output may be the result of an imported file | yes, F-4 |
| the output may be an imported model file | yes, F-4 |
| `named_parts` also returns unit types and attribute definitions | yes: `subject = Kilowatt` |
| parts of deeper files win over the ones named in the import (`reachable`) | yes |
| a verdict is missing in the answer of the pilot (`check --together`) | yes |
| line of the last import instead of the first one of a module | no |

### F-6: messages
- `import os, engine` and `import snakeoil, engine` follow `engine` correctly, but warn that the import of it "is not part of the model and is ignored". REQ-SRD-093 wants this warning for modules of Python only. The form belongs to FR-23.
- `import engine, my-engine` says only "invalid syntax". REQ-IMP-011 wants the module and the allowed characters named; that works only for the first name of the statement. The form belongs to FR-23 too.
- If `out/car.sysml` is a link to `out/engine.sysml`, the car replaces the engine's result, with exit code 0. Rare.

### F-7: records
- `CHANGELOG.md` says that `import Engine as E` is refused. It means `from engine import Engine as E`; `import engine as e` works.
- `prototype/status.md` still lists the import of files as "working", on the branch `prototype/import`.
- `review-log.md` has no row for REQ-IMP-026 and TC-IMP-028. `prototype-tests.yaml` has no waiver for REQ-IMP-026.
- `decomp_check.py` has 26 new errors (72, parent 46): REQ-IMP-001 to 026 are "neither refined in a child of N-0 nor marked 'Whole-node'". The handover does not list them as accepted.
- The rationales of REQ-IMP-006 and 012 still say "not yet confirmed by maldun"; both are Approved.
- A-90 and A-91 say "Status: proposed"; both are signed.
- `feedback/FB-01.md` is still `New`. This report confirms the fix, so maldun can close it.

## The points of the handover
| # | Point | Result |
|---|---|---|
| 1 | `redefines(Sport.engine)` | F-3 |
| 2 | Line of a wrong subject of a state machine | Right. Unknown name: at the class, as REQ-SRD-052 wants. Name without import: at the `subject` line, as REQ-IMP-025 wants |
| 3 | `def constraint(self, e: Engine)` | Tried: refused without the import, accepted with it. The unit test is enough |
| 4 | Missing rows in `review-log.md` | F-7 |
| 5 | Guards and constraints of FB-01 | Right. TC-IMP-020 protects both, in both orders of the imports |

## Protected material
| Question | Result |
|---|---|
| Changed since `7315583` | only in `b757b45`: the new `test_import_python_modules.py` and TC-IMP-028 in two lists of `test-requirements.md`. `stages.yaml`, `decomposition.yaml`, helpers, smoke and integration tests, tool configuration and lock file: unchanged |
| Requirements | REQ-IMP-014, REQ-SRD-093 and the new REQ-IMP-026, with the words of A-91 |
| REQ-SRD-093 (`Frozen: G-MVP`) | row for A-91 in "Joint amendments" of `goals/G-MVP/goal.md` |
| Install of A-91 repeated in a clone | same test file and texts; only status and history of REQ-IMP-026 differ (confirmed in Emacs, says its history) |
| Approver | A-90 and A-91 carry maldun's signature. The repository cannot prove who typed an approval |
| Red before the code | confirmed: on `7315583` 11 cases fail (TC-IMP-014, 018, 019, 027, 028). The other 41 stage 1 cases were already green, because the code of prototype round 04 was kept |

## Verification matrix
Evidence is the scenario of the requirement, and own models where named.

| Requirement | Evidence | Result |
|---|---|---|
| REQ-IMP-001 to 005 | TC-IMP-001 to 005, 026; own models with keywords and umlauts as names, accepted by the pilot | met |
| REQ-IMP-006 to 012 | TC-IMP-006 to 012; own models: wrong second name in an import, empty file, re-export, module named like one of Python | met; F-6 for the form `import a, b` |
| REQ-IMP-013, 017 | TC-IMP-013, 017; own models: action, state machine, unit type, enum | met as written; F-2 |
| REQ-IMP-014, 026 | TC-IMP-014, 028; own models: `from . import engine`, `import parts.engine` | met |
| REQ-IMP-015 | TC-IMP-015; own models | **partly met**: F-1 |
| REQ-IMP-016 | TC-IMP-016; the faulty sets of this review left no result file | met |
| REQ-IMP-018, 019 | TC-IMP-018, 019, 026 (pilot) | met; F-3 |
| REQ-IMP-020 | TC-IMP-020; own models: paths and inheritance over three files, with the pilot | met |
| REQ-IMP-021 | TC-IMP-021 | met |
| REQ-IMP-022 | TC-IMP-022, 025 (container) | met |
| REQ-IMP-023, 024 | TC-IMP-023, 024, 026 (pilot) | met |
| REQ-IMP-025 | TC-IMP-027; own models: units, ports, `Many[...]`, usages, constraint methods | met |

| Test requirement | Met? |
|---|---|
| TR-IMP-001 isolation | yes: the 52 stage 1 cases pass in a random order; temporary folders only |
| TR-IMP-002 one fault for each set | yes, by inspection (`only_error`) |
| TR-IMP-003 expected results by hand | plausible by inspection; cannot be proved |
| TR-IMP-004 unreadable file | yes |
| TR-IMP-005 stand-in for the pilot | yes, all six orders |
| TR-IMP-006 real pilot and container | yes: run without a skip, and the pilot rejects the named file alone |

## Regressions
All 71 `.pyoil` files of the repository were translated with the code of `7315583` and of this branch. Same results and exit codes. Two files of the Newton prototype, refused before as well, get the new message of A-91.

## Automated checks
Fresh clone of `1d23d45`, environment of the main checkout, one run of `run_stages.py`. Local, no CI.

| Check | Result |
|---|---|
| Stages 0 and 1 | all 11 pass; unit 1047, acceptance 1092, integration 21 |
| Stage 4 | all 4 pass: `accept-pilot` 66, `integrate-pilot` 13, `smoke` 18, `unit-pilot` 2 |
| `sysml_check.py` | 0 errors, 0 warnings |
| `trace_check.py` | 6 errors, the same as in the parent |
| `req_graph.py` | 35 errors, the same as in the parent |
| `goal_check.py` | 3289 errors; 2 more than the parent, GL5 for REQ-IMP-014 (accepted). Against the parent it also reports the REQ-IMP as new there, as expected |
| `decomp_check.py` | 72 errors, F-7 |
| `test_doc_check.py` | 97 errors (parent 109), none new |
| Mirror, quality lines, refactoring commits, agent configuration | no findings |
| `spec_levels` of the one check command | fails; not compared with the parent |
| bandit, vulture, pip-audit | nothing in the import code; no known vulnerability in the lock file. bandit: 5 medium, all in the overlay, the reference check and `tools/` |
| Guide `docs/imports.md` | its examples pass `mypy --strict`; `test_guide_imports.py` ties them to the translator |

**Security.** A module name has to be a Python identifier, so an import cannot leave the folder of the model by its name. Nothing is executed. Broken UTF-8, an empty file and invalid syntax in an imported file are reported, without a crash.

## Not checked
- gitleaks (not installed; a search for secret-like words in the added lines found none) and semgrep. The history scan is deferred to G-CONCEPT.DIST.
- License check, jscpd, import-linter; the lock file is unchanged. The merge gate was not run.
- Names through a module (FR-23), except where an import form touched it.
- The overlay together with imports.

## Notes for the next phases
- **Commit:** a trial merge with `goal/connect.value` (`12e37c9`) conflicts in `handover.md` only.
- **Validate (VAL-006):** a requirement id such as `engine` is easy to choose in a first model of one's own, so F-2 can show up there.
- **FB-04:** REQ-IMP-018 and 019 hold; F-3 belongs to the same place in the code.
