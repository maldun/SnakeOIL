# Verification report: G-REDEFINE, a member declared again

**Goal:** G-REDEFINE (iteration goal), supervised
**Branch:** goal/redefine @ `65e5353` (first run), @ `77d5f13` (second run), @ `434df55` (third run, next section)   **Compared with:** `e2ca677` (`goal/connect.value`, the code without this goal); protected files with `171b346^`, the commit before A-92
**Scope:** T-88 to T-91; A-92, A-94, A-95. G-IMPORT.PAIR came in with the merge `fe3bb3b` and has its own reports.
**Date:** 2026-12-28   **Reviewers:** maldun (human, not yet), Claude Opus 5.6 (AI; signs this report as the verifier; did not write the code; worked from the plan, the log and the code)

Sign with: M-x requirement-sign

## Third run: `434df55` (T-93, A-97)
**Date:** 2026-12-28   **Reviewer:** Claude Opus 5.6 (AI; a fresh session; did not write the code, did not see the implementation chat; worked from this report, A-97, the T-92 and T-93 entries of the log and the code). maldun (human, not yet).
**Scope:** F-7 and F-8 only; `77d5f13..434df55`. The log was not taken as proof: every claim below was checked again in clean clones (`.venv` and `third_party` linked from the main checkout, each clone's own `src` in use).

### Verdict of the third run
**Proposed: not verified yet.** F-7 as it was reported is fixed, and F-8 is fixed. But the new rule breaks a neighbouring case that was right on `77d5f13` (F-10, a regression): if a second, unrelated general type has a member of the same name, the mark is written with the plain name and means the wrong member. The pilot rejects some of these texts, and the translator ends with exit code 0.

The code does what REQ-SWR-043 says, so the wording is the gap again. It needs one word from maldun, then a short task and a check of F-10 alone. If maldun accepts F-10 as a known limit, the verdict would be **verified with accepted deviations** (F-7 and F-8 closed; F-10, F-11, F-12 accepted or routed; F-6 and F-9 as before).

Proposed by: Claude Opus 5.6, 2026-12-28.

Approved by:

### F-7 and F-8 against the code
| # | Result | Evidence |
|---|---|---|
| F-7 | **fixed as reported; the rule causes F-10** | Own models, translated with `434df55`, then the pinned pilot. All accepted without a warning: the model of F-7 in one file (`Car::engine`), in two files with `redefines(Sport.engine)` and with `Car` imported (`cars::Car::engine`), in three files (`base::Car::engine`); a mark in a class below `X`, with and without a mark in `X`; `v8` renamed again (`Sport::v8`); `engine` renamed twice in a line; a diamond where both sides renamed; a diamond where `Van(Car)` still hands the name down (`engine`); a mark on a class the part derives from directly (`engine`); a member of the old name with a mark (`:>> Car::engine`); two unrelated types that both renamed (`B::e`); quoted names. On `77d5f13` the pilot rejects 13 of these models |
| F-8 | **fixed** | The three surviving faults planted again, one at a time, unit and acceptance tests without the pilot (2241). Each is found by exactly one test of `test_renamed_replacements.py`, see the table of faults |

In all, 46 own models: 4 are refused with an error (a nested class that derives from another class than `Part`, twice; a nested part as the member; a class that does not derive from the one named), 36 are accepted without a warning, and 6 are rejected by the pilot with exit code 0 of the translator. All 6 belong to F-10.

The case "`owner` is None" cannot be reached by a translation: `_redefinable` refuses a mark without a known owner before `mark_target` is called (F-11).

### Planted faults
| Fault | Found? | By |
|---|---|---|
| F-8: `_named` ignores `covered` | yes | `test_a_declaration_that_another_general_type_hands_down_is_named_once` |
| F-8: `seen` also keeps the empty key | yes | `test_two_general_types_that_both_renamed_the_member_are_both_replaced` |
| F-8: `_marked` compares the whole `G::e` | yes | `test_a_mark_on_the_old_name_below_the_renaming_class_says_it_once` |
| `mark_target` ignores `owner` | yes | `test_a_mark_above_the_renaming_class_is_written_with_the_class`, TC-SWR-093 (one file; `Car` imported) |
| `resolve_marks` passes None as `owner` | yes | the same three |
| `generals_of(owner)` replaced by `[general]` | yes | the same three |
| `generals_of(owner)` replaced by `[owner]` | yes | 6 tests |
| the new branch never finds the name | yes | 15 tests |
| `any` replaced by `all` | **no** | F-11 |
| the declaring class looked up from `owner`, not from the class in the mark | **no** | F-11 |
| without `owner`, always the plain name | **no** | F-11 (code that no translation reaches) |

### New findings of the third run
| # | Finding | Severity | Destination |
|---|---|---|---|
| F-10 | A mark is written with the plain name if an unrelated general type hands down a member of that name; it then means that member | major (invalid or wrong output with exit code 0); **a regression** for `redefines(Sport.engine)` | Phase 2 (wording of REQ-SWR-043, maldun), then Phase 3, regression test first |
| F-11 | 3 of 8 further faults in the new lines of T-93 survive | minor (tests) | Phase 3, with F-10 |
| F-12 | The third model of TC-SWR-093 is not in the signed A-97 | minor (record) | maldun, one line in A-97 |

#### F-10: an unrelated class with the same name
```python
class Car(Part):
    engine: E
class Sport(Car):
    v8: F = redefines(Car.engine)
class Truck(Part):
    engine: attribute[float]
class X(Sport, Truck):
    y: F = redefines(Sport.engine)
```
| Mark in `X` | `77d5f13` | `434df55` |
|---|---|---|
| `redefines(Sport.engine)` | `redefines Car::engine`, accepted | `redefines engine`, **rejected**: "An occurrence, item or part must be typed by occurrence definitions" |
| the same, `X` in a second file | `redefines cars::Car::engine`, accepted | `redefines engine`, **rejected** |
| the same, `X(Truck, Sport)`, or `X(Mid, Truck)` with `Mid(Sport)` | `redefines Car::engine`, accepted | `redefines engine`, **rejected** |
| `redefines(Car.engine)` | `redefines engine`, rejected | the same: not a regression, F-7 is still open here |
| no renaming: `X(Truck, Car)` with `redefines(Car.engine)` | `redefines engine`, rejected | the same: not a regression. With `Car::engine` put in by hand the pilot accepts it |

- `Sport` hands down no `engine`, so the only `engine` that `X` sees is that of `Truck`. If it is a part and not an attribute, the pilot accepts the text without a warning, but by the same reasoning `y` then redefines the engine of `Truck`, not that of `Car`. That is a wrong result nobody reports.
- The translator does warn that `X` inherits `engine` from `Car` and `Truck` and asks to declare it in `X`. It does not say that the mark is written for the other member.
- Cause: `mark_target` asks whether *any* general type hands down *the name*. It must ask whether the declaration that the mark names comes down (`Car`'s, or one that replaced it under the same name).
- REQ-SWR-043 as amended by A-97 says the same as the code ("If no general type of the part that holds the mark hands down the name"). The table of A-97 says otherwise: `redefines(Sport.engine)` gives `Car::engine`, "as today". The second run of this report proposed the wording and did not see the case.
- A wording that covers it: "If the plain name does not reach the part that holds the mark, or reaches it also or only from another class than the one the mark leads to, then ... with the class that declares it". Not tried in code.
- No `.pyoil` file of the repository meets the case.

#### F-11: faults that survive
| Fault | What it changes |
|---|---|
| `any` becomes `all` | the diamond where only `Van(Car)` hands down `engine`: `engine` becomes `Car::engine`; the pilot accepts both. No test has a mark below two general types of which one renamed |
| the declaring class is looked up from `owner` | `L(K1, K2)`, both renamed `e`, with `redefines(K2.e)`: today `B::e`, which is right; the fault would name the class Python finds first, `A` |
| without `owner`, always the plain name | nothing: only a direct call without `owner` gets there, and no test makes one. The default `owner=None` could go; A-97 asked for it |

#### F-12: the third model of TC-SWR-093
A-97 names two models: one file, and two files that import only `F` and `Sport`. The builder added a third (`X` also imports `Car` and names it). Its first expected line, `Car::engine`, was wrong and was corrected to `cars::Car::engine` with `staging/a97b`.
- **Acceptable.** The addition only makes the check stricter, and it is the only two-file model that needs the new rule: with the old code the other one passes. The corrected line follows from the signed text of REQ-SWR-043 ("with the package in front if that class is defined in another file") and from the table of A-97, not from the output of the code. I checked it apart from the product's tests: the pilot accepts `cars::Car::engine`.
- What is missing is the record. A-97 was signed before the third model existed, and neither the model nor the correction is written there. The two install commits are the only sign that maldun agreed.
- The code (`776c9d9`) was committed before the correction (`9a6d763`), so the third model is red on `776c9d9`.

### Protected material of the third run
| Question | Result |
|---|---|
| Changes since `77d5f13` | only in `9333a5b` and `9a6d763` (`plan: amend A-97`): `tests/helpers/renamed_models.py`, `tests/acceptance/translate/test_mark_above_renaming.py` (new), `tests/acceptance/reference/test_declared_again_renamed_pilot.py`, and one `Applies to` line in `test-requirements.md` (TR-CON-010 gets TC-SWR-093) |
| Same as staged | byte for byte: `9333a5b` as `staging/a97`; at `434df55` the two corrected files as `staging/a97b`, the pilot test as `staging/a97` |
| Weakened or removed | nothing. The models and tests of A-96 are unchanged; the pilot test gets one more case and one more test. `9a6d763` changes one expected line and two comments (F-12) |
| Signature | A-97 carries maldun's name and a date. All commits, the builder's too, have the same author, so the repository cannot prove who ran the installs |
| `stages.yaml`, `ruff.toml`, `pyrightconfig.json`, `pyproject.toml`, lock file, `deferred.md`, `decomposition.yaml`, `plausibility.yaml`, `.claude` | unchanged; `agent_config_diff.py --base 77d5f13`: no changes |

### Existing models in the third run
All 71 `.pyoil` files were translated with `77d5f13` and `434df55`. Texts, messages and exit codes are identical for all 71 (30 of them end with an error on both).

### Automated checks of the third run
Clean clone of `434df55`. **Local run, no CI**, so this is no evidence for the merge gate.

| Check | Result |
|---|---|
| All stages (`run_stages.py --keep-going`) | all 15 steps pass: unit 1124, `accept-pilot` 75, `integrate-pilot` 13, `smoke` 18, `unit-pilot` 2 |
| REQ-SWR-043 | text, rationale and History as in A-97; Verified by has TC-SWR-093, also in the table of the node; `test-spec.md` has the row and the scenario of TC-SWR-093 and the wider TC-STR-051 |
| `model_sync.py`, then `--write` | no findings, 2101 mirrored items; `--write` changes nothing. `binding-map.md` is unchanged since `77d5f13` and has no row for REQ-SWR-043 |
| `trace_check.py`, `goal_check.py`, `binding_check.py`, `test_doc_check.py`, `decomp_check.py` | output identical to `77d5f13`: 9 errors in `trace_check.py` (F-9 and the 6 overlay markers), 81 in `decomp_check.py`, 114 in `test_doc_check.py`; `goal_check.py` fails on both. No new error |
| `sysml_check.py` | 0 errors, 0 warnings, parsed by the pilot engine |
| Code standard (A-54) | ruff, mypy, pyright, ty and constants pass; `complexipy`: `mark_target` 4, `resolve_marks` 8 (the limit); no new `noqa`. The docstring of `mark_target` says what the code does and has its `Requirements:` line |

### Not checked in the third run
- Everything outside F-7 and F-8, and the tools the second run did not run.
- F-6 and F-9 (records, maldun's): the three errors of F-9 in `trace_check.py` are still there.
- Which member the plain name means when both classes hand it down (`X(Car, Truck)`) was seen only through the pilot's verdict: the first general type seems to decide.

## Second run: `77d5f13` (T-92, A-96)
**Date:** 2026-12-28   **Reviewer:** Claude Opus 5.5 (AI; a fresh session; did not write the code, did not see the implementation chat; worked from this report, A-96, the T-92 entry of the log and the code). maldun (human, not yet).
**Scope:** `65e5353..77d5f13`: `acf4651` (records), `d672b65` (A-96, protected tests), `77d5f13` (T-92). The log was not taken as proof: every claim below was checked again in a clean clone of `77d5f13` (`.venv` and `third_party` linked from the main checkout, the clone's own `src` in use).

### Verdict of the second run
**Proposed: not verified yet.** F-1 is fixed in every form of its table but one: F-7. F-7 is older than this goal, but like F-1 the translator reports success for a text the pilot rejects, and A-96 meant to close F-1. The repair is small: the rule of REQ-SWR-043 needs one word from maldun, then a short task and a third run of F-7 alone.

If maldun accepts F-7 as a known limit (it is not a regression: `e2ca677` writes the same text), the verdict would be **verified with accepted deviations** (F-2 closed; F-6, F-7, F-8, F-9 accepted or routed).

Proposed by: Claude Opus 5.5, 2026-12-28.

Approved by:

### F-1 to F-5 against the code
| # | Result | Evidence (own models, translated with `77d5f13`, then the pinned pilot) |
|---|---|---|
| F-1 | **fixed, except F-7** | The model of F-1: `part :>> G::e : F;`, accepted. G and L in another file: `part :>> cars::G::e : F;`, accepted together. Three files (G, L, N each in its own): `part :>> base::G::e : F;`, accepted. `import cars as c` with `c.L`: `cars::G::e`, accepted. `K(A)` renames, `B` declares, `L(K, B)`: `:>> A::e, B::e`, accepted. A-94 `redefines(Sport.engine)` in one and two files: `redefines Car::engine` / `cars::Car::engine`, accepted. A class below N that declares `e` again: `:>> e`, accepted. Both `e` and `h` renamed one after the other: `:>> G::e`, `:>> L::h`, accepted. Quoted names (`class item`, member `end`) and a file named `package`: `'item'::'end'`, `'package'::G::e`, accepted. A diamond in which the other side still hands down `e`: `:>> e`, accepted. **Still rejected:** `y: F = redefines(Car.engine)` below `Sport` (F-7) |
| F-2 | **fixed** | The model of F-2: `attribute :>> M::x, N::x : Real;`. The pilot warns only at `M` (line 12), as decided for T-89; the warning at `L` is gone |
| F-3 | **fixed** | `contracts/IF-002-structure-model.md` is v14: `replaces` on the five members, the wider values of `redefines`, a paragraph with the rule. No field was added. The paragraph was not read by maldun (the log asks for it) |
| F-4 | **fixed** | `skills/read-pyoil/SKILL.md`: `attribute x : T default = value`, two rows for a name declared again. The installed skill is a link into the worktree `connect` and still shows the old text |
| F-5 | **fixed** | I planted the three surviving faults again, one at a time (hidden type with two replaced types not checked; a bound value over a plain one refused; an interface named "a part" in the message). Each is now found, and each by exactly its new test in `test_renamed_replacements.py` (1 failed, 1119 passed each time) |

### New findings
| # | Finding | Severity | Destination |
|---|---|---|---|
| F-7 | A mark that names a class *above* the one that renamed the member still gives a text the pilot rejects | major (silent invalid output), not a regression | Phase 2 (wording of REQ-SWR-043, maldun), then Phase 3, regression test first |
| F-8 | Planted faults in the T-92 code: 3 of 9 survive; each changes the output of a case A-96 names | minor (tests) | Phase 3, unit tests |
| F-9 | Records after the triage: three new `trace_check.py` errors, FB-04 still names A-96 as proposed | minor | maldun, next records commit |

#### F-7: `redefines(Car.engine)` below `Sport`
```python
class Car(Part):
    engine: E
class Sport(Car):
    v8: F = redefines(Car.engine)
class X(Sport):
    y: F = redefines(Car.engine)
```
gives `part y : F redefines engine;` with exit code 0; pilot: `REJECTED ... Couldn't resolve reference to Feature 'engine'`. The same text on `e2ca677`, `65e5353` and `77d5f13`. It was the last row of the F-1 table.
- Cause: `Hierarchy.mark_target` asks whether the class *named in the mark* (`Car`) hands the name down. `Car` declares it, so the answer is yes. What matters is whether the general types of the class that holds the mark (`X`) hand it down, and `Sport` does not.
- REQ-SWR-043 as amended says the same as the code ("If the class named in the mark hands down the name no longer"), so the code meets the requirement word for word. The wording is the gap: with "if no general type of the part that holds the mark hands the name down" the case is covered, and `redefines(Sport.engine)` keeps its result (`Car::engine`).

#### F-8: planted faults in the T-92 code
Unit and acceptance tests without the pilot, one fault at a time:

| Fault | Found? | What it changes (own model; the pilot accepts both texts) |
|---|---|---|
| `_renames` never true | yes | |
| the package left out of `spelled` | yes | |
| `mark_target` always the plain name | yes | |
| `spelled_with_class` only for two or more | yes | |
| `part_modules` not filled in `model_set` | yes | |
| no classes looked up in `hiding.py` | yes | |
| `_named` ignores `covered` | **no** | the diamond where `B(A)` still hands down `e`: `:>> e` becomes `:>> A::e, B::e` |
| `seen` also keeps the empty key | **no** | `L(K1, K2)`, both renamed (A-96 table, row 4): `:>> A::e, B::e` becomes `:>> A::e` |
| `_marked` compares the whole `G::e` | **no** | `e: F = redefines(L.e)` below `L`: `part :>> G::e : F;` gets a second `redefines G::e` |

The second row is a form A-96 names in its table and that no test covers. The pilot accepts all three changed texts, so none is a wrong result today. They are gaps in the tests.

#### F-9: records
- `trace_check.py`: 9 errors (6 on `65e5353`). New: FB-04 ("in plan"), FB-05 and FB-06 ("implemented") are referenced by no requirement. They came in with the triage in `acf4651`.
- FB-04 "Resolved by" still says "F-1 with A-96 (proposed)". A-96 is signed and T-92 is done.
- F-6 is unchanged: no rows for T-88 to T-92 in `prototype/status.md`, nothing in `review-log.md` or `prototype-tests.yaml`, `deployment/current-state.md` last changed in `e2ca677`.

### Protected material
| Question | Result |
|---|---|
| Changes since `65e5353` | only in `d672b65` (`plan: amend A-96`, author maldun): three new files (`tests/helpers/renamed_models.py`, `tests/acceptance/translate/test_declared_again_renamed.py`, `tests/acceptance/reference/test_declared_again_renamed_pilot.py`) and two `Applies to` lines in `test-requirements.md` (TR-CON-010, TR-RDF-001 get TC-STR-051 and TC-SWR-092). Nothing removed or weakened |
| Same as staged | the three files are byte for byte those in `specs/snakeoil/staging/a96/` |
| Signature | A-96 carries maldun's name and a date. The repository cannot prove who typed it |
| `stages.yaml`, `ruff.toml`, `pyrightconfig.json`, `pyproject.toml`, lock file, `.claude` | unchanged since `65e5353` |
| `agent_config_diff.py --base 65e5353` | one row: `skills/read-pyoil/SKILL.md` (+3 −1), F-4. A person reads it |

### Existing models
All 71 `.pyoil` files were translated with `65e5353` and `77d5f13`. Texts, messages and exit codes are identical for all 71 (30 of them end with an error on both).

### Automated checks
Clean clone of `77d5f13`. **Local runs, no CI**, and the runner calls the tree dirty because of the two links. So this is no evidence for the merge gate.

| Check | Result |
|---|---|
| Stages 0 and 1 (`run_stages.py --upto 1 --keep-going`) | all 11 pass; unit 1120 |
| Stage 4 (`--only 4 --keep-going`) | all 4 pass: `accept-pilot` 72 (69 before; the three new of TC-STR-051 and TC-SWR-092 among them), `integrate-pilot` 13, `smoke` 18, `unit-pilot` 2. Stage 4 was not run as a whole in T-92; now it was |
| `trace_check.py` | 9 errors: the 6 known overlay markers and F-9 |
| `binding_check.py` | exit code 0; root 145 of 245 fixed (59 %) |
| `sysml_check.py` | 0 errors, 0 warnings; parsed by the pilot engine (`jupyter-sysml-kernel-0.63.0`, Java 25). This settles an open point of the first run |
| `model_sync.py` | 13 node folders, 2099 mirrored items, no findings |
| `decomp_check.py` | 81 errors, the same 81 as on `65e5353` |
| `test_doc_check.py` | 114 errors, as on `65e5353`; none in the new tests |
| Speed | a chain of 250 classes with 20 attributes each, declared again in every class, median of three: `e2ca677` 4.0 s, `65e5353` 8.9 s, `77d5f13` 10.7 s. No bound exists (HLS: "no bound", NFR-4 "feels instant"). A note for Phase 7, not a finding |

### Not checked in the second run
- gitleaks, semgrep, bandit, pip-audit, vulture, jscpd, the license check, the merge gate, `req_prototype_tests.py` (as in the first run).
- A class with two general types that renames the member of only one of them (`L(G, H)`, `h = redefines(G.e)`): `77d5f13` writes `:>> H::e, G::e` below it, `65e5353` wrote `:>> e`. The pilot accepts both; the translator warns at `L`. Which `e` SysML's `redefines e` in `L` means, and the order `H` before `G`, I did not settle.

## Verdict of the first run
**Proposed: not verified yet. F-1 goes back first; after its fix a short second run is enough.**

- **F-1 (major, a regression):** if a class replaced an inherited part under *another* name (`h: F = redefines(G.e)`), and a class below declares the old name `e` again, the translator ends with exit code 0 and the pilot **rejects** the text. The code before this goal gave a text the pilot accepts. `redefines(Sport.engine)` of A-94 has the same fault.
- Everything else I tried of OC-1 to OC-4 holds, also over several files, in diamonds and in chains. All 15 stages pass.
- F-2 to F-6 are minor and can be accepted as deviations.

If maldun prefers to accept F-1 as a known limit, the verdict would be "verified with accepted deviations". I do not propose that: the translator reports success for a text that is not valid.

Proposed by: Claude Opus 5.6, 2026-12-28.

Approved by:

## Findings
| # | Finding | Severity | Destination |
|---|---|---|---|
| F-1 | Declaring a name again below a class that redefined it under another name gives a text the pilot rejects | major | Phase 3, regression test first; what to write needs a word from maldun (Phase 2) |
| F-2 | If two direct general types lead to different declarations, but one of them leads to both, only one is redefined | minor | Phase 3, or accept |
| F-3 | `contracts/IF-002-structure-model.md` is still v13, without `replaces` | minor | Phase 3, documents |
| F-4 | The skill `read-pyoil` still teaches `attribute x : T = value` | minor | Phase 3, documents |
| F-5 | Three planted faults are found by no test; the code is right in each case | minor (tests) | Phase 3, unit tests |
| F-6 | Records, see below | minor | maldun, next records commit |

### F-1: the old name is gone in SysML
```python
from snakeoil import Part, redefines
class E(Part): ...
class F(E): ...
class G(Part):
    e: E
class L(G):
    h: F = redefines(G.e)
class N(L):
    e: F
```
gives, with exit code 0 and no message:
```
part def L :> G { part h : F redefines e; }
part def N :> L { part :>> e : F; }
```
Pilot: `REJECTED ... ERROR: Couldn't resolve reference to Feature 'e'.`

- **Cause (my reading):** in SysML `h` takes the place of `e`, so `L` hands down no `e`. `Hierarchy` looks for names as Python does, where `L` still has `e`.

| Variant | `e2ca677` | `65e5353` |
|---|---|---|
| the model above | `part e : F;`, pilot accepts | rejected |
| the same with `G` and `L` in another file | not run | rejected |
| `K(A)` with `h = redefines(A.e)`, `B` with `e`, `L(K, B)` with `e: F` | accepted with a warning | `:>> K::e, B::e`, rejected |
| A-94: `class X(Sport)`, `y: F = redefines(Sport.engine)`, where `Sport` has `v8: F = redefines(Car.engine)` | error, nothing written | exit code 0, rejected |
| the same written `redefines(Car.engine)` | exit code 0, rejected | the same: an older fault with the same cause |

- The form is not exotic: `examples/corpus_redefinition.pyoil` redefines under another name three times. A class below `SmallVehicle` that declares `eng` again meets the fault.
- Not affected: a diamond in which another path still hands down `e`, and `e` and `h` declared in the same class. The pilot accepts both.
- For `N` the pilot accepts each of these, without a warning: `part e : F;`, `part :>> h : F;`, `part e : F redefines h;`, `part :>> G::e : F;`. They do not mean the same, so which one is right is a question of the specification.

### F-2: one of two is redefined
```python
class A(Part):
    x: attribute[float]
class B(Part):
    x: attribute[float]
class M(B, A):
    y: attribute[float]
class N(A): ...
class L(M, N):
    x: attribute[float]
```
- `L` gets `attribute :>> x : Real;` and the pilot warns at `L` ("Duplicate of inherited member name 'x' from A"). With `:>> M::x, N::x` the warning at `L` is gone (tried).
- This is near to decision 2 of T-89, but not the same: there `L` had one direct general type and no better form. Here REQ-STR-049 can be met.
- The translator does warn at `M` and says what to do, so the user is not left alone. Cause: `_through` in `support/inheritance.py` takes the first direct type for each declaration.

### F-5: planted faults
35 faults were planted, one at a time, and the unit and acceptance tests run without the pilot. 31 are found, four survive. One of the four changes only the record of a model that is refused anyway. The others deserve a test:

| Fault that survives | Behaviour today (own model) |
|---|---|
| with two replaced types, the member's own type is not checked for being hidden (`e: F` in `L(A, B)` beside a member `F`) | right: error |
| a bound value (`v: attribute[float] = e.n`) over a plain one is refused | right: accepted, `:>> v : Real = e.n` |
| an interface has no kind in the message | right: "as an interface" |

F-1 is itself a gap in the tests: no test declares a name again below a mark with another name.

### F-6: records
- The change of `test_if_002_slice4.py` and `test_if_002_slice7.py` (`146e4fb`) follows from IF-002 v14 in A-92, but A-92 does not name the two files. The log does. Its install script and patch are only in the main checkout (`specs/snakeoil/staging/redefine-t89/`), not on this branch.
- `prototype/status.md` has no rows for T-88 to T-91 (the log says so). `prototype-tests.yaml` and `review-log.md` do not have the new requirements. `deployment/current-state.md` was last changed in `e2ca677`.
- `feedback/FB-04.md` still has the status "New" and nothing in "Resolved by".
- `decomp_check.py` has 9 more errors than on `e2ca677`: the nine new requirements lack a refinement, a "Whole-node" reason or a parent one level up. The same open kind as in earlier reports.
- `test_doc_check.py` has 114 errors (97 on `e2ca677`). Those I looked at are missing Given/When/Then comments in the new unit tests.

## Outcome criteria
| ID | Result | Evidence (own models; accepted means: by the pilot, without a warning, unless said) |
|---|---|---|
| OC-1 | **partly met: F-1** | Attribute (number, text, truth value), part and port over one, two and three general types; a chain of five classes; diamonds with none, one or both sides declaring again; names that need quotes; general class later in the file; `Many` and `Ref`; two and three files, by `from` and by `import ... as` |
| OC-2 | met | Every plain value is `default =`, also `-5`, `-0.0`, an empty text and `false`. A value replaced from another file is accepted together with its base |
| OC-3 | met | Formulas and bound ends keep `=`, also when they replace a plain value |
| OC-4 | met | Other kind, unfit type, port in place, formula and bound end: exit code 1, one error at the line of the member with a reason, no output. Also when the general class is in another file, and when the fault itself is in an imported file |

## Verification matrix
| Requirement | Evidence | Result |
|---|---|---|
| REQ-STR-048 | TC-STR-048 with the pilot, own models | **partly met: F-1** |
| REQ-STR-049 | TC-STR-049 with the pilot, own models with two and three types | met, except F-1 and F-2 |
| REQ-STR-050 | TC-STR-050 with the pilot, own models | met |
| REQ-DGN-052 | TC-DGN-052, own models with attribute, part, port, relation, interface | met |
| REQ-DGN-053 | TC-DGN-053, own models, also `bool` and `int` both ways | met |
| REQ-DGN-054 | TC-DGN-054, own models: across files, in a diamond, two levels | met |
| REQ-DGN-055 | TC-DGN-055, own models: across files and over two classes | met; over two classes the one warning names one of them |
| REQ-SRD-070 | TC-SRD-070, own models | met as worded; the result can be invalid, F-1 |
| REQ-SRD-138 | TC-SRD-138, unit tests | met, except F-2 |
| REQ-SWR-006 | TC-SWR-006, own models | met |
| REQ-SWR-043 | TC-SWR-047, the unit test named in A-95 | met |
| REQ-SWR-072 | TC-SWR-091, own models | met |
| IF-002 v14 | contract tests, `model.py` read | met in the code; the document is F-3 |
| TR-RDF-001 | the three pilot tests refuse any "WARNING"; on the old code all three fail with exactly that warning | met |

**Behaviour that no requirement states** (none is wrong; the first four are in the log):
- One error for a member of two general types, for the first that does not fit.
- The message names the nearest class that declares the member, which the file may not import.
- A nested part counts as a part when kinds are compared.
- A part of another name may redefine with any type (decided by maldun).
- A port may be conjugated below while an inherited `bind` or `connect` uses it. The pilot accepts it; nothing says that the ends still match.

## Protected material
| Question | Result |
|---|---|
| Changes for this goal since `171b346^` | `171b346` and `c29a86a` (A-92), `146e4fb` (IF-002 v14, see F-6), `db1c354` (A-94), `7de6f9e` (status of TR-RDF-001). The others came with G-IMPORT.PAIR (A-90, A-91, A-93) and were not examined again |
| Signatures | A-92, A-94 and A-95 carry maldun's name and a date. The repository cannot prove who typed them |
| Install of A-92 repeated in a clone | same content in all files the patches touch; `fix-tc-str-050.patch` gives exactly `c29a86a` |
| A-94 | the test diff was read: cases were added, none changed. The install was not repeated |
| Weaker checks | TC-STR-050 now allows `wrote ...` lines and still refuses every problem line; the field lists got one field more |
| `stages.yaml`, `ruff.toml`, `pyrightconfig.json`, `pyproject.toml`, lock file, `.claude` | unchanged since `e2ca677` |
| New `noqa`, `skip`, `xfail` | none. Two `type: ignore` in the protected `test_if_002_v14.py`, installed with A-92 |
| Tests able to fail | with the `src` of `e2ca677`, 81 unit and acceptance tests fail, among them every new scenario |

## Existing models
All 71 `.pyoil` files of the repository were translated with the code of `e2ca677` and of `65e5353`:

| Result | Files |
|---|---|
| identical text, messages and exit code | 64 |
| only `=` became `default =` | 6 |
| `default =` and two members now `:>>` (`specs/snakeoil/ideas/button.pyoil`) | 1 |

Exit codes and messages are the same for all 71. The pilot accepts `button` and the examples without a warning; the two `car.pyoil` that import a file were left out of that run.

Models of users can be refused now: a port `Port[...]` or `@port` declared again, another kind, a wider type. The changelog says so.

## Automated checks
Clean clone of `65e5353`, `.venv` and `third_party` linked from the main checkout, the clone's own `src` in use (checked). **Local runs, no CI**, so no evidence for the merge gate.

| Check | Result |
|---|---|
| Stages 0 and 1 (`run_stages.py --upto 1`) | all 11 pass; unit 1110, acceptance 1111, integration 21 |
| Stage 4 (`--only 4 --keep-going`) | all 4 pass: `accept-pilot` 69, `integrate-pilot` 13, `smoke` 18, `unit-pilot` 2 |
| `trace_check.py` | 6 errors, the known ones of the overlay markers |
| `model_sync.py` | no findings |
| `binding_check.py` | exit code 0; 59 % of the root node is fixed |
| `sysml_check.py` | 0 errors, 0 warnings |
| `req_lint.py` | nothing blocking for these requirements; REQ-SWR-043 has 38 words (limit 35) |
| `goal_check.py` | 3356 errors (3294 on `e2ca677`), the open kind of earlier reports; not looked at one by one |
| `decomp_check.py`, `test_doc_check.py` | see F-6 |
| `agent_config_diff.py` | no change |
| Speed | a chain of 250 classes with 20 members each: 8.7 s, before 4.9 s (one run each, other work on the machine) |

## Not checked
- gitleaks, semgrep, bandit, pip-audit, vulture, jscpd, license check: not run (ruff `S` is clean, the lock file is unchanged). The merge gate and `req_prototype_tests.py` were not run.
- The overlay with members declared again: my one model was refused for another reason, by the old code too. Only an error of this goal was seen to come through it.
- Members declared again together with `perform`, actions and state machines: my model was faulty and was not repeated.
- Whether a redefinition without a value (`x: attribute[float]` over `= 1.0`) keeps the old default in SysML as it does in Python. The pilot accepts the text; the meaning was not evaluated.
- Whether `sysml_check.py` parsed with the pilot engine or only by its own rules.
- G-IMPORT.PAIR beyond its use here.

## Notes for Phase 7
- A user who sees "holds always and cannot be replaced" may ask how to make a formula replaceable.
- FB-09 (nested part of the same name) was met again in two own models; the pilot warns, as accepted.
