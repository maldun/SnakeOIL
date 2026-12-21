# Verification report: SnakeOIL G-MVP as a whole, fourth time

**Goal:** G-MVP (iteration; with the subgoals G-MVP.CORE, G-MVP.SNAKE, G-MVP.CORPUS), supervised
**Branch:** goal/mvp @ `c71080b` (HEAD at the start of this run; the brief names `8dc5ad9` plus its own commit)   **Parent line of work:** main (`main` has no commit that `goal/mvp` lacks; 379 commits ahead, 62 not pushed)   **Plan baseline:** `plan-baseline` (first), `plan-baseline-a34` (last tag)
**Date:** 2026-12-20   **Reviewers:** maldun (human, not yet), Claude Sonnet 5.5 (AI; signs this report as the verifier; fresh session, no earlier SnakeOIL context)
**Scratch directory (all clones, venvs, probes, mutants, logs):** `/home/maldun/.claude/jobs/7f470861/tmp/v4/` (`clone/` HEAD, `base/` = `04ef6e5`, `base2/` = `cfad8e3`, `venv/` from the lock file, `toolvenv/` static tools, `mut/` mutants, `hostile/` probes, `cmp/` translations, `logs/`).

## Verdict
**Proposal: Verified with accepted deviations**, on two conditions that are not mine to close: B-1 (retroactive approval of changed protected checks) and B-2 (SysML-literate review of the OMG ports) are done by maldun. If either stays open the proposal is **Not verified**, as in `verification-report-g-mvp-3.md`.
In the code and in the checks I found no blocker and no High finding: all 11 steps of `stages.yaml` pass in a clean clone, the refactoring changes no translation, the protected material maps to signed amendments, and every earlier blocker or High finding of the four earlier whole-goal reports is closed or is maldun's (see "Earlier blockers"). I found 9 Medium, 11 Low and 4 Info findings; the Medium ones are about evidence, records and supply chain, not about behaviour of the translator.

Proposed by: Claude Sonnet 5.5, 2026-12-20.   Approved by: – (for maldun)

## Automated checks (no CI exists; every run below is local, in a clean clone, so none counts for `merge_gate.py`)
| Check | Result |
|---|---|
| Stage log (`run_stages.py --upto 3 --keep-going`, clone `clone/` at `c71080b`, venv from `requirements-dev.lock`, log `logs/stages.jsonl`) | All 11 steps pass: format 0.0 s, lint 0.0 s, types 1.0 s, node-borders 0.1 s, unit 5.8 s (455), accept 5.4 s (715), integrate 1.4 s (21; together 1191 fast checks), accept-pilot 162 s (33), integrate-pilot 55 s (13), smoke 84 s (18), unit-pilot 284 s (6). The counts equal those in the merge request. Runs marked "dirty" only because of my `.venv` link. Large checks ran with podman and the image `snakeoil-dev` (none skipped: `no_skips.py`). |
| Tests (unit, acceptance, contract, e2e) | as above; the contract suites are inside `tests/acceptance/contract` |
| Statistical checks | none exist (deterministic translator); no seeds apply |
| Benchmarks | none exist (`benchmarks/` absent). Spot timing: 50,000 part definitions translate in 4.9 s (release notes say "about 15 s, not measured again": stale, better than claimed) |
| Flakiness | not measured (one run per step). The handover lists one Java stack trace in `model_compare.py` under parallel load (not reproduced); no flake seen in my run |
| Protected material vs. baseline | `git diff --stat plan-baseline-a34 HEAD -- <protected>`: 6 files, each maps to a signed amendment (table in "Protected material") |
| Traceability and goals | `trace_check`: 0 errors, 36 warnings; `goal_check`: GL1 error and GL10, GL11 ×4 warnings as expected; `--parent-ref goal/mvp.core`: 82 findings as expected (17 + 65); `req_graph`: 35 G7 errors (the same missing markers); `req_lint` 0 errors on all 13 requirement files; `model_sync --check` 0 findings (1524 items); `spec-form` (Emacs batch, read only) 0 findings; `test_doc_check` 0 errors, 15 warnings; `spec_check` warnings HS8 only |
| Refactoring commits touch no check file (`refactor_check.py`) | `cd491ea` changes two **unit** tests (import path of moved helpers only, no logic); `57455cb` none. No file of `tests/acceptance|helpers|smoke|integration` touched. Both lack the `Kind:` line (R3 warnings) |
| Agent configuration changes (`agent_config_diff.py --base plan-baseline`) | one row: `stages.yaml` (+9 −3), a person reads it (A-40 is the latest; the rest are earlier signed steps). `.claude/` is not in the clone; not checked |
| Documentation: examples run | all 14 `examples/` and 10 OMG ports translate with exit 0 (`cmp/head`); links not systematically checked; no clean-machine walkthrough |
| Architecture rules | `decomp_check --require-files --require-code`: 0 errors, 10 warnings (test of an integration step does not name an `IF-`, and N-3.1 has 4 interfaces with a recorded exception); `node_boundary_check`: 0 errors, 0 warnings; `sysml_check`: 0 errors, parsed by the pilot engine (note: the skill's own jar `0.63.0`, not the project pin `0.63.1`) |
| Static / security / dependencies / secrets | see "Static and security" below |
| Licence compliance, bill of materials | `release_check --root .`: 3 errors (S3 no `CITATION.cff`, S5 no bill of materials, S8 no statement on AI use), 2 warnings (S2 333 of 396 files without SPDX line, S9 README). 10 of 42 files under `src/` lack the SPDX line (`model.py`, all of `refcheck/`). Licences of the three dev tools (pytest, mypy, ruff) are permissive; `third_party/` is untracked (EPL-2.0 content never committed) |
| Usability / hostile input | below |
| Deployable artifact builds | none exists (no `deploy/build.sh`, no CI); the tool runs from a checkout |
| One check command (M50) | `check.py` not run as a whole; its parts were run separately (rows above) |
| Escalated checks recomputed; amendments have a named approver outside the producing session | A-29 to A-43 are `approved` with a named approver in `implementation-log.md`. Earlier changes: B-1 (open, maldun's) |
| Current-state deployment record matches the verified commit | **No**: `deployment/current-state.md` names `d4a5914` and "378 commits ahead, 61 not pushed"; it is self-consistent for that commit but is not a record of `c71080b`. `src/` and `tools/` did not change between them |

### Static and security (tools from `toolvenv/`, pins of `static-tools.txt`; ruff 0.17.6 there, 0.17.5 from the lock in the stage run)
| Tool (version) | Result |
|---|---|
| ruff, ruff format, strict mypy (lock versions) | clean (232 files formatted; strict mypy on `src tools`) |
| bandit 1.9.4 (`src tools`) | 0 High, 2 Medium, 14 Low. Medium: B310 `urlopen` in `refcheck/fetch.py:37` (fixed https URL, tag from `pins.toml`: acceptable); B314 `xml.etree.ElementTree.parse` in `tools/no_skips.py:32` (parses pytest's own junit file). Low: B101 asserts ×9, B404/B603 subprocess in `refcheck/runner.py` and `no_skips.py` (fixed argument lists, no `shell=True`), B405 |
| semgrep 1.190.0, rules `p/python` + `p/owasp-top-ten` from the registry (registry content is not versioned: rules as of 2026-12-20), `src tools` | 1 finding: `use-defused-xml-parse` in `tools/no_skips.py:32` (same as bandit B314, harmless: its own pytest report) |
| vulture 2.16 (min confidence 60) | 7 hits, all names read through models or marks (`TorqueValue`, `Integer`, `Real`, `Boolean`, `String`, `__snakeoil_port__`, `__snakeoil_requirement__`) |
| pyright 1.1.414 | 2 errors: `reader/derivations.py:43` (a Protocol method with a docstring body returns nothing), `writer/derivations.py:95` (`list[ContextMember]` against `list[Member]`); mypy strict accepts both |
| ty 1.4.0 | 3 diagnostics: the marker attributes `__snakeoil_port__`, `__snakeoil_requirement__` (`vocabulary.py:262, 274`, already `# type: ignore[attr-defined]` for mypy) |
| complexipy 9.0.0 (limit 12) | 15 functions above 12 (worst: `PackageReader.from_import` 20, `assignment` 16, `ActionReader.parameter` 15); ruff C901 limit in `pyproject.toml` is 10, the workflow asks 8 |
| `constants_check` | 56 errors (43 × C1 module constants in code modules such as `INDENT`, `SCALAR_TYPES`; 13 × C4 magic numbers); there is no `constants.py` |
| jscpd 5.4.3 (min 8 lines) | 0 clones |
| pip-audit 2.10.1 (`-r requirements-dev.lock --no-deps`) | no known vulnerability (only three direct pins are audited; see S-1) |
| gitleaks v8.30.1 (binary downloaded for this run, checksum not verified), `--log-opts goal/mvp` | 416 commits scanned, no leaks |
| import-linter | not run (the project uses `node_boundary_check` instead) |

### Hostile-input spot check (translator, `PYTHONPATH=clone/src python -m snakeoil translate`)
| Input | Result |
|---|---|
| empty file | exit 0, 54 bytes of valid text |
| syntax error / NUL byte / 5000 nested parentheses | exit 1, one message with file, line, column |
| 3.8 MB file with 200,000 classes | exit 1 with a name-collision message after a few seconds, no crash |
| not UTF-8 / directory / missing file / symlink to `/etc/passwd` | exit 2, 2, 2, 1 with a syntax message (no file content printed) |
| `-o` without value, two files, no argument | usage, exit 2 |
| `-o <directory>`, `-o /proc/x/y`, `-o <the model file>` | exit 2 with a clear message; the model file is refused as its own output |
| `-o -` | exit 0, **writes a file named `-`** (known issue in the release notes; no stdout alias) |
| model with `os.system(...)`, `__import__`, `open("/etc/hostname")` in defaults, decorators and constraints | never executed (no `pwned` file); each use is a warning or error with line |
| `LC_ALL=C PYTHONUTF8=0 PYTHONCOERCECLOCALE=0`, model with `ü ß` | exit 0, output file UTF-8 (finding H-1 of report 3 is closed); ISO-8859-1 locale also UTF-8 on stdout |
| refcheck `check` on ok / broken / empty file, a directory, a missing file, no argument, a `.pyoil` file, `corpus <directory>`, unknown verb | verdicts and codes 0, 1, 0, 2, 2, 2, 1, 2, 2; the directory is reported as "file not found" (L-1) |

## Questions of the brief

### 1. Earlier blockers and High findings: really closed?
| Finding (report) | State today, where I looked |
|---|---|
| F-1 classes without a base dropped (report 1) | Closed. `class Wheel:` and a mistyped `@requirment` give exit 1 and "has no base class" (probe `hostile/p.pyoil`) |
| G-1 constructs inside state machines and requirement classes dropped (report 2) | Closed for (a) nested state, (b) method without `@transition`, (d) `foo = 3`, `inital = True`, second constraint: each is an error with line |
| M-1 (report 3) default of a `@port` method parameter, value of a port-typed member | Closed: both give "unsupported" errors |
| M-2 (report 3) integer beyond 32 bit | Closed: error naming the range (see S-3 for the missing requirement text) |
| H-1 (report 3) output encoding | Closed (probe above; `translate.py` encodes UTF-8 itself) |
| H-2 (report 3) unit checks run by no stage | Closed: steps `unit` and `unit-pilot` exist and ran (455 and 6) |
| F-3 (report 1) 29 approved requirements without a check | Closed mechanically: `trace_check` 0 errors, every `Verified by` TC exists. 36 requirements still lack a `@pytest.mark.req` marker (judged under 4) |
| F-4 (report 1) decomposition not carried out | Closed: `tests/integration/` exists (21 fast, 13 large), `decomp_check --require-files --require-code` 0 errors. Still no `decomp-baseline` tag (`git tag` list) |
| G-2 (report 2) large checks of `tests/acceptance` run by no stage | Closed: `accept-pilot` (33) |
| F-6 / H-4 approvals (reports 1 to 3) | Formally closed (463 of 463 requirements and 84 of 84 test requirements `Approved`), **but** by one batch of 2026-12-20 ("Approved in batch in Emacs", 315 items, commit `22ce812`) with no entry in `review-log.md` for that day. See M-3 |
| F-7 / H-3 goal records (reports 1 to 3) | Partly: GL5 is 0 without a parent ref; GL1 (G-MVP and G-SNAKE both open) is the only error. Open points under 4 and M-4 |
| F-5 / B-1 changed protected checks without approval record | **Open, maldun's.** Commits `536ae2d`, `b025adf`, `8da283b`, `fix-vocabulary-test.sh`, the line in `48e95b3`: no `A-nn` with `Approved by`. I add one more of the same kind (L-9) and the truncated line `Approved by: maldun, 2026-11-2` (`implementation-log.md:286`) is still truncated |
| B-2 / F-2 OC-1 not confirmed by a SysML-literate reviewer | **Open, maldun's.** Technically the 8 ports + flashlight translate and the pilot accepts them (accept-pilot green). No record of the review exists |

### 2. The refactoring behaves the same
- **Translation compared** (`python -m snakeoil translate`, text and stderr with the root path normalized, exit codes): 14 `examples/` and 10 `third_party/omg-ports/` at `04ef6e5` (before `cd491ea`/`57455cb`), at `c71080b`, and at `cfad8e3`. **All 24 files identical in all three trees**, all exit 0 (27,369 bytes of SysML text). Folder `cmp/{base,head,cfad}`.
- **Public calls are `functools.partial` objects** (`reader.read_source`, `read_model`, `writer.write_structure`). Checked: `inspect.signature` works and shows the new keyword-only parameter with its default (`machines=StateReader`, `fragments=Fragments(...)`); pickling works; no caller passes the old internals (`translate.py`, tests, tools all use the package-level names). `tools/probe_library_features.py` patches `snakeoil.writer.structure.report_hidden`: that name still exists in `writer/structure.py` and `structure.write_structure` (which the partial calls) looks it up there, so the patch still takes effect (and `snakeoil.writer.requirements.report_captured` too). Costs: the public calls have **no `__name__` and the docstring of `functools.partial`** (L-3); `reader.structure.read_source` now **requires** `machines=`, `writer.structure.write_structure` requires `fragments=` (nobody calls them directly).
- **`support/` free of node imports:** its modules import only `snakeoil.model` (shared) and `snakeoil.support.*`; `node_boundary_check` B3 reports 0. Parents N-2 and N-3 now wire their children (`reader/__init__.py`, `writer/__init__.py`); B1, B2, B4 are 0.

### 3. Protected material against the amendments (`plan-baseline-a34..HEAD`)
| File | Change | Amendment / evidence |
|---|---|---|
| `specs/snakeoil/decomposition.yaml` (+46) | `shared:`, `code:` of every leaf, `trust: internal` of IF-001/003/005 | A-38 (`04ef6e5`), A-39 (`d66ffe1`), both signed |
| `specs/snakeoil/test-requirements.md` (+124 −43) | TR-A34-001/002 extended, TR-A35-001, TR-A36-001 to 003, all Status Draft to Approved | A-35 and A-36 (`6e18fe7`) and the batch approval `22ce812` (no removed requirement text; the only removed lines are table rows regrouped and two `Applies to` lines widened) |
| `stages.yaml` (+1) | step `node-borders` | A-40 (`ec6d6ea`), signed |
| `tests/acceptance/reader/test_read_structure_a20.py`, `.../writer/test_write_structure_a32.py` | docstrings and comments only | A-43 (`e366ec9`, signed `28ac5e3`). **I compared the syntax trees without docstrings: identical** (`astcmp.py`) |
| `tests/acceptance/writer/test_write_structure_a34.py` (+3) | one Given/When/Then comment pair in TC-SWR-084; tree identical | commit `6e18fe7` ("test requirements for A-35 and A-36"); it is the second half of A-35 (`implementation-log.md:666`, finding L-3 of the A-34 report, install script `staging/a35/install-a35.sh`). The commit message does not name it and the approval is that of A-35 (signed) |
Earlier changes since each `plan-baseline-*` tag: against the first `plan-baseline` only `tests/helpers/fake_tools.py`, `tests/smoke/test_real_pilot.py` (A-01, A-02, `8101a89`), `stages.yaml` and `decomposition.yaml` are modified, all others are additions. Further modifications of already-baselined test files sit in commits `f132822`, `285010c`, `0dba05e`, `536ae2d`, `b025adf`, `8da283b`, `651a3a7` (see L-9), `2e311a5`, `95c24db`, `65d25af`, `8648c04`; the log explains each, for four of them (the B-1 list) there is no approval record. I found no loosened tolerance, no `skip`/`xfail` added to an acceptance test.

### 4. Requirement tree and freezing
- `goal_check` without parent ref: GL1 error; GL10 (G-SNAKE OC-4 names "python") and GL11 ×4 warnings. With `--parent-ref goal/mvp.core` (= `origin/goal/mvp.core`, `ff2ffc1`): **82 findings = 17 "changed" + 65 "not at the reference"**, as expected.
- The 17 "changed": I compared every requirement block against `ff2ffc1` without the lines `Frozen`, `Status`, `History`, `Verified by`, `Parent`, `Source` (`frzcmp.py`). The text is unchanged in all 17. Two kinds of other differences: `Whole-node:` lines (REQ-REF-004, REQ-SYN-005, REQ-SYN-009, added by A-23, 2026-12-05) and a deleted empty heading `## Assumptions` in the N-5 file. No normative line differs.
- The 66 frozen requirements (REQ-SYN-030 to 042, REQ-REF-010 to 014, REQ-CHK-012, IF-005, REQ-SRD-071 to 107 and 126, REQ-LIB-030/031/032/034, REQ-RDR-015/016, REQ-SWR-035/036) are what `goal_check` computes from the scope tables (GL5), nothing more. **Shared by two subgoals in the records, but not in the work:** the scope table of G-MVP.CORE excludes only the slice 7 items (REQ-SYN-023 to 029 and others) as "belong to G-MVP.CORPUS alone", while the slice 8 and 9 items (SYN-030 to 042, SRD-071 to 107) were built in CORE's line of work, and G-MVP.CORPUS says new constructs "belong to this goal alone" and has Phases `open` (M-4). So the freeze is the mechanical answer to GL5 and is consistent with the code. **Does it hide a change one subgoal must still make?** G-MVP.CORPUS is not planned yet; the six corpus examples and their forms already translate, so I found no requirement among the 66 that CORPUS needs to change, but the freeze means any change CORPUS finds necessary costs a joint amendment of subgoals that do not exist as branches (`goal/mvp.snake`, `goal/mvp.corpus` do not exist). Judgement for maldun, see M-4.
- `trace_check`: 0 errors, 36 warnings. Judgement: REQ-SYN-012 to 042 (31), REQ-CHK-012, REQ-RQR-034, REQ-WRT-012 to 014: the `Verified by` tests exist (TC-SRD-014, 071, 109, TC-TRN-013, TC-RQR-034 ...), but their `@pytest.mark.req` markers name the SRD/TRN requirement, not the SYN one. Not a missing check, a missing link (Low, L-6). REQ-CHK-012: its checks TC-REF-019 to 022 sit in `tests/unit` (S-2).
- `req_lint` 0 errors; `model_sync --check` clean; `spec-form` clean; `test_doc_check` 0 errors.

### 5. Architecture against code
- `architecture.sysml`: `SnakeOILSystem` has 7 `connect` (languageLibrary→reader IF-001; reader→writer IF-002, 006, 007; writer→referenceCheck IF-003; diagnostics←reader and ←writer IF-004), `Writer` has 2 (IF-008 from requirement and behavior writer to the document writer), `Reader` and `Writer` have `bind` for their boundary ports; 8 port defs `IF-001.port` to `IF-008.port`. This is what the code does: `translate.py` joins reader and writer and takes `Diagnostics` (N-0), N-2 and N-3 wire their children with `partial` / `Fragments`, children import no sibling or parent, `support/` and `model.py` are shared. `decomposition.yaml` interface table: IF-001 to 008 with providers and consumers as in the model; `trust: internal` on IF-001, 003, 005 is plausible (vocabulary, generated text and check report all flow out of the product, no untrusted input crosses them). `decomp_check` M1 to M7 and K1 to K4 are 0 errors.
- **Model without code:** the connection `writer.textOut → referenceCheck.textIn` (IF-003) has no code: the check reads a file, not the writer's value; the consumer is reached through the file system and the CLI. That is acceptable as a system-level flow, but it is a flow the code does not carry (I-1).
- **Code not in the model:** the CLI paths `translate.py` / `__main__.py` (N-0 code) have no behavior model; `tools/` (`model_compare.py`, `probe_library_features.py`, `no_skips.py`) import `snakeoil.refcheck`, `snakeoil.translate` and patch writer internals, and are in no node (not scanned by `node_boundary_check`; by design tooling). The untrusted input of the system, the `.pyoil` file, crosses the system border through no `IF-`: N-0's own requirements (REQ-SRD-001: read by syntax tree only) cover it, there is no `threat-model.md` (L-8).

### 6. Specification against code (sample by family, M42)
Families and counts of requirement blocks (460 `REQ-`/`IF-` blocks; 463 `Status: Approved` lines include assumptions); a requirement counts as marked if a `@pytest.mark.req` names it:

| Family | Blocks | Marked | Frozen | Notes of the sample |
|---|---|---|---|---|
| SYN 42 | 42 | 11 | 24 | evidence through TC-SRD tests (L-6) |
| SRD 121 | 121 | 121 | 38 | sample: REQ-SRD-087, 089, 092, 096, 098 (library imports, visibility, doc): test and code agree |
| SWR 67 | 67 | 67 | 2 | REQ-SWR-067 (library features): table `library_features.py` equals the pilot by TC-SWR-090 (unit-pilot passed) |
| RQR 35 / RQW 15 / RQT 5 | 55 | 54 | 0 | REQ-RQR-034 test exists, marker missing |
| STR 43 / WRT 14 / TRN 3 | 60 | 57 | 0 | **gaps in the specification, S-3** |
| REF 14 / CHK 12 | 26 | 25 | 21 | OK; evidence for REF-012 is unit-level (S-2) |
| LIB 35 / RDR 16 / DGN 5 / DIA 7 / BEH 6 / REP 4 / ENV 8 / IF 8 | 89 | 89 | 7 | OK |

Spec-versus-code findings:
| Direction | Item | Finding | Destination |
|---|---|---|---|
| done, not specified | REQ-TRN: output and input handling | The code has: UTF-8 output on every locale, the output written *into* the file with restore of the old content, the refusal of an output equal to the model, a BOM accepted, a non-UTF-8 model giving exit 2, a closed stdout handled. REQ-TRN-001 to 003 (and WRT) say only output location, exit codes and missing file. Tests exist only in `tests/unit` (`test_output_findings.py`, `test_output_encoding.py`), unprotected | Phase 2 amendment (S-3) |
| done, not specified | 32-bit integer limit | `support/numbers.py`: an integer beyond ±2147483647 is an error in defaults, expressions and multiplicities; checked by `tests/unit/test_number_limits.py` under REQ-DGN-003 (generic). No requirement names the limit | Phase 2 amendment (S-3) |
| done, not specified | name cut | `support/source.py` `LIMIT = 40`: names in messages are cut at 40 characters | Phase 2 or accept (L-7) |
| specified, evidence outside the protected tests | TC-REF-019 to 022 | The test spec lists them as large checks of REQ-REF-012 (TR-A34-002, TR-A36-003); no test function carries these IDs. The evidence is `tests/unit/test_model_compare_a35_findings.py` (large, in `unit-pilot`), unprotected | Phase 2 (S-2) |
| specified, done | all other sampled requirements | behaviour found, test found | – |

Test requirements (M41): see the table below. Reference hardware: none is defined for this product (no benchmark exists); seeds do not apply.

## Verification matrix (by family; the per-requirement matrix of the implementer is `verification-matrix-g-mvp.md` and I did not recompute all 460 rows)
| Requirement family | Method | Evidence | Result | Believable? (vs `prototype-results.yaml`) |
|---|---|---|---|---|
| SYN, SRD, STR (syntax, reader, structure forms) | Test | `tests/acceptance/reader`, `.../translate`, large `accept-pilot`, 14 examples through the pilot | pass | yes: 24 translations equal across three commits; the pilot accepts the ports |
| SWR, WRT, RQW (writer) | Test | `tests/acceptance/writer`, goldens, `accept-pilot` TC-WRT-003 | pass | yes; mutation sample kills 57 of 70 (see below) |
| RQR, RQT, BEH (requirements, behaviour) | Test | acceptance and unit | pass | yes |
| REF, CHK (reference check, comparison) | Test | acceptance with fakes, `smoke` (18) and `unit-pilot` (6) with the real pilot | pass | yes; no result faster than a measured floor (no timing claims) |
| LIB, RDR, DGN, DIA, TRN, REP, ENV | Test | acceptance, integration (21 + 13) | pass | yes |
| IF-001 to IF-008 | contract suites against mock and real provider | `tests/acceptance/contract/` | pass | yes (IF-008 mock complexity 1) |
| Architecture / decomposition | Analysis | `decomp_check`, `node_boundary_check`, `sysml_check` | 0 errors | yes |

Mutation sample (M-check 8; `mutate.py`, seed 7, 14 one-operator mutants per file chosen at random, one-character changes, `__pycache__` removed each time, tests `unit` + `acceptance` fast, 1170 checks): **70 mutants, 57 killed, 13 survived.** Of the 13: 3 are in docstring lines (my filter, not code); 3 are equivalent or message-only (`reader/states.py:437` an `assert`, `support/rendering.py:48` twice (`not isinstance(bool)` cannot change the result since `True < 0` is false), `support/expressions.py:119` message path); 7 are real test gaps in `support/rendering.py` (lines 78, 79 ×2, 92, 102: the `strict`/`right` flags of `wrap` for nested comparison, arithmetic and boolean operands; one of them, line 79 `right=True→False`, changes `a < (b < c)` to `a < b < c`) and `support/expressions.py:106` (`isinstance(value, float) and math.isfinite` → `or`; the unmutated code gives the right error for `1e999`, so no check separates the two) (L-10). `hiding.py` and `writer/states.py`: all code mutants killed.

## Test requirements (M41)
84 test requirements, all `Approved`; 0 adopted from a catalog (no catalog; `trace_check --catalog` not applicable). Sample and judgement:
| Test requirement | Source | Kind | Applies to | Credibility aspect | Verified by | Met? (evidence) |
|---|---|---|---|---|---|---|
| TR-CHK-001, 002 recorded pilot transcripts of the pinned release | product | contract | SMOKE-CHK-001/002 | measurement | smoke against the real pilot | Met: `smoke` ran with pilot `2026-09.1` (kernel 0.63.1, `pins.toml`) in `snakeoil-dev` |
| TR-SL2-004 golden accepted by the pilot | product | contract | TC-WRT-003 | reference accuracy | `accept-pilot` | Met |
| TR-A34-002 files resolved by the pinned pilot, temp folder only | product | setup | TC-REF-017 to 020 | measurement conditions | inspection | Met for 017, 018 (acceptance, run in `accept-pilot`); **019, 020 have no test with that ID** (S-2) |
| TR-A35-001, TR-A36-001 names written out in the test | product | unit | TC-SWR-087 to 089 | reference accuracy | inspection | Met: `tests/unit/test_library_features.py` writes the names out, apart from the table |
| TR-A36-002 the table equals the pilot | product | setup | TC-SWR-090 | reference accuracy | inspection | Met: `unit-pilot` test probes every feature name in the pinned container (passed) |
| TR-A36-003 pairs compared by the pilot | product | setup | TC-REF-021, 022 | reference accuracy | inspection | Met, in `tests/unit/test_model_compare_a35_findings.py` (large, passed) |
| all with `Verified by: inspection` | | | | | | The conditions are met where I could read them; "inspection" has no mechanical witness. Reference hardware, repetitions, power: not defined for this product |

## Goal acceptance (M34, M36) (supervised; I sign nothing)
| Item | Result |
|---|---|
| Requirements in scope verified (count / total) | 460 of 460 blocks have a check that exists and, with the 11 stage steps, passes; 424 carry a marker directly, 36 through other markers (see 4) |
| Frozen requirements unchanged vs. parent's line of work | Yes in text (92 frozen in total: 26 old + 66 of A-42; 17 compared with `ff2ffc1`, text identical; 65 newer than that reference) |
| Protected checks identical to the parent's baseline | Yes except the changes of the table in 3, each with an amendment, plus B-1 (open) |
| Nothing outside the goal's parts touched | Not applicable (supervised goal; the branch is the whole product) |
| Every stop condition logged | `implementation-log.md` records the stops and the staged corrections; B-1 shows one case where a correction went in without a separate approval commit (L-9) |
| Exit criterion met (or: checked in Validate) | OC-1 to OC-6 below; VAL-001 and VAL-002 are named in the goal files but defined differently in `test-spec.md` (carried) |
| Accepted by | – (maldun; not signed here) |

Outcome criteria of `goals/G-MVP/goal.md`, my reading beside the implementer's in `merge-request-g-mvp.md`:
| OC | Evidence I found | Open |
|---|---|---|
| OC-1 OMG examples translate, reviewer confirms structure | Flashlight (2 files) and 8 further ports translate, exit 0, pilot accepts (`accept-pilot` 33 incl. TC-REF-004/010). The ports live only in untracked `third_party/omg-ports/` on this machine (not backed up) | **B-2: SysML-literate review**; deviations are proposals in `docs/deviations.md` |
| OC-2 editor and usual style check | strict mypy and ruff run on the examples by tests; `ruff` finds no `.pyoil` unless named | editor highlighting is a person's check; "usual style check" for `.pyoil` (carried F-8) |
| OC-3 formal and prose requirement | acceptance tests; warnings "prose is not verified" seen in my probes | – |
| OC-4 Snake model | `examples/snake.pyoil`, `snake_game.pyoil` translate, pilot accepts (SMOKE-TRN-004), warnings printed | the model is developed further in G-SNAKE |
| OC-5 error with file, line, name; no output as valid | probes under "hostile input" and Q1; all unsupported constructs I tried are errors with a line | low findings of older reports (`handover.md`) |
| OC-6 identical, fast, offline | three trees give identical bytes; 50,000 parts in 4.9 s; no network needed for translate (needed for the first `refcheck` and `fetch`) | no run on two machines recorded (I did not have one) |

## Quality evidence per characteristic (M32) (there is no `quality.md`; what exists is listed)
| Characteristic | Requirement(s) | Evidence | Result | Gap or `not now` |
|---|---|---|---|---|
| Functional suitability | FR-1 to FR-5, REQ-SYN/SRD/SWR/… | the acceptance suites, 24 translations, pilot | met | – |
| Performance efficiency | NFR-4 (feel instant) | my spot timing 4.9 s for 50,000 parts; no benchmark in the repository | met as far as measured | no benchmark, no budget file; release-note figure stale |
| Compatibility | HR-002 (pilot pin) | `pins.toml`, smoke tests against the pinned release | met | table of library names tied to one pilot release by a large check |
| Interaction capability | NFR-3 messages | hostile-input probes: file, line, column, name | met | `-o -`, "file not found" for a directory (L-1, L-2) |
| Reliability | REQ-TRN-002/003 and A-26 fixes | exit codes 0/1/2 as probed; write restores old content | met | not specified in requirements (S-3) |
| Security | threat model absent | AST-only reading, no execution, no `shell=True`, gitleaks, bandit, semgrep | no vulnerability found | no `threat-model.md`; downloads without checksum (S-1) |
| Maintainability | NFR on structure | node tree = part tree, borders enforced, jscpd 0 clones | met | complexipy 15, constants 56, pyright 2, ty 3 (M-5) |
| Flexibility | – | library features regenerated by `tools/probe_library_features.py` | met | – |
| Safety | – | – | not applicable | – |

## Open deferrals (M26)
| TD | Requirement | Interim criterion verified? | Target check state | Trigger |
|---|---|---|---|---|
| none (`deferred.md` has no record) | | | | |
(There is one xfail-style item: the handover mentions the expected-failure check for order of the model file closed by A-30; `grep` of `xfail` in `tests/acceptance` is not part of this run beyond the no-skips tool, which passed.)

## Review findings
Severity: Medium M, Low L, Info I. "S-n" are supply-chain / spec items, numbered in the order of the report. Each finding names how to reproduce it.

### Medium
| # | Finding | Reproduce | Resolution / destination |
|---|---|---|---|
| M-1 (S-1) | **The lock file is not a lock, and nothing downloaded is checksummed.** `requirements-dev.lock` has three direct pins and no hashes; pytest, pluggy, iniconfig, mypy's dependencies etc. resolve to whatever is current (my venv: pluggy 1.7.0, librt 0.17.0, ast_serialize 0.13.1). The pilot zip (126 MB, `runner.py:63`) and the OMG release tarball (`fetch.py`) are downloaded over https by tag with no hash, the pilot zip with `ZipFile.extractall`; the base image is `eclipse-temurin:21-jdk-noble` by tag, not digest. `pip-audit` therefore audits only three packages. Carried (L-6 of report 3), still open | `cat requirements-dev.lock`; `grep -rni sha256 src tools/pins.toml` (no hit); `containers/Containerfile` line 5 | Phase 2 requirement (hashes, digest, `sha256` in `pins.toml`), Phase 3 |
| M-2 (S-2) | **Evidence of REQ-REF-012 is not where the test spec says.** TC-REF-019 to 022 are named in `test-spec.md`, in TR-A34-002 and TR-A36-003, and as `Verified by` of REQ-REF-012 and REQ-CHK-012; no test function carries these IDs. The checks are in `tests/unit/test_model_compare_a35_findings.py` and `test_library_features.py` (large, stage `unit-pilot`), which are **not protected**, and `stages.yaml` runs them only through `no_skips.py tests/unit -m large`. A weakening of these files needs no amendment | `grep -rniE "tc.ref.0(19\|2[0-2])" tests tools` (no hit); `git diff --stat plan-baseline-a34 HEAD -- tests/unit` | Phase 2: either protect the unit files that carry TC evidence or move the TCs into acceptance |
| M-3 | **Batch approval without log.** 315 requirements and test requirements were approved at once on 2026-12-20 ("Approved in batch in Emacs", `22ce812`); `review-log.md` has no entry for that day (earlier approvals are logged per item with person and date). P23 asks for verdicts per group of at most 10 with a logged verdict. I cannot tell from the repository whether people read them. All 463 + 84 items are `Approved` as a result | `git show 22ce812 --stat`; `grep -c 2026-12-20 specs/snakeoil/review-log.md` (0) | maldun: confirm the batch as a deliberate approval and log it |
| M-4 | **Goal records do not describe the work.** (a) 66 requirements are frozen between G-MVP.CORE and G-MVP.CORPUS, but CORE's scope table excludes only the slice 7 items; the slice 8 and 9 items were built in CORE's line; CORPUS says "belong to this goal alone", is `Proposed`, Phases `open`, yet its six examples already translate. (b) `goal/mvp.snake` and `goal/mvp.corpus` do not exist; GL4 agreement of CORPUS is `[x] Mal'Dun Finsterschreck` while the others read `Stefan Reiterer` (the documents should say "maldun"). (c) GL1: G-MVP and G-SNAKE are both open. (d) VAL-001 / VAL-002 differ between goal files and `test-spec.md` (carried) | `goal_check --spec-dir specs/snakeoil`; `goals/G-MVP.CORPUS/goal.md`; `goals/G-MVP/goal.md` Agreement table | maldun: decide the subgoal records before the acceptances; a joint amendment for CORPUS is expensive when no branch exists |
| M-5 | **Code standard of the updated workflow not met (carried M-5, numbers now):** `constants_check` 56 errors, `complexipy` 15 functions above 12, ruff complexity set to 10 (workflow: 8), pyright 2 errors, ty 3 diagnostics, no `ruff.toml` / `pyrightconfig.json`, no `CLAUDE.md` naming the standard; ruff `S` rules not enabled. The project's own standard (ruff, strict mypy) passes | commands under "Static and security" | maldun: adopt the standard or record the current one as the standard |
| M-6 (S-3) | **Behaviour that only the code and unit tests state (M42).** UTF-8 output on every locale, write-into with restore of the old content, refusal of an output equal to the model, BOM, non-UTF-8 model → exit 2, the 32-bit integer limit, and the cut of names at 40 characters have no requirement; REQ-TRN has three, REQ-DGN-003 is generic | `grep -n "^### REQ-TRN" specs/snakeoil/requirements.md`; `tests/unit/test_output_findings.py`, `test_output_encoding.py`, `test_number_limits.py` | Phase 2 amendment, or remove |
| M-7 | **Release material.** `release_check` 3 errors (no `CITATION.cff`, no bill of materials, no statement on AI use); no `quality.md`, no `threat-model.md`, no CI so `merge_gate.py` cannot pass; no `decomp-baseline` tag; no `deploy/build.sh`; `version = "0.0.0"` | `python3 ~/.claude/skills/deploy-phase/scripts/release_check.py --root .` | Phase 5 / 6; the CI decision is maldun's |
| M-8 | **Evidence of the large checks depends on this machine.** The ports of the OMG examples (the OC-1 evidence) exist only in untracked `third_party/omg-ports/` here, are not in git, and are not backed up (carried); the pilot, image `snakeoil-dev` (4 weeks old) and kernel zip are local. A clean clone passes only because I copied `third_party/` | `git ls-files third_party` (empty) | maldun: back up or define how to regenerate |
| M-9 | **Documents differ from the state.** See "Documents" below (merge request, current state, handover) | – | Phase 5 |

### Low
| # | Finding | Reproduce | Destination |
|---|---|---|---|
| L-1 | `python -m snakeoil.refcheck check <directory>` says "file not found" | `refcheck check hostile/adir` | Phase 3 |
| L-2 | `translate -o -` writes a file named `-` (documented as known issue, but not in the usage text) | `cd /tmp && python -m snakeoil translate m.pyoil -o -` (I removed my `/tmp/-`) | Phase 2 decision: stdout alias or documentation |
| L-3 | The public calls `read_source`, `read_model`, `write_structure` are `functools.partial` objects: no `__name__`, `help()` shows the text of `partial`. Their description lives in the module docstring | `python -c "from snakeoil.reader import read_source as f; print(f.__doc__[:40])"` | Phase 3 (small wrapper functions, or `update_wrapper`) |
| L-4 | `refcheck/corpus.py:16` reads the list file with `read_text()` without encoding (locale; the H-1 class of problem) | read the line | Phase 3 |
| L-5 | The refcheck container runs without a timeout, a memory limit or `--network none` (`runner.py:_container`); the input is a hostile-capable SysML file, the pilot only parses it | read `runner.py` lines 70 to 90 | Phase 3 |
| L-6 | 36 requirements without a direct marker (REQ-SYN-012 to 042, REQ-CHK-012, REQ-RQR-034, REQ-WRT-012 to 014); `req_graph` shows 35 G7 errors for the same | `trace_check`, `req_graph` | Phase 3: add markers |
| L-7 | Messages cut names at 40 characters (`LIMIT`) without a requirement | `support/source.py:9` | with M-6 |
| L-8 | The `.pyoil` input is untrusted at the system border but no threat is written (`threat-model.md` absent); the code is safe by construction (syntax tree only, probe above) | – | Phase 2 |
| L-9 | Protected test input changed inside a `feat` commit: `651a3a7` edits `tests/acceptance/writer/test_write_structure_a29.py` (`count: int` to `attribute[int]`); the log records a "correction staged for maldun" (`implementation-log.md` A-29) but no separate approval commit names the approver. Add to the B-1 list | `git show 651a3a7 -- tests` | maldun with B-1 |
| L-10 | Mutation gaps in `support/rendering.py` (parenthesising of nested comparison, arithmetic and boolean operands) and one in `support/expressions.py:106`; see the mutant list above | `mut/` with `mutate.py 14` | Phase 3 tests |
| L-11 | Tracked editor files: `specs/snakeoil/#requirements.md#` is committed, plus `history/test-requirements.md.bak-before-slice8`; untracked `#requirements.md#` and `.#requirements.md` in `nodes/N-5-reference-check/`, and `specs/mia/` (another project) are in the working tree | `git ls-files \| grep "#"`; `git status` | cleanup |

### Info
| # | Note |
|---|---|
| I-1 | Model flow `writer.textOut → referenceCheck.textIn` (IF-003) has no code connection (file based) |
| I-2 | `sysml_check` uses the pilot jar of the skill (0.63.0), not the pin 0.63.1; the translations are checked with 0.63.1 by the smoke tests |
| I-3 | `decomp_check` warns that the tests of steps 5, 6 and N-3 step 1 do not mention IF-001, 002, 004, 006, 007, 008; N-3.1 has 4 interfaces (exception recorded) |
| I-4 | Documents use the real name where the convention is "maldun": `Agreement` and `Decided by:` lines (`Mal'Dun Finsterschreck`, `Stefan Reiterer`) |

## Documents (statements and numbers that are wrong or stale; I changed nothing)
`merge-request-g-mvp.md`:
- "`test_doc_check.py`: **6 errors** in protected acceptance tests" and item 5 of "Before this can merge": stale, A-43 is installed (`e366ec9`); I measured 0 errors, 15 warnings.
- "Not run: a fresh virtual environment from the lock file, gitleaks, licence and bill of materials, bandit, semgrep, vulture, pip-audit, pyright, ty": run now (this report); results differ from "clean": pyright 2, ty 3, complexipy 15, constants 56, release_check 3 errors, bandit 2 Medium (harmless).
- "368 commits ahead of `main`" and "51 not pushed": at `d4c183a` they are 369 and 52; at HEAD 379 and 62. "617 files, about 91,000 lines": 617 at `d4c183a`, 622 at HEAD (±).
- "`ruff`, `ruff format`, strict `mypy`: clean": true; "`goal_check` 1 error, 5 warnings": true; "1191 fast checks, 33 + 13 + 18 + 6": true (I recomputed all). "463 requirement blocks all Approved": counts as 463 `Status: Approved` lines (460 requirement and interface blocks); true but see M-3 for how.
- Item 3 and 4 ("A verification of the whole goal after A-42"): this report is it, in a fresh session.
- "OC-6 ... UTF-8 in every locale": true (probed). "OC-2 ... deviations still proposals": not re-checked by me either.
`release-notes-v0.1.0.md`: "Large models are slow (about 15 s for 50,000 parts)": 4.9 s now; "-o - creates a file named -": true; "No deferrals recorded": true; "kernel (126 MB)": not re-measured. "Not covered: ... composite and parallel states": true (probe: nested state is an error).
`CHANGELOG.md`: "integers the pilot cannot read (beyond -2147483647 to 2147483647)": true; the statement "Accepted with at most a pilot warning: ... a guard that returns a string" not re-probed.
`handover.md` (line 50): says the headings of A-42 and A-43 "still say `proposed`" and that `install-a44.sh` is to be run; commit `8dc5ad9` already set them to `approved` (`implementation-log.md` headings, `spec-form` clean). The "Start here" section still describes 2026-12-20 morning (A-36 verified, "A-37 to A-40 done"); it does not mention A-41 to A-43 as verified or not.
`deployment/current-state.md` (known stale): commit `d4a5914`, "378 commits ahead, 61 not pushed" (now 379 / 62), 1191 fast checks at `e945edb`: all true for that commit; it is not a record of `c71080b` (only docs changed). It names the `.venv` and `third_party` use as before.

## Not for me: open for maldun
- **B-1** retroactive approval of the changed protected checks: list in Q3 and L-9 (`536ae2d`, `b025adf`, `8da283b`, `fix-vocabulary-test.sh`, `48e95b3` line, `651a3a7`), and the truncated line `implementation-log.md:286`. I found no loosened tolerance and no skip in any of them.
- **B-2** SysML review of the OMG ports (`manual-tests.md`): technical acceptance by the pilot holds; the structure review needs a person.
- **Goal acceptances** of G-MVP.CORE, .SNAKE, .CORPUS and G-MVP (M-4 shows what the records say).
- **CI decision**: none exists; `merge_gate.py` accepts only CI runs. Everything in this report is a local run.
- **The verdict.**

## What I could not check
- Two-machine reproducibility (OC-6): I ran three trees on one machine; no second machine.
- Editor highlighting (OC-2); the SysML-literate review (B-2); human review of code marked `Code review: needed` (no review log for it).
- Reference hardware, repetitions, power of the TRs: none are defined for this product; the benchmarks do not exist.
- Flakiness rate: one run per step.
- `check.py` (the one check command) as a single call, `.claude/` protection files (not in the clone), links in the documents, a walkthrough on a clean machine, `import-linter`.
- A per-requirement recomputation of `verification-matrix-g-mvp.md` (460 rows); I sampled by family.
- The `gitleaks` binary was downloaded from GitHub for this run without verifying its checksum; semgrep rules came from the registry unversioned; pyright installed a Node runtime on first run.
- Full coverage of the six frozen-requirement sets against "does one subgoal still have to change one": only a judgement from the records (Q4).

- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-20
