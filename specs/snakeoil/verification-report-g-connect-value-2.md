# Verification report 2: G-CONNECT.VALUE (variants 1, 2 and the ports, after the fixes)

**Goal:** G-CONNECT.VALUE (subgoal of G-CONNECT), supervised
**Branch:** goal/connect.value @ `4b69640`   **Parent line of work:** goal/connect   **Plan baseline:** `plan-baseline-connect-value` (`c653f14`)
**First run:** `verification-report-g-connect-value.md` at `f6c04c7`; this run looks at the commits after it.
**Date:** 2026-12-26   **Reviewers:** maldun (human, not yet), Claude Opus 5.6 (AI; signs this report as the verifier; did not implement)

Sign with: M-x requirement-sign

## Verdict
**Verified with accepted deviations**, for variants 1, 2 and the ports. This holds only if maldun accepts the deviations below. The four major findings of the first run (F-1 to F-4) are fixed. No new finding blocks this part.

Proposed by: Claude Opus 5.6, 2026-12-26.

Approved by: Mal'Dun Finsterschreck, 2026-12-26

Scope: variant 3 (`assert_constraint`, OC-3) and formulas are not planned yet. The exit criterion asks for OC-1 to OC-5 for variants 1 to 3, and for VAL-005. So it is not met, and the goal stays open whatever the verdict on this part is.

## Findings of the first run
| # | State | Evidence of this run |
|---|---|---|
| F-1 | resolved | Own models with two files: same-named unit types, attribute definitions, port definitions and general classes, also two files deep, in a usage context, by class name and through `import motors as m`. All wrong ones are refused. The valid ones (import chain of four files, repeated and renamed imports, diamond, `isq`, `Conjugate`) are accepted, and the pilot gives no "conforming types" warning. One case is left: F-12 |
| F-2 | resolved for the reported case | `bind`, `snakeoil.bind`, and an alias at the top level of the file stop the run and write nothing. Names made inside a function: F-14 |
| F-3 | resolved (A-84) | Different direct ports, also redeclared or in nested parts, are refused. The same port of the same class, also inherited over two files, is accepted; pilot without a warning. An own `Port[...]` or `@port` end gives the error of REQ-DGN-042 |
| F-4 | resolved | `subsets` and `redefines` members are refused in `bind`, declared values and `connect`. The class form that the message offers was tried: it translates, runs, and the pilot accepts it |
| F-5 | resolved | wording by A-85; attributes named `usages`, `ends`, `instance`, `name`, `mro` work as ends |
| F-6 | resolved (A-84) | text of REQ-DGN-034 and the code agree |
| F-7 | resolved | header of IF-002; nothing else in the contract changed |
| F-8 | open, backlog | `p: P` and `bind(p, p)`: still two identical messages |
| F-9 | open, backlog | `bind` without an import is still accepted with exit code 0; Python raises `NameError` |
| F-10 | resolved | `tests/unit/test_connect_gaps.py` covers the five cases; new gaps: F-16 |
| F-11 | open, Phase 2 | `decomp_check.py`: 28 errors, all of requirements of this goal; the baseline has 27, the new one is REQ-DGN-042. The number 17 in the first report was too low |

## New findings
| # | Finding | Severity | Destination |
|---|---|---|---|
| F-12 | **An end can take the wrong class if the right one is declared later in the file.** `b.pyoil` has `B(Base)` with `Base` from `a.pyoil`. `main.pyoil` imports `B`, writes `e: Base = Base()` and `p: attribute[str] = e.v` in a class, and defines its own `Base` below. Exit code 0; the end is checked against `Base` of `a.pyoil`, and the pilot warns about the types. Python stops such a model with `NameError`. It was there at `f6c04c7`. Cause: `known_parts` starts with all reachable parts. | minor | backlog, Phase 3 |
| F-13 | **Parts of the same name from two files are mixed up outside `bind`** (point b below). It loses valid models and accepts wrong ones; the pilot rejects the result. Older than this goal. | major for the imports, not for this goal | feedback item for the line of G-IMPORT |
| F-14 | **The overlay still loses a `bind` whose name is made inside a function** (point a below). No message, exit code 0. Against NFR-3 in a rare form. | minor | G-OVERLAY; deviation |
| F-15 | Two errors have no requirement of their own: a `subsets`/`redefines` member as an end, and the stop of the overlay at a `bind`. They follow from REQ-SYN-073 and NFR-3. REQ-DGN-033 speaks only of a member without a value. | minor | Phase 2, next amendment |
| F-16 | Test gaps: 17 faults were planted in the fixes, 13 were found. Of the other four, three matter: `general_parts` of the files below is not passed on; the order in which own and reachable parts are merged in `resolve_definitions`; the class form is offered although a member hides the class. The code is right in all three (tried by hand). The fourth (types of nested parts of an imported part) has no effect today. | minor | Phase 3, unit tests |
| F-17 | `test_doc_check.py`: six new errors T3 (no Given/When/Then comment) in the new unit tests: `test_overlay_bind.py` (4), `test_connect_gaps.py`, `test_connect_marked.py`. 115 errors, the baseline has 109. | minor | Phase 3 |
| F-18 | The test code of TC-CON-026 and 027 has no entry in `review-log.md`, unlike TC-CON-001 to 025. maldun signed the amendment with the scenarios before the tests were staged. | minor | maldun |

## The two points named by the implementer
**(a) A `bind` under an alias inside a function.** Real. Tried in a class built by a function; all give a plain model without the `bind` and exit code 0:
- `from snakeoil import bind as tie` inside the function (the noted case)
- `import snakeoil as s2` inside the function, then `s2.bind(...)`
- `tie = bind` inside the function; `functools.partial(bind)`
- `snakeoil.vocabulary.bind(...)`

So the limit is wider than `ideas/overlay-notes.md` says. `bind` is new, so this loss came with the goal; that `comment`, `doc` and `public_import` have the same limit is taken from the note and the code. The opposite also exists: a parameter named `bind` in a helper is refused although nothing is lost. The proposal in the notes (`bind` reports itself when it runs) solves both. It does not block: the forms are rare, and the core reads `bind` only under its own name. The limit is written only in an idea note; a user does not see it.

**(b) Same-named part classes from two files.** Real, in three places, and wrong in both directions. The results are the same at the plan baseline and at HEAD (`redefines` and the guard also at `f6c04c7`).

| Place | Model | Result |
|---|---|---|
| `redefines` | `from left import Base, E`, `from right import B`, `class X(B)` with `eng: E = redefines(Base.eng)`; `B` derives from the `Base` of `right`, which has no `eng` | accepted; the pilot rejects it ("Couldn't resolve reference to Feature 'eng'") |
| `redefines` | valid, but both files have a class `Mid` between | refused |
| guard of a state machine | `Car.engine: Engine` of `right`; `left` has another `Engine` with `mass`; guard `c.engine.mass > 1.0` | accepted; the pilot rejects it ("Couldn't resolve reference to Feature 'mass'") |
| the same | the valid `c.engine.power` | refused |
| constraint of a requirement | the same two paths | the same two results |

`subsets` looks only at members of the same class and is not affected. The ends of `bind`, declared values and `connect` are right, except for F-12. Cause: `FileImports.parts` holds the parts by bare name. It does not block this goal: no requirement of the goal covers these places, and the goal did not make them worse. It should not wait long, because a valid model is refused.

## Review of the fix commits
| Commit | Result |
|---|---|
| `4419f8c`, `c77ef51` | match REQ-DGN-034 to 036, 042, REQ-SYN-069. `connect` uses the right general class now, too |
| `dc06fec` | matches REQ-SYN-073; F-15 |
| `fa88dca` | matches REQ-LIB-042; nothing else used the old name |
| `2346578` | matches NFR-3; F-14, F-15 |
| `649e82a`, `705a603`, `2d991ce` | documents and tests only |
| `86dd6ab`, `4b69640` | README and changelog describe the behavior correctly |

`test_every_kind_of_own_port_is_an_end` was split as A-84 announces. No regression was found in `connect`, declared values, imports, nested parts and usage contexts.

## Protected material
| Change since the baseline | Covered by | What the repository shows |
|---|---|---|
| `tests/acceptance/translate/test_connect_problems.py`, `test-requirements.md` (`3bb766f`) | A-84 | The document has a filled `Approved by` line and a date. The signature is already in the commit that proposes the amendment (`7550b7a`, status still "proposed"), before the patch was staged. The installed files equal the staged patches; besides them only the status line and the generated mirror changed |
| requirements of `65ed319` (no protected file) | A-85 | "maldun (in chat, 2026-12-26; recorded by the agent)"; no signature in Emacs |
| `prototype-tests.yaml` (`f38c15e`) | waiver of REQ-DGN-042 | "Decided in chat, recorded by the agent" |
| `prototype-tests.yaml` (`a21eca3`) | plan | waivers signed by maldun, as in the first report |
| `requirements.md` (`5648203`), mirror (`da6eb58`) | approval of REQ-DGN-042 | "Approved confirmed in Emacs on 2026-12-26"; only the status and the history changed |
| `decomposition.yaml` (`0673443`) | install by maldun | one line, as in the first report |
| `contracts/IF-002-structure-model.md` (`649e82a`) | F-7 | header line only, no change of the interface |

`stages.yaml`, `tests/helpers`, `tests/smoke`, `tests/integration`, `deferred.md`, `plausibility.yaml`, the configurations of the checkers, the lock file and `.claude/**`: unchanged. The repository cannot prove who typed an approval; the table says what it records.

## Automated checks
Fresh clone of `4b69640`, environment of the main checkout, links to `third_party`. Local, no CI. The log says "dirty" because of the link `.venv`.

| Check | Result |
|---|---|
| Stage 0 and 1 | all 11 pass; unit 682 passed, acceptance 834 passed, integration 21 passed |
| Stage 4 | all 4 pass: `accept-pilot` 58, `integrate-pilot` 13, `smoke` 18, `unit-pilot`; no skips |
| `trace_check.py` | errors, identical to the baseline |
| `goal_check.py --parent-ref goal/connect` | errors as before; six new lines for REQ-DGN-042 (not frozen), the kind that maldun left until LINK is planned; two of them for G-CONNECT |
| `binding_check.py`, `refactor_check.py`, `agent_config_diff.py`, `model_sync.py --check` | no errors |
| `req_lint.py`, `req_prototype_tests.py` | no errors |
| `test_doc_check.py`, `decomp_check.py` | F-17, F-11 |
| `sysml_check.py` with the pilot parser | 0 errors, 0 warnings |
| Own models | about 110 small models; every accepted one of the main set went to the pilot. Rejected: only F-13. Type warning: only F-12 |
| ruff (rules F, E7, E9, B), `mypy --strict`, pyright, ty on six valid own models | no finding, except a ruff remark on a port named `l` |
| Added lines searched for secrets, `skip`, `xfail`, `noqa` | none |
| **Not run** | gitleaks and semgrep (not installed), vulture, bandit alone (ruff `S` is clean), pip-audit and license check (lock file unchanged); merge gate; the red run of the new tests before their fixes was not repeated, the planted faults stand for it |

## Verification matrix (changes against the first report)
| Requirement | Evidence | Result |
|---|---|---|
| REQ-SYN-069 | TC-CON-005, own models | met |
| REQ-SYN-073 | TC-CON-009, `test_connect_marked.py`, own models | met; F-9 is a model that does not import `bind` |
| REQ-SYN-074 | TC-CON-010, own models | met |
| REQ-DGN-034, 042 | TC-CON-017, 026 | met |
| REQ-DGN-035, 036 | TC-CON-018, 019, 027, own models | met, except F-12 |
| REQ-LIB-042 | TC-CON-009, `test_connect_values.py` | met |
| all others of the goal | as in the first report, run again | met |

## Outcome criteria
| OC | Result |
|---|---|
| OC-1, OC-2, OC-6, OC-7 | hold |
| OC-3 | not planned yet (variant 3) |
| OC-4, OC-5 | hold for variants 1, 2 and the ports; variant 3 is open |
| OC-8 | holds for the four statements; the two of `Derivation Constraints` wait for formulas |

## Proposed deviations (for maldun to accept)
| Deviation | Reason | Accepted by |
|---|---|---|
| F-14: the overlay loses a `bind` whose name is made inside a function | rare; the lasting solution belongs to G-OVERLAY | maldun, for now, 2026-12-26 (in chat; recorded by the agent) |
| F-9, F-12: a model that Python itself stops is accepted | every run and every checker shows the fault | maldun, for now, 2026-12-26 (in chat; recorded by the agent) |
| F-8, F-11, F-15 to F-17 | no wrong result; backlog or next amendment | maldun, for now, 2026-12-26 (in chat; recorded by the agent) |

## Notes for Phase 7
VAL-005 and the relax checkpoint after slice 1 are open. The notes of the first report stay valid.
