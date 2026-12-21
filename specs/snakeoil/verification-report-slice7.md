# Verification report: slice 7 of G-MVP.CORPUS (structure forms, T-34 to T-38)

**Verdict proposal: Verified with findings.** The code, the translation and the real pilot behave as specified for the four corpus examples; two defects of the "translate exits 0, the pilot rejects" kind and several unpinned branches are open (F-1 to F-6). The committed protected tests are stale (11 red tests, F-7), and the test requirements, contract text and baseline tag of the slice are not installed yet (F-8). The verdict itself is for people (maldun); no Status line was touched.

- Reviewer: AI reviewer (Claude Sonnet 5.5), fresh session without the implementation chat, 2026-11-29. Owner: maldun.
- Verified commit: `b98fec3` on `goal/mvp` (range `77fd203..b98fec3`; `src/`, `tests/` and `examples/` are identical at HEAD `9da71e0`, which only adds the brief and the two patch scripts).
- Working tree at the start: clean. Environment: `.venv/bin/*`, `PYTHONPATH=src`, container engine present (real pilot, release 2026-09.1). The machine was heavily loaded by other jobs during the pilot probes.

## Protected material (check 2)

| Item | Result |
|---|---|
| Installed slice 7 files against `specs/snakeoil/staging/slice7/` (`cmp`) | reader, vocabulary, contract, translate and smoke tests are byte-identical. **The writer test `test_write_structure_slice7.py` and all five golden files differ** (the installed versions expect `part def X;` for an empty part, the staged ones `part def X { }`). Both brief expectations hold |
| Tests of slices 1 to 6 changed since `plan-baseline-slice5` | only `tests/acceptance/contract/test_if_002_slice4.py` (one line: `AttributeType` fields `["name", "line", "members"]`, the intended v5 change) and the slice 6 files and `snake.sysml` golden (installed after that tag) |
| `tests/unit/test_verification_findings_slice2.py` (free test) | changed as announced: `class B(A)` is no longer an error, `class B(A, int)` is; the case ids were renamed. Reasonable and covered by REQ-SRD-063/064 |
| `skip` / `xfail` in slice 7 tests | none; only the engine guard (`skipif`) of the smoke test |
| `test-requirements.md`, `prototype-tests.yaml` | no slice 7 change in `test-requirements.md` (TR-SL7 absent, see F-8); `prototype-tests.yaml` adds only PRT-13..17 |
| Review log | no entry for the slice 7 requirements, scenarios or plan (batches not logged); the requirements are `Draft` |
| `plan-baseline-slice7` tag | does not exist |

## Re-run table

| Command | Result |
|---|---|
| `pytest -q` as committed | **11 failed, 498 passed**, 17 deselected. All 11 are the stale-file kind: TC-TRN-007 x5 (4 examples and same-name), TC-SWR-043, TC-SWR-044, TC-WRT-009 x4 |
| `pytest -q` in a scratch copy of `HEAD` (`git archive`) with the staged writer test and the five staged goldens | **509 passed**, 17 deselected (4.2 s). So the code satisfies the corrected checks; the red tests are a protected-material problem, not a code problem |
| `pytest -q -m large` (real pilot) | 17 passed (88 s) |
| `ruff check src tests` | clean |
| `mypy --strict src` | no issues, 29 files |
| strict mypy and ruff on `examples/corpus_*.pyoil` (copied to `.py` in the scratchpad, `MYPYPATH=src`) | no issues, all checks passed |
| `translate examples/corpus_{parts,generalization,subsetting,redefinition}.pyoil` | exit 0; equal to the **staged** goldens, not to the installed ones (see above) |
| `refcheck check` on the four translations | ACCEPTED (as `pytest -m large` covers SMOKE-TRN-005) |
| `trace_check.py` | 59 errors (30 older, see slice 6 report, plus 29 for slice 7: TC-LIB-025..029, TC-RDR-014, TC-REF-007, TC-SRD-059..070, TC-SWR-041..047, TC-TRN-007, TC-WRT-009 and SMOKE-TRN-005 "no test requirement applies", expected until TR-SL7 is pasted). 47 warnings: REQ-SYN-023..029 "no `pytest.mark.req` marker" (top-level items, the same pattern as every older REQ-SYN); the markers of the child requirements are present (36 `pytest.mark.req` markers in the five slice 7 acceptance files) |
| `goal_check.py` | **79 errors** (1 before slice 7): GL4 as known, plus 78 GL5 errors: every slice 7 requirement (REQ-SYN-023..029, STR-021..027, REF-007, LIB-025..027, RDR-014, SRD-059..070, SWR-037..043, WRT-009) is in the scope of G-MVP.CORE and G-MVP.CORPUS but not frozen (F-9) |
| `req_prototype_tests.py` (all `requirements.md` found with `find`) | 0 errors; 7 tests pass (PRT-09, PRT-12..17); `--fingerprint`: all seven stored equal to current |
| `req_lint.py` (all requirement files) | 0 errors, 31 warnings; none for a slice 7 requirement except the two group-size warnings of groups that slice 7 enlarged (Language forms 11, Vocabulary 13; limit 10) |
| `req_graph.py` | 47 errors (40 at `77fd203`): +7 G7 "no verification" for REQ-SYN-023..029, top-level items like all older REQ-SYN |
| `sysml_check.py` | 957 errors (825 at `77fd203`): the pre-existing kind ("A requirement must be typed by one requirement definition", unresolved references to node requirements); +132 from the 44 new requirement elements. Nothing new in kind |
| `test_doc_check.py` | only the known T4 warnings for contract suites; the two slice 7 contract/test files are not new offenders beyond the pattern of slices 4 to 6 |
| Mutation probes (about 28 hand-made mutations of `reader/structure.py`, `writer/structure.py` and `model.py` in a scratch copy with the staged tests) | most killed; 8 meaningful survivors (one more is an equivalent mutant), see F-4 |
| Adversarial probes (115 own models in the scratchpad) | 58 translate with exit 0, 57 report an error; the real pilot ran on all 58 outputs: 54 ACCEPTED, 4 REJECTED (F-1, F-2, F-3) |

Not run: bandit, vulture, semgrep, dependency audit, license bill (no change to `pyproject.toml` in the range).

## Pilot comparison (check 5)

The four translations equal the staged goldens. Against `prototype/runs/prt-13..16-*.sysml` the differences are all by decision: package names (`CorpusParts`... instead of `PartDefinitionExample`...), the `private import ScalarValues::*;` line, the order (the writer fixes attribute definitions, then parts in source order, REQ-SWR-028; the prototype files put the usages first), and empty parts written `part def Engine { }` where the prototype writes `part def Engine;` (the brief's decision; the installed goldens still say `;`). PRT-17 (same-name redefinition) matches `same_name_redefinition.sysml` apart from the package name. The pilot accepts every one.

## Verification matrix

| Requirement | Check | Evidence | Result |
|---|---|---|---|
| REQ-SYN-023..029 (forms) | via the child requirements | corpus examples | pass (top-level) |
| REQ-LIB-025..029 | TC-LIB-025..029 | `test_vocabulary_slice7.py`; strict mypy and ruff on the examples | pass |
| REQ-RDR-014 | TC-RDR-014 + IF-002 v5 | `test_if_002_slice7.py`, `test_if_002_slice4.py` (one line) | pass |
| REQ-SRD-059, 060 | TC-SRD-059, 060 | reader acceptance tests; probes `attribute[Unknown]` gives "undefined type" with line | pass, but see F-1 (a part class is not rejected) |
| REQ-SRD-061, 065 | TC-SRD-061, 065 | reader tests; probes | pass; `Ref[Unknown]` / `Many[Unknown]` is an error with line (not required by text, F-5) |
| REQ-SRD-062, 063 | TC-SRD-062, 063 | reader tests | pass |
| REQ-SRD-064 | TC-SRD-064 | reader test | pass; message untested (F-4) |
| REQ-SRD-066 | TC-SRD-066 | reader test (corrected in staging) | pass; bool, non-`Literal` subscript and more than two bounds not pinned (F-4) |
| REQ-SRD-067..070 | TC-SRD-067..070 | reader tests; probes (unknown member, inherited member, attribute member, port, self class, nested path all give an error with line) | pass |
| REQ-SWR-037..043, REQ-WRT-009 | TC-SWR-041..047, TC-WRT-009 | writer tests (staged version), goldens, PRT-13..17 | pass with staged files; **red as committed** (F-7) |
| REQ-STR-021..027, REQ-REF-007 | TC-TRN-007, TC-REF-007, SMOKE-TRN-005 | translate tests, real pilot | pass with staged goldens |
| Test requirements | TR-SL7-001..005 | absent from `test-requirements.md` | not verifiable against the owner's text; the proposal `test-requirements-slice7-proposal.md` was read: its conditions (located sources, exact text, strict mypy and ruff, real pilot, isolation) were met in this run |

## Code against specification, both directions (check 6)

Specified and implemented, including all five error cases (REQ-SRD-060, 064, 066, 068, 070), each with the member or class name and a line. IF-002 v5 matches `if-002-v5-proposal.md` field by field and in order (PartDef: `abstract`, `general_types`; PartUsage: `reference`, `lower`, `upper`, `subsets`, `redefines`; AttributeType: `members`); every default keeps v4 models valid. `translate.py` is unchanged.

Decisions the brief lists, checked: 1 to 1 written without brackets (correct and consistent: `Many[P, Literal[1]]` and `Literal[1], Literal[1]` give `part r : B;`); empty part `{ }` (matches the staged goldens); the one error "has a base that is no part class" for a mixed base list (works; the test of this message is not pinned, F-4); `subsets` finds only members of the same class (probe: inherited member is an error; reasonable, but not stated in REQ-SRD-068 text beyond "same class"); `redefines` needs a general type at any depth (probe: grandparent works and the pilot accepts it); the redefined name is stored as written and camel-cased by the writer (works, but no test uses a snake-case target, F-4); `Many[P, Literal[0]]` is written `[0]` (pilot accepts).

Behavior in the code that no requirement states (specify or remove, F-5): an error for `Ref[X]` / `Many[X]` when X is no part class; three or more bounds are an error (REQ-SRD-066 names only non-Literal bounds and lower above upper); any value other than `subsets(...)` / `redefines(...)` on a part member is an error (new, before ignored); `@abstract(...)` with arguments and `@abstract` under another alias are read or ignored silently; `@abstract` on a non-part class is ignored without a message; a default value in an attribute definition member is read and written (F-6); `subsets` of the member's own name is accepted and written (`part r : B subsets r;`, the pilot accepts).

Not expressible (as the brief asks to say): a lower bound with an unbounded upper bound (`[2..*]`: `Many[P, Literal[2], ...]` has no way to say it; the writer branch for it is dead code and untested); a multiplicity on a `Ref` (`Ref[P, Literal[4]]` is an error); `subsets` and `redefines` on one member (one value per member). None of these is on the deviation list `docs/deviations.md` (D-11 only), so OC-2 ("every example construct is expressible or listed") should say so if a corpus example needs them; the four examples do not.

Edge cases the requirements and scenarios do not cover: cycles and self bases (error "unsupported base class", with line; fine), a base defined later than the class (accepted and correct, the pilot accepts), an abstract part with members (accepted, pilot accepts), an abstract part as the type of a usage or of a `Ref` (accepted by the pilot), two `Ref` to the same part (accepted), a diamond with a redefinition of a member present in both bases (accepted by the pilot with a warning "Duplicate of inherited member name"), a redefinition whose type is no subtype of the redefined one (neither mypy, because `redefines` returns `Any`, nor the reader nor, in the probe, the pilot reject it), `Ref` to a nested part (error), `Many` of a nested part (error), unicode names (pilot accepts), `part_named_Part`.

## Findings

| ID | Severity | Requirement | Finding |
|---|---|---|---|
| F-1 | medium | REQ-SRD-059, REQ-SRD-060, REQ-SWR-037 | `attribute[P]` with P a **part class** is read and written; `translate` exits 0, the pilot rejects ("An attribute must be typed by attribute definitions"). Minimal models: `class B(Part): ...` then `class A(Part): x: attribute[B]`, and `class L(Attribute): x: attribute[B]`. Expected: an error with member name and line (the existing message "has the type 'X', which is no part: write attribute[X]" has no counterpart for the opposite case), or a stated limit. REQ-SRD-060 says what is accepted, not what is refused |
| F-2 | medium | REQ-SWR-036, REQ-SWR-038 | A part usage named like its part type: `class engine(Part): ...` then `class Car(Part): engine: engine` is written `part engine : engine;`, exit 0, the pilot rejects ("must be typed by occurrence definitions", the type name resolves to the usage). Same family as F-1 of slice 6 (REQ-SWR-036 covers only the subject reference of a state machine). The collision check could include a usage whose camel-cased name equals its camel-cased type name |
| F-3 | low | REQ-SRD-065 | `Many[B, Literal[99999999999999999999]]` is read and written `[99999999999999999999]`; the pilot rejects it (integer overflow, "For input string"); strict mypy rejects the same annotation. Expected: an error for a bound beyond the pilot's int range, or a stated limit |
| F-4 | low | TC-SRD-064, 066, TC-SWR-041..047 | Checks that cannot fail for the right reason (mutation probes that survived the staged tests): (a) three or more bounds `Many[P, Literal[4], Literal[6], Literal[8]]` silently becoming `[4..8]` when the guard `len(bounds) > 2` is removed; (b) removing the part-class test of `Ref[X]` / `Many[X]`; (c) `Literal[True]` as a bound, and a subscript that is not named `Literal`; (d) `lower_camel` on the `subsets` and `redefines` target names (all tests use names already in lower camel; `subsets("my_parts")` is only checked by my probe); (e) the collision check of members of an attribute definition (`my_x` and `myX`: the error exists, no test pins it); (f) upper bound 0 written as a default (`Many[P, Literal[0]]` must print `[0]`); (g) `[lo..*]` in the writer (dead code, see above); (h) the text of the "no part class" base message. The other mutations (reference flag, abstract, general types, subsets and redefines storing, multiplicity branches, lower above upper, ordering of general types) are killed |
| F-5 | low | REQ-SRD-061, 062, 065, 066 | Behavior without a requirement (list in the previous section): error for a non-part in `Ref` / `Many`, limit of two bounds, error for another value on a part member, silent acceptance of `@abstract(...)` and of `@abstract` on a non-part class, self-subsetting. Either add wording to REQ-SRD-061/065/066 and a scenario each, or remove |
| F-6 | low | IF-002 v5, REQ-SRD-059 | The contract proposal says the members of an attribute definition have `default` None. `class L(Attribute): x: attribute[int] = 3` is read with the default and written `attribute x : Integer = 3;` (the pilot accepts). Either reject, or change the contract text; also `class A(Part): l2: attribute[L] = 1` (an Integer default on a member typed by an attribute definition) is written and, in this probe, accepted by the pilot |
| F-7 | high (process, not code) | protected tests | The committed tree is red: **11 of the fast tests fail** because the installed writer test and the five goldens are the older version (`part def X;`). The staged copy passes (509). Owner step: run `staging/slice7/reinstall-slice7.sh` (written by the implementer; not run by me) outside the producing session, then commit. Until then no one can see a green suite for slice 7 |
| F-8 | medium (process) | test requirements, contract, baseline | TR-SL7-001..005 are not in `test-requirements.md` (29 `trace_check` errors "no test requirement applies"); `contracts/IF-002-structure-model.md` is still v4 text although the code and the contract test are v5; no `plan-baseline-slice7` tag, so check 2 had to use the staged files and `plan-baseline-slice5`. Owner steps; `patch-test-requirements-slice7.sh` and `patch-if-002-v5.sh` exist (not run by me) |
| F-9 | medium (process) | goal scope | `goal_check.py` now reports 78 GL5 errors: slice 7 requirements are in the scope of G-MVP.CORE and G-MVP.CORPUS but not in the Frozen table of G-MVP. Either they belong to G-MVP.CORPUS only (remove from CORE scope tables) or they are shared and frozen by a joint amendment. GL4 (CORPUS goal not signed) also still open; requirements are `Draft`; review batches not logged |
| F-10 | low | docs | `handover.md` still says "Next for the agent (slice 7): review batches ... install" (slice 7 is implemented, the review batches and installs are the owner's); `implementation-log.md` has no task rows for T-29..T-38 (slices 6 and 7) and no entry for the unspecified behaviors of slice 7 (the brief lists them as decided by the implementer); `current-state.md` still says "slice 6 ... not verified yet" although the slice 6 report exists. D-11 text matches the code (the same-name redefinition works, PRT-17), `prototype/status.md`, `plan.md` task notes and the counts (17 large) match |
| F-11 | low | OC-2 | Forms accepted by the reader that strict mypy rejects: `@abstract(1)` (type error), `class Part(Part)` ("already defined"), a bound beyond int range (F-3). Reverse (accepted by mypy, reported by the reader) is as specified: `redefines(V.N.eng)` with a nested path, `Ref[Many[B]]`, `Many[B, Literal[2], None]` |
| F-12 | info | static | `ruff check .` and `test_doc_check.py` as in slice 6 (older findings outside `src` and `tests`; contract suites without test-id docstrings); `req_lint` group-size warnings (Language forms 11, Vocabulary 13) grew by slice 7 |

Severity: no blocker for the code. F-1 and F-2 are of the kind the brief asks to flag; both are small and best fixed test first (a scenario each, through an amendment of the protected test spec). F-7 is "high" only because the committed suite is red; it is resolved by the owner's reinstall step and not by a code change.

## Process notes and for Phase 7

- Requirements of slice 7 are `Draft`; the owner approves them. The report changed no Status line, no test, no requirement and no code. Scratch models and outputs are in the session scratchpad (`.../scratchpad/probe`, `copy`, `mut.py`).
- Order for the owner: paste TR-SL7 and patch IF-002, reinstall the corrected writer test and goldens, run `pytest -q` (expected 509 passed), tag `plan-baseline-slice7`, sign GL4, decide F-9, then decide F-1/F-2 as test-first amendments.
- For Phase 7: whether `Many[T, Literal[4], Literal[6]]` and the string in `subsets("parts")` are acceptable to people who write models by hand; whether a name is wanted for every redefinition (D-11).
