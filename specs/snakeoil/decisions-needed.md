# Decisions and steps waiting for maldun

Collected 2026-11-29 (section E added 2026-11-30 from `verification-report-slice8.md`) from `handover.md`, `implementation-log.md`, `verification-report-slice7.md` and the plan. Write your answer in the last column (or tell me); I act on it. "Recommendation" is mine, not a decision.

## A. Steps only you can do (scripts are ready)
| # | Step | How | Why now |
|---|---|---|---|
| A1 | Reinstall the corrected slice 7 tests and goldens | `bash specs/snakeoil/staging/slice7/reinstall-slice7.sh` | 11 tests are red because the installed writer test and five goldens are the old version (`part def X;`) |
| A2 | Paste TR-SL7-001..005 | `bash specs/snakeoil/staging/slice7/patch-test-requirements-slice7.sh` | 29 trace errors "no test requirement applies" |
| A3 | Patch the contract to IF-002 v5 | `bash specs/snakeoil/staging/slice7/patch-if-002-v5.sh` | the contract file still says v4 |
| A4 | Commit and tag `plan-baseline-slice7` | `git add -A tests contracts specs && git commit`, `git tag plan-baseline-slice7` | marks the installed checks, as in slices 5 and 6 |
| A5 | Slice 6 baseline tag `plan-baseline-slice6` | same | the tests are committed, the tag is missing |
| A6 | Sign the goal file of G-MVP.CORPUS (GL4) | by hand | `goal_check` error; you agreed in chat on 2026-11-29 |
| A7 | Review batches and Status lines | `req_review.py mark ... --by maldun`, `C-c r S` | slice 5, 6 and 7 requirements are still `Draft` |

## B. Decisions on slice 7 behavior (the requirements are silent; see `implementation-log.md`, "Unspecified behavior")
| # | Question | Recommendation | Your decision |
|---|---|---|---|
| B1 | F-1: `attribute[P]` with a part class is an error. Write it into REQ-SRD-060? | yes, one sentence | |
| B2 | F-2: a usage named like its type is an error. New requirement REQ-SWR-044 (or widen REQ-SWR-036)? | widen REQ-SWR-036 with the example `part engine : engine` | |
| B3 | F-3: bounds above 2147483647 are errors. Add to REQ-SRD-066? | yes | |
| B4 | A multiplicity 1 to 1 is "none written", so `Many[P, Literal[1]]` loses its `[1]`. | accept and say so in REQ-SRD-065 | |
| B5 | F-5: `[2..*]`, a multiplicity on `Ref`, and `subsets` together with `redefines` cannot be written; `@abstract(...)` and `@abstract` on a non-part are not reported; self-subsetting is accepted | list the first three in `docs/deviations.md` (D-12); report the two silent forms as errors | apply (D-12, errors) 2026-11-29 |
| B6 | F-6: a default value on an attribute definition member is read and written (the v5 contract says `default` is None) | allow it and change the contract wording | apply (allow, contract wording) 2026-11-29 |
| B7 | F-4: add protected tests for the unpinned branches (three bounds, `Ref` of a non-part, `Literal[True]`, ...) | add a small batch to the slice 7 checks | apply, tests added 2026-11-29 |
| B8 | F-11: forms the reader accepts and strict mypy rejects (`@abstract(1)`, `class Part(Part)`) | leave it (the type check reports them) | leave it, no change 2026-11-29 (`@abstract(...)` is now also a reader error, F-5) |
| B9 | F-9: `goal_check` reports 78 GL5 errors (slice 7 requirements are in the scope of CORE and CORPUS but not frozen). | freeze nothing; record slice 7 as CORPUS only in the goal file | apply 2026-11-29: CORE scope now has FR-10 and the 23 slice 7 requirements as out; goal_check: only GL4 left |

## C. Older decisions still open
| # | Question | Source | Your decision |
|---|---|---|---|
| C1 | Slice 6: the reader ignores a `staticmethod` decorator (add a clause to REQ-SRD-049/050?); a machine stays when one element is bad; a `...` or `pass` body is written `// ...` | handover, slice 6 item 4 | |
| C2 | Slice 6: G-MVP.SNAKE branch name (`goal/mvp.snake` in `goal.md`, work on `goal/mvp`); then the goal acceptance | handover, slice 6 item 6 | |
| C3 | Prototype declarations: paste PRT-01..08, 10, 11 into `prototype-tests.yaml` and decide the 8 waivers | `prototype/proposed-prototype-tests-prt01-08.yaml` | |
| C4 | Slice 5: `flow(A.p, A.p)` and the same `perform` twice are accepted silently (warning?); order of problems; position of flows (D-9) | log "Unspecified behavior" | |
| C5 | Confirm deviations D-4, D-5 (slice 4), D-7 to D-9 (slice 5), D-10 (slice 6), D-11 (slice 7) | `docs/deviations.md` | |
| C6 | Re-approve in the review log the slice 5 items of A-13 to A-15 (REQ-SWR-012, 029, REQ-SRD-004, 031, 032, 038, scenarios TC-SWR-032, 033, TC-SRD-042..046) | handover, slice 5 item 4 | |
| C7 | Requirement Status lines of slices 4 to 7 (Draft today); `requirement_set_status` needs `M-x requirement-delegate-gates` per file | requirement-mode | |
| C8 | Push `origin/goal/mvp` and `origin/goal/mvp.core`; then the commit phase (merge to `main`, tag) | handover | |
| C9 | The patterns goal: five open decisions in `ideas/patterns-goal-notes.md`, then explore phase | handover, open item 4 | |
| C10 | Delete the old proposal files `test-requirements-slice5-unit-proposal.md`, `test-requirements-slice6-proposal.md` (already pasted) and, after A2, `test-requirements-slice7-proposal.md`; the Emacs autosave `#requirements.md#` | housekeeping | |

## D. What I would do next once A1 to A4 are done
1. Re-run the full suite and the large checks (expected: 509 passed fast, 17 large).
2. (Done 2026-11-29: F-4 to F-6, F-9 and F-11 are closed per B5 to B9.)
3. Plan slice 8 (training 01 packages, imports, alias, comments; the requirement derivation example), including the public import form left open.

## E. Slice 8 (package forms), from `verification-report-slice8.md` (2026-11-30)
| # | Question or step | Recommendation | Your decision |
|---|---|---|---|
| E1 | F-7b: record your approval of A-18 and A-19 in `implementation-log.md` (both are installed, the log says "Waits for maldun") | add `Approved by maldun, <date>` under both entries (I can write it on your word) | done 2026-11-30 (approved by maldun, logged) |
| E2 | F-7a: regenerate the mirror (`model_sync.py --spec-dir specs/snakeoil --write`), stale since `e102d54` | run it (I can run it on your word; it only rewrites `specification.sysml`) | done 2026-11-30 (`--check` clean) |
| E3 | F-1 (medium): `from snakeoil.lib.isq import Nope` and `isq.Nope` translate with exit 0, the pilot rejects | fix: scenario in `test-spec.md`, red protected check (amendment A-20), then the reader checks the name against the stub in `snakeoil.lib` and reports it with name and line | apply (A-20, REQ-SRD-087), decided 2026-11-30 |
| E4 | F-2: two comments, or a comment and an alias or definition, with the same name are written (pilot: duplicate warning) | error, as for aliases (widen REQ-SRD-079 to comment names); goes into A-20 | apply (A-20, REQ-SRD-088, 079), decided 2026-11-30 |
| E5 | F-3: docstrings of unit types, nested parts, actions, state machines; `@private` on a nested part; `@private @public`; `x = isq.A.b`; a late string; a second `doc(..., about=X)` vanish silently | a warning "not part of the model" for each (one sentence in REQ-SRD-080 and REQ-SRD-077); `@private` on a nested part and `@private @public` an error | warnings for strings and a second doc (A-20); docstrings written as doc instead (A-21, approved and installed; T-43 to do); nested part and both marks errors, decided 2026-11-30 |
| E6 | F-4: an alias cannot be a type or base (reader error, mypy accepts); misleading message for `doc` about a later alias | state the limit in a requirement ("an alias is no type name", message names the alias) instead of supporting it now; the `doc` message mentions the later definition | apply (A-20, REQ-SRD-091, 092); alias before its target is an error, decided 2026-11-30 |
| E7 | F-6: nine surviving mutants (quoting of alias and comment names, comment `*/` and trailing space, alias of alias, alias vs import clash, `from snakeoil.lib import isq as q`, member `as`, `@private` / `@public` precedence) | add the checks to A-20 (protected tests, staged by me, installed by you) | apply (A-20 checks), decided 2026-11-30 |
| E8 | Behavior only the code defines (report, "Code against specification"): `from snakeoil.lib import isq as q` accepted, a second `import ... as x` accepted, `from . import x` / `import os` ignored silently, alias before its target accepted | write the accepted forms into REQ-SRD-071/073; `import os` and relative imports a warning | apply (A-20, REQ-SRD-073, 093, 094), decided 2026-11-30 |
| E9 | F-10: two ruff findings in protected slice 8 tests (RUF015, I001) | fix them in A-20 (no behavior change) | apply (A-20), decided 2026-11-30 |
| E10 | D-13 (alias written without `public`) | confirm | |
| E11 | F-8: sign GL4 (goal file of G-MVP.CORPUS); GL5 scope of the 28 slice 8 requirements; review batches; Status lines | as B9: record slice 8 as CORPUS only (I can edit the scope on your word); review in batches when you have time | |
| E12 | Housekeeping: delete `test-requirements.md.bak-before-slice8`, `#requirements.md#` (check for unsaved edits first), the pasted proposal files `test-requirements-slice{5,6,7,8}-*.md` | delete | |

E1 to E9 are done: A-20 installed and fixed (T-42, `e57400b`); A-21 installed and implemented (T-43, `6978b8a`). Open: E10 to E12; slice 9 (RequirementDerivationExample) is planned, see section F.

## F. Slice 9 (RequirementDerivationExample), planned 2026-12-01
Planning, implementation and verification were delegated to the agent. The forms are the agent's decisions (`corpus-design.md`, "Slice 9 design"); a form you dislike is changed before you install the checks. Protected files cannot be written by the agent, so the install is yours.
| # | Item | Action |
|---|---|---|
| F1 | The forms: `class R(Requirement)`, `class D(Derivation)` with `Original[R]` / `Derived[R]`, `x = T(a=A())`, `@usage class C(Part)` with `ref`, `satisfy(R, by="a.b")` and a call of `D` | agree or name changes |
| F2 | Review of the requirements REQ-SYN-038..042, REQ-STR-035..040, REQ-REF-009, REQ-LIB-034, 035, REQ-RDR-016, REQ-WRT-011, REQ-SRD-095..107, REQ-SWR-055..062 and their scenarios (groups "Derivation ..."); Status lines | batches, as before (marking is yours) |
| F3 | Install the red checks: `bash specs/snakeoil/staging/slice9/install-slice9.sh`, `patch-if-002-v8.sh`, `patch-test-requirements-slice9.sh`, paste `prototype/proposed-prototype-test-prt18.yaml` into `prototype-tests.yaml` (PRT-18, 19 are run and recorded), commit, tag `plan-baseline-slice9` | you run it; then I implement T-44 to T-48 and have a fresh agent verify |
| F4 | GL5: the new SYN requirements are in the scope of CORE and CORPUS like those of slice 8 (E11) | decide with E11 |

