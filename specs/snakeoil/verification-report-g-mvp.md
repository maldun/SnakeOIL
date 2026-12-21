# Verification report: G-MVP (SnakeOIL, first compiler)

**Goal:** G-MVP (iteration), with subgoals CORE, SNAKE, CORPUS; supervised
**Branch:** goal/mvp @ `379fc95` (code = `16150fc`; the commit after it changes only `handover.md`)   **Parent line of work:** main (fast-forward, 225 commits)   **Plan baselines:** `plan-baseline`, `-slice2` to `-slice9`, `-a20`, `-a21`
**Date:** 2026-12-05   **Reviewers:** AI reviewer (Claude Sonnet 5.5; signs this report as the verifier), session without the implementation chat. It read the handover and the commit-phase drafts as documents.

## Verdict
**Not verified** (proposal).

The code that is tested behaves: 657 fast and 21 real-pilot checks pass in a clean clone. The goal as a whole is not verified because of five blockers: one code defect (F-1), one outcome criterion not shown (F-2), and three gaps in evidence and approvals (F-3 to F-5).

Proposed by: Claude Sonnet 5.5, 2026-12-05.   Approved by: – (a person; not filled in by the agent)

## Findings

### Blockers

| # | Finding | Destination |
|---|---|---|
| F-1 | **Classes without a base class are dropped silently.** Exit code 0, no message, the class is missing from the output. Cases: `class Wheel:` with members; a requirement class with a mistyped decorator (`@requirment(id="R-1")`); `@usage` on a class without `Part`; any undecorated base-less class. The first case and `@usage` pass strict mypy and ruff (the typo would be caught by ruff as an undefined name, if ruff is run on the file). Cause: `reader/structure.py`, `classify`, returns `plain` ("no base: ignored") before anything else. Contradicts OC-5, REQ-DGN-003 / REQ-RDR-006 (unsupported constructs are reported) and NFR-3. No low-level requirement states the ignoring; REQ-SRD-027 only exempts class definitions from the top-level warning. REQ-DGN-003 has no check (F-3). `@private` and `@abstract` on such a class are reported correctly. | Phase 2 (state the behavior: warning or error), then Phase 3, regression test first |
| F-2 | **OC-1 is not shown for the six further OMG examples.** `third_party/omg-ports/` holds only the two Flashlight ports. `examples/corpus_*.pyoil` are original models that use the forms; they are not the OMG examples written in the language. I wrote ports of all eight OMG files (training 01 to 05, RequirementDerivationExample) as probes: all translate and the real pilot accepts them (training 02 after moving definitions before their use; string forward references are an error). Compared with the originals they differ in ways `docs/deviations.md` does not list: (a) RequirementDerivationExample: `r1_1`, `r1_2`, `req1_1`, `req1_2` become `r11`, `r12`, `req11`, `req12` (as REQ-SWR-014 requires; the design sheet expected "item by item", no deviations); (b) Documentation Example: the named documentation `doc Document1` has no form, the name is lost; (c) definitions and comments are written in another order (requirement definitions after part definitions, comments after aliases), and Python needs types defined before use. The confirmation by a SysML-literate reviewer is open. | Phase 2: accept as deviations or change REQ-SWR-014 / add forms; make the ports and their pilot run a check (like TC-REF-004). Owner: reviewer confirmation |
| F-3 | **29 Approved requirements have no check of their own; 7 of them are frozen syntax requirements and 3 frozen reference requirements.** REQ-SYN-001, 002, 003, 006, 007, 009, 010; STR-001 to 010; DGN-001 to 005; REP-001 to 004; REF-001 to 003. Their `Verified by` names TC IDs that exist nowhere. Child requirements and my probes give indirect evidence for most (matrix below), and F-1 shows what the gap hides. The same missing IDs make the generated mirror unparseable (30 errors), which cascades to 1239 errors in the SysML check of `architecture.sysml`: **the architecture model is not verified by a parse.** `trace_check` 30 errors, `req_graph` 60. | Phase 2 amendment: write the checks, or point `Verified by` at existing ones |
| F-4 | **The decomposition was not carried out as recorded.** `tests/integration/` does not exist: none of the 15 skeleton and step tests of N-0, N-2, N-3. IF-001, 003, 005, 007, 008 have no mock, no contract suite and no requirement in the owner's file. N-2.3 and N-3.3 have no `requirements.md`. 25 further level and refinement errors (`decomp_check --require-files`: 57 errors). No `decomp-baseline` tag; the record's header still says draft. The end-to-end smoke tests and my combined model (Snake, lamp actions, derivation and thermostat in one file: accepted by the pilot) show the parts work together; they are not the declared integration steps. | Phase 2: write the steps and suites, or amend `decomposition.yaml` to what the product is (a person approves) |
| F-5 | **Changes of protected checks without an amendment record.** Each is explained somewhere and committed under the owner's account, but has no `A-nn` and no `Approved by` line: `536ae2d`, `b025adf` (slice 7 corrections: TC-SRD-066 test, one line of `test_if_002_slice4.py`); one line of `test_if_002_slice8.py` in the slice 9 install (`48e95b3`); golden correction `8da283b`; the pre-install correction `fix-vocabulary-test.sh`. I found no loosened tolerance and no skip added to an acceptance test. | Owner: record one retroactive amendment with approval, or revert |

### Other findings

| # | Sev. | Finding | Destination |
|---|---|---|---|
| F-6 | high | Approvals: 259 of 413 requirement blocks say `Draft`; review status 324 reviewed, 132 changed since review, 379 pending; 25 of 57 test requirements `Draft`; no earlier verification report records a person's approval of its verdict; reviews of the OMG comparison at the plan gate (TR-SL7-001, SL8-001, SL9-001) are not logged; PRT-18 and PRT-19 are not declared in `prototype-tests.yaml`; the line `Approved by: maldun, 2026-11-2` is truncated. | Owner |
| F-7 | high | Goal records: `goal_check` 113 errors (GL4: CORPUS not agreed; GL5: 112). Phase tables still say Plan in progress or open; CORPUS is `Proposed`; `goal/mvp.snake` and `goal/mvp.corpus` do not exist; the Joint amendments table is empty although A-16 is called joint; the exit criteria name VAL-001 (corpus) and VAL-002 (Snake), `test-spec.md` defines VAL-001 as the reference check and has no VAL-002; no goal acceptance of any subgoal. Frozen requirements: no normative line (text, criterion, parent, checks) of the 26 I compared differs from `goal/mvp.core`; `Status`, `History` and `Frozen:` lines do (the merge request draft says only `Frozen:`). | Owner / Phase 2 |
| F-8 | medium | OC-2 as shipped: with the repository's ruff (0.17.5) and configuration, `examples/thermostat.pyoil` (RUF100, line 63) and `examples/thermostat_structure.pyoil` (I001) have findings. `ruff check examples` and `mypy examples` find no files: `.pyoil` is only checked when named file by file, and no configuration or user document says so. Editor highlighting was not checked (a person). | Phase 3 (examples, configuration), Phase 2 (what "usual style check" means for `.pyoil`) |
| F-9 | medium | No CI: `merge_gate.py` accepts only CI runs, so the gate cannot pass. Stage 0 (`ruff format --check`) fails on three protected slice 8 test files (not required for merge). `test_doc_check`: 10 errors (5 protected, 5 unit tests without `Example:`). | Owner |
| F-10 | medium | Documents differ from the state: `prototype/status.md` says "Last updated: T-47", slice 9 "not verified independently yet", "Requirement formal part: not yet"; `README.md` has no install or usage text (it is only in `current-state.md`); the release notes give 15 s for 50,000 parts (measured now: 3.9 s); the merge request draft says "ports and corpus examples translate" for OC-1 (see F-2). The drafts, `CHANGELOG.md` and the last corrections are uncommitted and are not part of the verified commit. | Phase 3 / 5 |
| F-11 | low | Tracked stray files: `specs/snakeoil/#requirements.md#` (Emacs autosave, committed in `2797536`, differs widely from `requirements.md`; the handover calls it untracked), `test-requirements.md.bak-before-slice8`, pasted proposal files. | Owner (decision E12) |
| F-12 | medium | No `quality.md` (M32): the quality evidence below is my compilation, with no requirement per characteristic and no written "not now". | Phase 2 |
| F-13 | low | The A-11 behavior (REQ-SRD-018, 020, 023 to 028, SWR-008, 019; TC-SRD-023 to 029, TC-SWR-023) is checked in part only by unit tests, which are not protected, under other names. The tests pass. | Phase 2 (promote them) |
| F-14 | low | Behavior no requirement states: `class Celsius(float): ...` is an error (`pass` or a docstring work; `...` works for parts, attribute and port definitions); `x: attribute[int] = "text"` is translated with exit 0 (the pilot only warns "Bound features should have conforming types"; strict mypy would catch it); an output file from an earlier run stays when a translation fails; `-o -` creates a file named `-` (slice 2 F-11, still open). | Phase 2 |
| F-15 | low | Architecture against code (by hand, no import-linter configuration): `reader/packages.py` imports `snakeoil.lib` (no flow in the model); modules are not named after the parts (`vocabulary.py` for LanguageLib, `reader/states.py` for BehaviorReader; `derivations`, `packages`, `actions` have no part). Reader and writer do not import each other; `refcheck` is isolated. | Phase 2 |
| F-16 | medium (release) | `release_check`: no `CITATION.cff`, no bill of materials, no statement on the use of AI; 169 of 196 source files without SPDX line. `requirements-dev.lock` pins three tools, not their dependencies. The wheel builds (version 0.0.0) but holds only `snakeoil/`: `tools/pins.toml`, `tools/Check.java` and the container recipe are not in it. | Phase 5 / 6 |
| F-17 | low (risk) | The Flashlight ports (the only OMG example written in the language, evidence of TC-REF-004 and OC-1) exist only untracked on this machine; without them TC-REF-004 is skipped. | Owner: back up |
| F-18 | low | Lower findings of earlier reports that their documents list as open (slice 1 F-5 to F-9, F-11; slice 2 F-7 to F-9, F-11; A-07 F-2, F-5) are carried over; I re-tested only slice 2 F-10 and F-11 and slice 5 O-1 (fixed by A-15). | Owner |

### Reproducing F-1
```
printf 'from snakeoil import Part, attribute\n\n\nclass Wheel:\n    r: attribute[float]\n' > nb.pyoil
PYTHONPATH=src .venv/bin/python -m snakeoil translate nb.pyoil; echo $?     # empty package, 0
```

## Automated checks (local, clean clone; no CI run exists)
| Check | Result |
|---|---|
| Environment | fresh clone of `379fc95`, new venv from `requirements-dev.lock`, Python 3.12.15, rootless podman 5.7.1; `third_party/` copied in for the large checks |
| Stage log (`run_stages.py --keep-going`, `ci: false`) | stage 0 format **fail** (3 files); stage 1 accept (535), lint, types pass; stage 3 smoke pass (18, 161 s). Not evidence for the merge gate |
| Tests | fast 657 passed, 21 deselected; large (real pilot) 21 passed; all together 678 passed, none skipped |
| Offline | fast suite in a container with `--network=none`: 657 passed; translation of all 13 examples there (Python 3.12.3) is byte-identical to the host (3.12.15) |
| Statistical checks, evals | none specified |
| Benchmarks | no budget file; measured once each, indicative only: Snake 0.06 s, 500 parts 0.08 s, 20,000 parts 1.4 s, 50,000 parts 3.9 s |
| Flakiness | no failure in the repeated runs; no rate measured |
| Protected material vs. baselines | see F-5; the log has approval lines for the amendments I looked at (among them A-12, A-16, A-18 to A-21). I did not match every changed line to its amendment, nor replay patches (no `amendments/` folder) |
| Traceability and goals | `trace_check` 30 errors, 60 warnings (F-3); `goal_check` 113 errors (F-7), with `--parent-ref goal/mvp.core` 15 "frozen, but changed" (non-normative lines) |
| One check command (`check.py`) | 1 pass, 5 warn, 7 fail (sysml, graph, decomposition, traceability, goals, spec_levels, test_docs), 2 skipped (quality: no `quality.md`; formal: no `formal.yaml`). `spec_levels`: PT6 errors from ID ranges written as "001 to 008" in `prototype/status.md`, among others. `prototype_tests`: 0 errors, 380 warnings (368 requirements unmarked) |
| Mirror | `model_sync` check 0 errors; the mirror itself does not parse (F-3) |
| Binding (M52) | no errors; 26 of 410 requirements fixed (6 %); N-5 100 % |
| Refactoring commits | none (`refactor_check` 0) |
| Agent configuration | no change since `plan-baseline` |
| Developer commands | `./dev venv`, `test`, `lint`, `types` exit 0 on a clean clone; image tools equal the lock; try-it steps (translate, pilot check) work: ACCEPTED. The first-time download of the pilot kernel and `refcheck fetch` were not re-run |
| Static and security | ruff and strict mypy clean on `src`; ruff complexity 10 in config; vulture: 7 hits, all names used by models or marks; bandit: 0 high, 1 medium (B310 `urlopen` in `fetch.py`, URL built from the pin file: acceptable), 10 low; pip-audit: no known vulnerability (3 pinned tools; no runtime dependency); jscpd: 2 small clones (0.25 %). **Not run:** gitleaks (not installed; a pattern search of the git history found nothing), semgrep |
| License | LGPL-3.0-or-later, no runtime dependency, OMG material not tracked; see F-16 |
| Deployable artifact | wheel builds; see F-16 |
| Current-state deployment record | names `16150fc` as code commit: matches. Prototype status stale (F-10). No feedback deliveries |

## Verification matrix
Full table per requirement: `verification-matrix-g-mvp.md` (413 requirement blocks). Every `Verification method` is Test.

| Result | Count |
|---|---|
| all named checks found and passed | 369 |
| checks pass, a named ID not found under its name (F-13; REF-005 to 009 are automated as SMOKE-TRN) | 15 |
| no check (F-3) | 29 |
| failing check | 0 |

Indirect evidence for the 29 (my probes are analysis, not checks):

| Requirements | Evidence | Result |
|---|---|---|
| SYN-001, 002, 003, 006, 007, 009, 010 | child checks; probe: a model with `os.system` and `open` creates no file | holds in what was tried; SYN-009 see F-14 |
| STR-001 to 010 | goldens, child checks, real pilot | holds |
| DGN-001, 002 | probe: undefined type gives file, line, column, name | holds |
| DGN-003 | probe | **fails** (F-1) |
| DGN-004, 005 | probes: warning for `start`; no output on an error | holds |
| REP-001, 002 | 13 examples, two hash seeds, other folder and locale; offline container | holds on one machine; "two machines" (OC-6) not shown |
| REP-003, 004 | `./dev` runs; SMOKE-ENV-001 | holds |
| REF-001 to 003 | SMOKE-CHK-001, 002; TC-CHK-006 to 010 with fakes | holds; real download not re-run |

## Test requirements (M41)
57 items, all product-specific; table in `verification-matrix-g-mvp.md`. Every check named under `Applies to` that exists under that ID passed. Setup items checked by me: offline stage 1 (TR-GEN-001) met; smoke on the owner machine with rootless podman 5.7.1 (TR-GEN-002) met; project folder unchanged after the runs (TR-GEN-003) met; Flashlight checks ran, not skipped (TR-SL4-002, SL5-002) met. Reviews at the plan gate (TR-CHK-002, SL4-001, SL5-001, SL6-001, SL7-001, SL8-001, SL8-006, SL8-007, SL9-001) need a person; I did not verify them. Mutation (TR-SL2-008) and the keyword spike (TR-SL2-009) were not repeated.

## Goal acceptance (M34, M36)
G-MVP is supervised; the subgoals' acceptance belongs to the owner.

| Outcome criterion | Result |
|---|---|
| OC-1 OMG examples, same structure | Flashlight: pass (TC-REF-004), reviewer open. Six others: **not shown** (F-2) |
| OC-2 ordinary editor and style check, documented deviations | strict mypy passes on all 13 examples as `.py`; **ruff findings in 2** (F-8); deviation list incomplete (F-2); D-4, D-5, D-7 to D-9, D-13, D-14 unconfirmed |
| OC-3 formal part checkable, prose documented, warning | pass (checks of slice 3, pilot; warning seen) |
| OC-4 Snake model | pass (SMOKE-TRN-004) |
| OC-5 file, line, name; no output presented as valid | **fail** (F-1); otherwise pass in checks and probes |
| OC-6 identical, instant, offline | pass on one machine; a second machine not shown |

| Item | Result |
|---|---|
| Requirements in scope verified | 384 of 413 with passing checks (15 of them partly), 29 without |
| Frozen requirements unchanged | normative lines unchanged (F-7) |
| Stop conditions logged | the one known case (T-25 committed with a red protected test) is logged and amended (A-12) |
| Exit criterion | not met (F-2; VAL IDs, F-7) |

## Specification vs. code (M42)
I did not repeat the commit-by-commit review of slices 1 to 9 (their reports cover it); I reviewed the goal level and across slices.

| Direction | Item | Finding | Destination |
|---|---|---|---|
| specified, not done | REQ-DGN-003, REQ-RDR-006, OC-5 | base-less classes dropped (F-1) | Phase 2, 3 |
| specified, not done | OC-1, OC-2 | F-2, F-8 | Phase 2, 3 |
| done, not specified | ignoring base-less classes; `...` in unit types; wrong typed defaults accepted; stale output kept | F-1, F-14 | Phase 2 |

No requirement is marked `Code review: needed`.

## Usability (bad inputs)
Empty file, random bytes, a directory, a missing file, a bad call, an unwritable output, undefined types, unsupported statements, duplicates, CRLF: clear messages and the stated exit codes, no crash. Weak: F-1, F-14.

## Quality evidence per characteristic (M32; no `quality.md`, F-12)
| Characteristic | Evidence | Result / gap |
|---|---|---|
| Functional suitability | acceptance checks, real pilot, probes | F-1, F-2 |
| Performance efficiency | timings above | no hard check |
| Compatibility | pilot 2026-09.1; podman | docker not tried |
| Interaction capability | bad-input probes; mypy, ruff on models | F-8, no user documentation |
| Reliability | determinism, repeated runs | non-atomic output |
| Security | models never executed (probe, TC-RDR-001); bandit, pip-audit | secrets scan not run |
| Maintainability | mypy strict, complexity limit, little duplication | F-15; `reader/structure.py` has 1049 lines |
| Flexibility | – | gap, no requirement |
| Safety | – | gap, no "not now" written |

## Open deferrals (M26)
None recorded (no `deferred.md`).

## Accepted deviations
None. Candidates a person could accept instead of fixing: F-4 (amend the record), F-9 (local runs for this merge), F-13, F-15. I do not propose accepting F-1.

## Suggested order
1. Owner decides F-1 (error or warning) and F-2 (a to c); amendment with scenarios.
2. Agent: regression test, fix F-1; F-8; ports of the six examples with a pilot check.
3. One Phase 2 amendment for F-3 and F-13; decision on F-4.
4. Owner: F-5, F-6, F-7, F-9.
5. Verify again: the automated checks in full, review of the fix commits.

## Notes for Phase 7
- Does a SysML reader accept the renamings and the order of F-2?
- Do users expect a stale output file to be removed after a failed run?
- Editor experience with `.pyoil` files.
- A second machine for OC-6.

## Where the probes are
Ports of the OMG examples, bad-input models and logs are in the session scratchpad, which is not durable: `/tmp/claude-1000/s/033808442089/scratchpad/ports/`, `/tmp/claude-1000/s/033808442089/scratchpad/out/`. The ports derive from EPL-2.0 files and belong in `third_party/omg-ports/` (untracked) if kept.

## Owner decisions after the draft (maldun, in chat, 2026-12-05)
These route findings; they are not an approval of the verdict.
- F-1: a class without a base is an **error**.
- F-4: the missing integration is to be **written** (decomposition record not cut down).
- F-2: open. Reviewer recommendation: change REQ-SWR-014 so that an underscore between two digits is kept (`r1_1` stays `r1_1`); accept the lost documentation name and the changed order as listed deviations.
