# Verification report: G-MVP (SnakeOIL, first compiler), third verification

**Goal:** G-MVP (iteration), with subgoals CORE, SNAKE, CORPUS; supervised
**Branch:** `goal/mvp` @ `856526a` (last code change `dad0a61`)   **Parent line of work:** `main` (280 commits behind, nothing of its own)
**Plan baselines:** `plan-baseline`, `-slice2` to `-slice9`, `-a20` to `-a25`
**Date:** 2026-12-13   **Reviewer:** AI reviewer (Claude Sonnet 5.5; signs this report as the verifier), a session without the implementation chat. The implementer used the same model, so this is a fresh context, not a different model.

## Verdict
**Not verified** (proposal).

The code behaves as far as the checks reach: all 1058 checks pass in a clean clone (none skipped), all 8 stages pass, the frozen requirements are unchanged in their normative fields, and A-26 part 13 holds. No blocker is in the code. Two blockers remain, both carried over and both a person's to close:

- **B-1:** changes of protected checks without an approval record (F-5 of the first and second report).
- **B-2:** OC-1: no SysML-literate person has confirmed the OMG ports.

One new defect of high severity (H-1, output encoding) should be fixed before a merge. With B-1 and B-2 closed and H-1 fixed or accepted, *Verified with accepted deviations* would be a reasonable proposal.

Proposed by: Claude Sonnet 5.5, 2026-12-13.   Approved by: – (a person; not filled in by the agent)

## Findings

### Blockers
| # | Finding | Destination |
|---|---|---|
| B-1 | **Protected checks changed without an approval record.** Carried over, never closed: `536ae2d` and `b025adf` (slice 7 corrections of TC-SRD-066, TC-SRD-067 and one line of `test_if_002_slice4.py`), `8da283b` (golden of the derivation example), `specs/snakeoil/staging/slice9/fix-vocabulary-test.sh`, and one line of `test_if_002_slice8.py` inside the slice 9 plan commit `48e95b3` (the weakest case, as that commit is the baseline). The log has no `A-nn` and no `Approved by` for them. New since: `8648c04` reformats three protected slice 8 test files (I compared the syntax trees: identical; the handover says maldun installed it). I read the diffs of the first three: none loosens a tolerance or adds a skip. | maldun: one retroactive record with approval, or revert |
| B-2 | **OC-1 is not confirmed.** The exit criterion and the top-level outcome need a SysML-literate reviewer; TR-A22-001 names such a review as its check. No record of it exists. The technical part holds: the ports translate, the pilot accepts them (large checks run, not skipped). Deviations D-4, D-5, D-7 to D-9, D-13 to D-16 are still the agent's proposals as far as the records show. | maldun or a SysML-literate person |

### High
| # | Finding | Destination |
|---|---|---|
| H-1 | **New. The output is written in the encoding of the locale.** `translate.py` calls `output.write_text(text)` and `stdout.write(text)` without an encoding. In a model with a non-ASCII character: (a) in an ASCII locale without Python's UTF-8 mode the translator ends with a traceback and exit code **1** ("the model has an error"; REQ-TRN-002 says 2), and an **existing output file is left with 0 bytes**; (b) in an ISO-8859-1 locale it writes Latin-1 bytes with exit 0, and the pilot fails on that file ("the pilot printed no verdict"). The same model then gives different bytes on two machines (OC-6). Not reached in a UTF-8 locale, nor in a plain `C` locale with Python's default coercion. No check covers it. Reproduction below. | Phase 3, regression test first |
| H-2 | **New. Eleven requirements are checked only where no stage looks.** `stages.yaml` runs `tests/acceptance`, `tests/integration` and `tests/smoke`, never `tests/unit` (310 checks), and `tests/unit` is not protected. REQ-SRD-057, 058, 120 to 125, REQ-RQR-035 and REQ-SWR-036 are checked only there; REQ-RQR-034 has no check under its ID TC-RQR-036 (its behaviour is in a unit file without ID or marker). Shown on a scratch copy: with the call of `type_parameters` removed from the reader (REQ-SRD-120), all 698 acceptance and integration checks still pass; 11 unit checks fail. In a mutation sample, 32 of 320 mutants are killed by unit checks alone. A merge gate would not see such a regression. | maldun: a stage for `tests/unit` (`stages.yaml` is protected), or promote the checks to acceptance |
| H-3 | **Goal records.** `goal_check`: 121 errors (GL4: CORPUS not agreed; 120 GL5). Phase tables still say Plan in progress; the exit criteria name VAL-001 and VAL-002 as "proposed" and unlike `test-spec.md`. No acceptance of any subgoal. | maldun |
| H-4 | **Approvals.** 255 of 443 requirement blocks say `Draft`, 25 of 69 test requirements `Draft`; review status 409 reviewed, 111 changed since review, 433 pending; no review log entry for A-24 to A-27 (V-2); the verdicts on the A-24 to A-27 reports are not given; `Approved by: maldun, 2026-11-2` is still truncated; PRT-18 and PRT-19 are not declared. | maldun |

### Medium
| # | Finding | Destination |
|---|---|---|
| M-1 | **New. Two constructs are still dropped without a message** (REQ-DGN-003, OC-5, the rule of A-24): the default of a parameter of a `@port` method (`def f(self, x: int = 5)` gives `in x : Integer;`), and the value of a member typed by a port definition (`a: P = 5`, `b: Conjugate[P] = ...` give `port a : P;`). A-26 reports only the value of a `Port[...]` member. Also: statements in the body of a `@port` method are not read; no requirement says so. | Phase 2 (state it), Phase 3 |
| M-2 | **New. Exit 0 with output the pilot rejects:** an integer default beyond the pilot's range (`attribute[int] = 100000000000000000000000000`: `For input string`). REQ-SRD-066 guards multiplicity bounds only. Accepted with pilot warnings, also without a message from the translator: a requirement id equal to a part definition name (`id="R1"` beside `class R1(Part)`), an entry and an exit action with the same method name, a wrongly typed default and a non-boolean constraint (both F-14, open). A guard `return "abc"` is accepted without any warning. | Phase 2 |
| M-3 | No CI; `merge_gate.py` accepts CI runs only, so the gate cannot pass. Nothing is pushed since `origin/goal/mvp` (43 commits). | maldun |
| M-4 | **The decomposition is not checkable as the current skill asks** (new rules: a gap against the newer standard, not a defect of the product). `decomp_check --require-files`: 15 errors (M1 to M3: subjects, part tree, interface port definitions), and 10 more with `--require-code` (no leaf has `code:`). **`node_boundary_check` therefore reports 0 errors without checking anything**; the review before the commit phase listed it as a pass. No `decomp-baseline` tag. | plan amendment |
| M-5 | Code standard of the updated workflow not met (new rules): `constants_check` 42 errors, `complexipy` 14 functions above 12, `ruff` with the workflow's configuration 326 findings on `src`; no `CLAUDE.md` names a standard. The project's own standard (ruff with complexity 10, strict mypy) passes. | maldun: adopt later or record the current one |
| M-6 | Release material: `release_check` 3 errors (no `CITATION.cff`, no bill of materials, no statement on AI use), 267 of 308 source files without SPDX line. No `quality.md` (carried). No `threat-model.md`, and IF-001, 003, 005 cross the system border without a `trust:` decision (new rule). | Phase 2, 5, 6 |
| M-7 | Documents behind the state: `deployment/current-state.md` (says A-26 and A-27 proposed, 959 checks, 2026-12-11), `prototype/status.md` (last updated T-47), `CHANGELOG.md` (nothing about the errors of A-24 to A-27 under Added or Changed), `README.md` (no install or usage text). | Phase 5 |

### Low
| # | Finding | Destination |
|---|---|---|
| L-1 | `@transition(A, B, trigger=None)` is an error although the library's signature has that default (C-6, confirmed). | Phase 3 |
| L-2 | Test gap in the expression writer: giving `==`/`!=` the binding level of `<` (`writer/requirements.py` line 42) passes every check, and would write `(a == b) < c` without its parentheses; the output is right today (probed). A mutant that drops the strictness of the left side of `implies` (line 103) survives too. | Phase 3 |
| L-3 | The trigger rules of part 13 (exactly one plain parameter, no default) are in no requirement; REQ-SRD-051 says "first parameter". A Text is proposed in the log. | Phase 2 |
| L-4 | A `@transition` or `@on_entry` function written at module level (a lost indentation) is dropped without a message. This is what REQ-SRD-027 and the Rationale of REQ-SRD-120 say; the machine just lacks the transition. | Phase 2 decides |
| L-5 | Docstrings of transitions, entry and exit actions, port methods and constraint functions are not written and give no message; REQ-SYN-035 and the reader requirement for documentation do not list them. | Phase 2 |
| L-6 | Carried: `req_graph` 31 errors G7 (REQ-SYN), `test_doc_check` 10 errors, stray tracked files (`#requirements.md#`, `.bak`, proposals), OMG ports only untracked on this machine (back up), `ty` 2 findings on marker attributes, base image pinned by tag, downloads without checksum, V-8. | backlog |

### Reproducing H-1
```
printf 'from snakeoil import Part\n\n\nclass Box(Part):\n    """Gr\303\274\303\237e"""\n' > m.pyoil
echo GOOD > out.sysml
LC_ALL=C PYTHONUTF8=0 PYTHONCOERCECLOCALE=0 PYTHONPATH=src .venv/bin/python -m snakeoil translate m.pyoil -o out.sysml
echo $?; wc -c out.sysml          # UnicodeEncodeError, 1, 0 bytes
LC_ALL=en_US.ISO-8859-1 PYTHONUTF8=0 PYTHONPATH=src .venv/bin/python -m snakeoil translate m.pyoil -o out.sysml
file out.sysml                    # ISO-8859 text
```

## Earlier whole-goal blockers
| Finding | State, checked today |
|---|---|
| F-1 classes without a base dropped | closed |
| F-2 OMG examples not shown | technically closed; confirmation open (B-2) |
| F-3 29 requirements without a check | closed; `sysml_check` and `trace_check` 0 errors |
| F-4 integration missing | closed within TR-A23-003; TC-INT-001 to 015 pass |
| F-5 protected changes without record | **open** (B-1) |
| G-1 constructs dropped in machines and requirement classes | closed for the listed cases; remainder M-1, L-4 |
| G-2 large acceptance checks in no stage | closed (`accept-pilot` through `tools/no_skips.py`) |

`review-before-commit-phase.md` (C-1) says A-24 to A-27 fixed the blockers of the second report: that holds for G-1, not for F-5 and not for the OC-1 confirmation. Its "`node_boundary_check` 0 errors" says nothing (M-4). Its counts for `decomp_check` (15), `goal_check` (121), `test_doc_check` (10), `constants_check` (42), `complexipy` (14) and jscpd (0.23 %) I got as well.

## A-26 part 13 (not verified before)
- P-1: 11 mutants of the new lines of `StateReader.trigger`, all killed. Lambdas with a default, `*a`, `**k`, keyword-only, positional-only or no parameter are errors.
- P-2, P-3, P-4: one mutant each, each killed by a unit check (see H-2: only there).
- No new defect in part 13; L-1 and L-3 remain.

## Automated checks (local, clean clone; no CI run exists)
| Check | Result |
|---|---|
| Environment | fresh clone of `856526a`, new venv from `requirements-dev.lock`, Python 3.12.16, podman, `third_party/` copied in (pilot, OMG files, ports) |
| Stage log (`run_stages.py --keep-going`, `ci: false`) | 8 of 8 pass: format, accept (677), integrate (21), lint, types, accept-pilot (18), integrate-pilot (13), smoke (18). Not evidence for the merge gate |
| All checks | fast 1008 passed, large 50 passed; together 1058 passed, none skipped (junit) |
| Offline, determinism | image `snakeoil-dev` (Python 3.12.3), `--network=none`: fast 1008 passed; the 13 examples translate there byte-identically to the host with another hash seed. A second machine not shown (OC-6) |
| Performance (once, indicative) | 20,000 parts 3.5 s, 166 MB |
| Flakiness, statistics, benchmarks | none specified; no failure in the repeated runs; no rate measured |
| Protected material since `plan-baseline-slice9` | A-16 to A-23 changes have approval lines; A-22 to A-25 commits and tags match their log entries; `stages.yaml` changes `95c24db` (A-26 F-1) and `65d25af` (F-A6) are logged; test requirement changes are A-26, A-27 and Status lines; `8648c04` format only. Exceptions: B-1. No `amendments/` folder, so no patch replay |
| Frozen requirements against `goal/mvp.core` | differences only in the fields `Frozen`, `Status`, `History` (15 requirements each, not the same ones) and `Whole-node` (3); no Text, criterion, parent or check differs |
| Traceability, model, mirror | `trace_check` 0 errors, 32 warnings; `sysml_check` 0 errors; `model_sync` 0 errors; `req_lint` 0 errors, 57 warnings; `behavior_check` warnings only |
| `check.py` | 2 pass, 6 warn, 5 fail (graph, decomposition, goals, spec_levels, test_docs), 2 skipped (quality, formal) |
| Refactoring commits; agent configuration | `refactor_check` no findings; `agent_config_diff` since `plan-baseline`: `stages.yaml` only (a person reads it) |
| Binding (M52) | 26 of 435 low-level requirements fixed (6 %) |
| Types, dead code, duplication | strict mypy and `pyright` 0; `ty` 2; `vulture` 7 (names used by models or marks); jscpd 0.23 % |
| Security | `bandit` 0 high, 2 medium, 13 low; `semgrep` 1.189.0 (`p/python`, `p/owasp-top-ten`): 1 finding. Both medium and the semgrep finding judged harmless (fixed https URL in `fetch.py`; `no_skips.py` parses its own pytest report). `pip-audit` clean (three pinned tools; no runtime dependency; the lock has no hashes). Pattern search of the whole git history: no secret. **gitleaks not run** |
| Hostile input | directory, binary, NUL bytes, 5000 parentheses, 200,000 terms, missing file, full device, missing folder, bad call, output equal to input, BOM and CRLF: a message and the stated exit code; 38,000 mutated models: no crash of reader or writer. Exception: H-1 |
| Lost-construct probe | statements, decorators, keywords, type parameters and parameters inserted into the examples and ports: silent only for `...`, strings in method bodies, module-level functions (specified) and `@port` methods (M-1) |
| Mutation (not asked by a test requirement) | 320 of 1828 mutants of reader, writer, translate, diagnostics, seed 20261213, fast checks: 286 killed, 34 survived (some equivalent); with acceptance and integration only: 254 killed |
| Licence | LGPL-3.0-or-later, no runtime dependency, OMG material untracked; see M-6 |

## Specification against code (M42)
I did not repeat the review of each task commit of slices 1 to 9 and of A-20 to A-27: the slice and amendment reports cover them. I reviewed part 13, the goal level and the reader for behaviour across slices.

| Direction | Item | Finding | Destination |
|---|---|---|---|
| specified, not done | REQ-DGN-003, OC-5 | M-1 | Phase 2, 3 |
| specified, not done | REQ-TRN-002, OC-6 | H-1 | Phase 3 |
| specified, not done | OC-1 | B-2 | person |
| done, not specified | port method bodies ignored; trigger rules; accepted wrong or too large defaults | M-1, M-2, L-3 | Phase 2 |

No requirement is marked `Code review: needed`. Architecture against code: M-4; the earlier by-hand observations (modules not named after parts) stand.

## Test requirements (M41)
All are product-specific (no catalog).

| Test requirements | How verified today | Met? |
|---|---|---|
| Offline and no-container setups (TR-GEN-001; TR-SL2-001, SL3-001, A22-002, A23-005, A24-001, A25-001; SL5-006, SL6-005, SL7-005, SL8-005, SL9-005) | the offline run of the fast checks | met for network and container; "writes no file outside a temporary folder" only by an unchanged `git status` |
| TR-GEN-002, SL2-007, SL3-007 (smoke on the owner's machine) | the smoke stage | met |
| TR-GEN-003 (project folder unchanged) | `git status` after the stages | met |
| TR-SL4-002, SL5-002, A22-001 (data part), A24-003 | large checks through `no_skips.py`, none skipped | met; the review of TR-A22-001 is open (B-2) |
| TR-A23-002, A23-003 | contract suites and integration checks pass; read and accepted by the second verification | met within the stated limit |
| TR-A23-004 (shown failure recorded) | log has a summary line only | partly (G-4, carried) |
| TR-A24-002, A25-002 | V-1 fixed, checked by the parts 11 and 12 report | met, but the A-26 and A-27 checks sit in `tests/unit` (H-2) |
| TR-SL2-008 (mutation), SL2-009 (keyword spike), CHK-001 and 002 (transcripts), SL8-006 and 007 (golden differences) | not repeated | not verified today |
| Reviews at the plan gate (the setup items of slices 4 to 9 that ask for one) | need a person | not verified |
| The remaining exact-string, line-number and type-check items | their checks pass; not read one by one | as in the earlier reports |

## Goal acceptance (M34, M36)
G-MVP is supervised; the acceptance of the subgoals belongs to maldun.

| Outcome criterion | Result |
|---|---|
| OC-1 OMG examples, same structure | technically pass; **confirmation open** (B-2) |
| OC-2 editor and style check, documented deviations | the checks of strict mypy and ruff on the examples pass; several deviations unconfirmed; editor highlighting needs a person |
| OC-3 formal part checkable, prose documented, warning | pass |
| OC-4 Snake model | pass |
| OC-5 file, line, name; no output presented as valid | pass for the cases of F-1 and G-1; **not fully** (M-1, M-2) |
| OC-6 identical, instant, offline | pass on one machine in a UTF-8 locale; H-1 |

Exit criterion: not met (B-2; the VAL IDs of the goal files, H-3).

## Quality evidence per characteristic (M32; no `quality.md`)
| Characteristic | Evidence | Gap |
|---|---|---|
| Functional suitability | acceptance, integration, pilot checks, probes | M-1, M-2, B-2 |
| Performance efficiency | one timing | no hard check |
| Compatibility | pinned pilot, podman | docker, other locales (H-1), Windows not tried |
| Interaction capability | messages in the probes name file, line and element | traceback (H-1); no user documentation |
| Reliability | determinism, repeated runs | output not written atomically; old output kept after a model error (F-14) |
| Security | models are read, never executed; bandit, semgrep, pip-audit, fuzzing | gitleaks, threat model |
| Maintainability | strict mypy, complexity limit, little duplication | M-5, H-2 |
| Flexibility | – | no requirement, no "not now" |
| Safety | – | no "not now" written |

## Open deferrals (M26) and accepted deviations
No `deferred.md`; no deferral. No accepted deviation is recorded. Candidates a person could accept instead of fixing: M-3 (local runs for this merge), M-4, M-5, L-1 to L-6. I do not propose accepting B-1, B-2 or H-1.

## What I could not check
CI (none); gitleaks (not installed); the SysML-literate review; the human review batches; editor highlighting; a second machine, docker, Windows; fresh downloads of the pilot kernel and the OMG release (I used the cached copies); `./dev` commands beyond what the checks call; a wheel build; `autopep8`; the items marked "not verified today" above. Code review per task commit was taken from the earlier reports.

## Notes for Phase 7
- Does a SysML reader accept the renamings, the order and D-14?
- Do users write defaults on port parameters and expect them in SysML?
- Is a stale output file after a failed run a problem?
- Editor experience with `.pyoil` files.

## Suggested order
1. maldun: B-1 record, B-2 review, stage for `tests/unit` (H-2).
2. Agent: H-1, then M-1 with its requirement wording, test first.
3. maldun: H-3, H-4, M-3.
4. Documents (M-7), then verify the fix commits and run the automated checks in full again.

Probes, logs, mutation scripts and the junit file: `/tmp/claude-1000/s/060246469262/scratchpad/v3/` (not durable).

## Appendix: verification matrix
Built from the `Verified by` lines of the 443 requirement blocks, test function names and `req` markers, and the junit file of the run of all 1058 checks. Every `Verification method` is Test. A pass means the found checks pass; I did not re-read each check against its requirement. M-1 and H-1 show behaviour that passing checks do not cover (REQ-DGN-003, REQ-TRN-002). Where: A acceptance, I integration, S smoke, U unit (no stage).

| Result | Count |
|---|---|
| pass, with a check in a stage | 422 |
| pass in a stage, but a named ID not found under its name (listed below) | 10 |
| pass, in `tests/unit` only (H-2) | 10 |
| no check found by name or marker (REQ-RQR-034) | 1 |
| failing or skipped | 0 |

| Where | Status | n | Requirements passing |
|---|---|---|---|
| A | Approved | 127 | REQ-SYN: 001 to 004, 006 to 008, 010 to 016; REQ-STR: 001, 004, 006, 011 to 015; REQ-RQT: 001, 004; REQ-BEH: 006; REQ-DGN: 001 to 005; REQ-REP: 001 to 004; REQ-REF: 001 to 003; REQ-SWR: 001 to 007, 009 to 011, 013 to 014, 016 to 028, 030 to 035; REQ-RDR: 013; REQ-SRD: 001 to 003, 005 to 019, 021 to 022, 029 to 030, 033 to 037, 039 to 041, 047, 049 to 050, 052 to 056, 108 to 119; REQ-RQR: 018, 030 to 033; REQ-LIB: 022 to 024 |
| A | Draft | 222 | REQ-SYN: 017 to 042; REQ-STR: 016 to 040; REQ-ENV: 002 to 004, 006 to 008; REQ-CHK: 003, 005 to 007, 009 to 011; REQ-DIA: 001 to 007; REQ-WRT: 001 to 002, 004; REQ-RQW: 001 to 014; REQ-SWR: 037 to 040, 043 to 062; REQ-RDR: 001 to 005, 007 to 008, 011 to 012, 014 to 016; REQ-RQR: 002, 004 to 017, 019 to 027, 029; REQ-SRD: 062 to 063, 065, 067 to 071, 074 to 077, 079 to 107; REQ-LIB: 001 to 021, 025 to 035 |
| A+I | Approved | 22 | REQ-SYN: 005, 009; REQ-STR: 002 to 003, 005, 007 to 010; REQ-RQT: 003, 005; REQ-REF: 004, 010; REQ-TRN: 003; IF: 001 to 008 |
| A+I | Draft | 2 | REQ-ENV: 005; REQ-RDR: 010 |
| A+I+U | Approved | 2 | REQ-TRN: 001 to 002 |
| A+S | Approved | 2 | REQ-RQT: 002; REQ-WRT: 008 |
| A+S | Draft | 7 | REQ-ENV: 001; REQ-CHK: 002; REQ-WRT: 006 to 007, 009 to 011 |
| A+S+U | Draft | 1 | REQ-CHK: 001 |
| A+U | Approved | 16 | REQ-BEH: 001 to 005; REQ-SWR: 008, 015; REQ-SRD: 020, 023 to 028, 048, 051 |
| A+U | Draft | 19 | REQ-CHK: 004, 008; REQ-WRT: 005; REQ-RQW: 015; REQ-SWR: 041 to 042; REQ-RDR: 006, 009; REQ-RQR: 001, 003, 028; REQ-SRD: 059 to 061, 064, 066, 072 to 073, 078 |
| I+S | Draft | 1 | REQ-WRT: 003 |
| S | Approved | 1 | REQ-REF: 005 |

| Requirement | Status | Named checks | Where | Result |
|---|---|---|---|---|
| REQ-REF-006 | Approved | TC-REF-006 | S | pass, ID not found: TC-REF-006 |
| REQ-REF-007 | Draft | TC-REF-007 | S | pass, ID not found: TC-REF-007 |
| REQ-REF-008 | Draft | TC-REF-008 | S | pass, ID not found: TC-REF-008 |
| REQ-REF-009 | Draft | TC-REF-009 | S | pass, ID not found: TC-REF-009 |
| REQ-SWR-036 | Approved | TC-SWR-040 | U | pass, unit only |
| REQ-SWR-012 | Approved | TC-SWR-012 TC-SWR-033 | A+U | pass, ID not found: TC-SWR-033 |
| REQ-SWR-029 | Approved | TC-SWR-031 TC-SWR-032 | A+U | pass, ID not found: TC-SWR-032 |
| REQ-SRD-057 | Approved | TC-SRD-057 | U | pass, unit only |
| REQ-SRD-058 | Approved | TC-SRD-058 | U | pass, unit only |
| REQ-SRD-122 | Approved | TC-SRD-127 | U | pass, unit only |
| REQ-SRD-123 | Approved | TC-SRD-128 | U | pass, unit only |
| REQ-SRD-124 | Approved | TC-SRD-129 | U | pass, unit only |
| REQ-SRD-125 | Approved | TC-SRD-130 | U | pass, unit only |
| REQ-RQR-034 | Approved | TC-RQR-036 | - | no check found by name or marker |
| REQ-RQR-035 | Approved | TC-RQR-037 | U | pass, unit only |
| REQ-SRD-004 | Approved | TC-SRD-004 TC-SRD-046 | A+U | pass, ID not found: TC-SRD-046 |
| REQ-SRD-031 | Approved | TC-SRD-031 TC-SRD-042 TC-SRD-043 | A+U | pass, ID not found: TC-SRD-042,TC-SRD-043 |
| REQ-SRD-032 | Approved | TC-SRD-032 TC-SRD-045 | A+U | pass, ID not found: TC-SRD-045 |
| REQ-SRD-038 | Approved | TC-SRD-038 TC-SRD-044 | A+U | pass, ID not found: TC-SRD-044 |
| REQ-SRD-120 | Approved | TC-SRD-125 | U | pass, unit only |
| REQ-SRD-121 | Approved | TC-SRD-126 | U | pass, unit only |
