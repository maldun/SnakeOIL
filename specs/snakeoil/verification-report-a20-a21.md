# Verification report: amendments A-20 and A-21 with tasks T-42 and T-43 (fixes of the slice 8 findings)

**Verdict proposal: Verified with findings.** All findings of the slice 8 report that the amendments name (F-1 to F-4, F-6, F-10) are fixed, F-7 and F-9 are fixed in substance, and the later slice 9 work did not undo any of it. The fast suite (649), the real-pilot suite (21), strict mypy and ruff on `src` are green, every installed protected check equals its staged copy, and the model's translations of all 13 shipped examples and the four amended goldens are ACCEPTED by the pilot. No blocker. Probing found one case where `translate` exits 0 and the pilot rejects (F-1, an alias of or a comment about a `@usage` context class, an interplay with slice 9), four smaller gaps in the same family as the slice 8 findings (F-2 to F-4, F-6), a group of mutation survivors (F-5), and stale documents (F-7). The verdict itself is for people (maldun); no Status line, requirement, test or code was touched.

- Reviewer: AI reviewer (Claude Sonnet 5.5), fresh session without the implementation chat, 2026-12-01. Owner: maldun.
- Verified commit: `8f5057e` on `goal/mvp` (HEAD at the start). Range of the amendments: `plan-baseline-slice8..plan-baseline-slice9~1`, plus the slice 9 diff of the files named in the brief.
- Environment: scratch worktree of `8f5057e` with the repository's `.venv` and `third_party` linked, `PYTHONPATH=src`, container engine present (real pilot). Scratch folder (probe models, runner, mutation script, outputs): `/tmp/claude-1000/-home-maldun-prog-Skills-SnakeOIL/18ec0be4-b796-4296-9e4e-b24b563888f5/scratchpad/a20/` (`p1.py` to `p5.py` probe sources, `run.py` runner, `o1`..`o5` the models and translations, `res*.txt` results, `mutate.py` with `mut.txt` and `mut2.txt`, `mutwt` the mutation tree, `c_e57400b`, `c_6978b8a`, `c_f430de3`, `c_e32e626` worktrees for the intermediate counts, `ex` and `exp` the example translations and copies); `wt` is the verified tree. The probe folder of the slice 8 report no longer exists; I re-created its cases (all of F-1 to F-6) in `p1.py`.

## Slice 8 findings, re-checked

| Slice 8 finding | Result | Evidence |
|---|---|---|
| F-1 library member not checked | **fixed** | `from snakeoil.lib.isq import Nope`, `isq.Nope` (also through `from snakeoil.lib import isq`, as alias target, `scalar_values.Integr`) are errors with name and line; `isq.A.b`, `a.b.c`, `isq.TorqueValue.x` are errors naming the context; the members come from the stubs by `ast` (`library_members`), nothing is run. Mutations of both checks and of the member list are killed |
| F-2 duplicate names comment / alias / definition | **fixed** (gap F-2, F-3 below) | comment twice, comment vs definition (both orders), vs alias (both orders), vs import, alias twice: errors "already used"; the pilot no longer sees any duplicate for these. The taken set mutations (names, imports, aliases, comments, not recording a comment name) are all killed. Remaining: SysML-name clash after lowering (F-2), import vs definition (F-3) |
| F-3 constructs vanish | **fixed** | docstrings of unit type, nested part, action, nested action, state machine, state are written (A-21); late string in module, part, nested part, state, machine, requirement class, `@usage` class and derivation class: warning with line; second `doc(..., about=X)`: warning, later text kept; `@private`/`@public` on a nested part, both marks, on a unit type or action: errors; `x = isq.A.b`: error; `import os`, `from os import path`, `from . import x`, `import snakeoilx`: warning; `typing`, `__future__`, `snakeoil.*` silent |
| F-4 alias as type or base, alias before target | **fixed** | alias as base, member type, attribute type, library alias, `Ref`, `Many`, `Conjugate`, usage type: error naming the alias (derivation end: see F-4); alias target, `about` of `comment` and `doc` defined further down: error "defined later (line N)"; `B = B` is an error |
| F-5 edge cases | **pinned or fine** | alias chains (also a library alias with comment and doc), alias named like a keyword (`part`, `state`, `item`), like the package (`snakeoil`) or `module`, import clashing with a definition (F-3 below), `import ... as` twice, `from snakeoil.lib import isq as q`, unicode names, multi-line comments with CR, tab, `*/`, an empty comment: all translate or fail as specified, pilot ACCEPTED, strict mypy clean (cases listed under the probes) |
| F-6 mutation survivors | **fixed, four new survivors** | the nine survivors of slice 8 are killed (quoting of alias, alias target, comment name and `about`; `break_marks` and `rstrip` on comments; alias of alias; alias vs import; `from ... import isq as q`; `as` on a member; visibility precedence). My own 74 mutations leave 7 alive, see F-5 |
| F-7 mirror, approval log | **fixed** | `model_sync.py --check`: 0 errors, 0 warnings (1220 items); A-18 and A-19 carry "Approved by: maldun, 2026-11-30 (in chat; installed by maldun in `4869586`)"; A-20 and A-21 carry approver, date and the install commit and tag |
| F-9 stale documents | **partly** | the documents of slice 8 are refreshed; new stale items for T-42, T-43 in F-7 below |
| F-10 ruff in two protected tests | **fixed** | `ruff check src tests`: all checks passed. The two edits are exactly `next(...)` for `[...][0]` and the import order (see the next section). Three slice 8 test files are still not `ruff format` clean (known, F-7) |

## Protected material (check 2)

| Item | Result |
|---|---|
| Installed A-20 tests against `staging/a20/tests/` (`cmp`): `test_read_structure_a20.py`, `test_write_structure_a20.py`, the two slice 8 files | byte-identical |
| Installed A-21 tests against `staging/a21/tests/` | reader a21 and contract `test_if_002_v7.py` identical; writer `test_write_structure_a21.py` differs in one place: the list of two `StateDef` is broken over four lines (`ruff format`), no behavior change |
| Four goldens (`thermostat`, `thermostat_structure`, `lamp_actions`, `snake`) against `staging/a21/golden/` | identical. Their change against the previous version is added `doc` blocks only (and the body braces of the unit type), each repeating the docstring of the example word for word (TR-SL8-007); `lamp_structure` also differs from the slice 8 baseline, but that is A-19 (`4869586`), not A-21 |
| `patch_tests.py` effects: field lists in `test_if_002_slice4/5/6.py`, `Celsius` in the two mocks, hand-made models in `test_write_structure_slice5/6.py` | all present exactly as the patch states, nothing else changed in these files |
| A-20 touch of two slice 8 tests (`git diff 4869586 f430de3`) | `[...][0]` became `next(...)` (RUF015) and the import of `PortDefinition` moved after `PortDecl` (I001): no behavior change |
| `git diff plan-baseline-slice8 plan-baseline-slice9~1 -- tests` | besides the new files only: the A-19 corrections (`test_write_structure_slice8.py` TC-SWR-050, 056, `test_translate_requirements.py` TC-RQT-003, goldens `lamp_*`), the A-21 patches above, `test_if_002_slice4/5/6.py`, the removal of `tests/.amend-backup-slice8/` and of two contract `.bak` files, and the unprotected `test_behavior_scenarios.py`, `test_f6_decisions_slice4.py` (both as the log states), plus the new unit file `test_package_forms_reader.py`. No check of slices 1 to 7 changed except the intended ones |
| Slice 9 after `plan-baseline-slice9` | the golden correction and `test_if_002_slice8.py` (`[-8:-4]`), as the slice 9 report says; none touches A-20 or A-21 behavior |
| `skip` / `xfail` in acceptance tests | none new (the existing `skipif` for a missing Flashlight port and container engine) |
| `contracts/IF-002-structure-model.md` | v8 now; the six v7 types (`UnitType`, `NestedPart`, `ActionDef`, `NestedAction`, `StateMachineDef`, `StateDef`) end with `doc: list[str]` (default empty) in the text and in `dataclasses.fields`; all 34 contract rows match the dataclasses field by field and in order (script comparison; the one apparent mismatch is the row "lower: int and upper: int", my parser). A v6 model without `doc` constructs. The header "Suite:" names a file that does not exist (known, older) |
| `test-requirements.md` | TC-SRD-087..099 and TC-SWR-058..060 are in the Applies-to lines of TR-SL8-002, 003, 005; TR-SL8-007 present |
| `prototype-tests.yaml` | still lacks PRT-18, PRT-19 (known, slice 9) |

Intermediate counts, run in worktrees: `f430de3` (A-20 installed) 9 failed, 588 passed; `e57400b` (T-42) 597 passed; `e32e626` (A-21 installed) 24 failed, 581 passed; `6978b8a` (T-43) 605 passed; HEAD 649 passed. All as the log says.

## Re-run table

| Command | Result |
|---|---|
| `pytest -q` | **649 passed**, 21 deselected (5.3 s) |
| `pytest -q -m large` (alone, real pilot) | **21 passed** (113 s) |
| the 27 tests of `*_a20.py`, `*_a21.py`, `test_if_002_v7.py` | 27 passed |
| `ruff check src tests` | all checks passed |
| `ruff format --check src tests` | **3 files would be reformatted** (all slice 8 files, `test_read_structure_slice8.py`, `test_write_structure_slice8.py`, `tests/smoke/test_slice8.py`); the A-20 log says it left them, and stage 0 of `stages.yaml` has this step (not required for merge) |
| `mypy --strict src` | no issues in 36 files |
| `ruff --select C901 src` | passed |
| `snakeoil translate` of the 13 shipped examples | all exit 0 (only `thermostat` has two prose warnings, as before) |
| `refcheck check` on the 13 translations and on the four amended goldens | **all ACCEPTED** |
| strict mypy on the 13 examples copied to `.py` | no issues in 13 files; ruff (isolated) finds one unsorted import in `thermostat_structure.pyoil` (info) |
| Probe models: 5 batches, about 190 models (`p1`..`p5`) | every model with exit 0 was run through the real pilot and strict mypy; **2 REJECTED by the pilot** (F-1), none in A-20 or A-21's own areas; mypy differences: F-3 and cases that fail on purpose |
| `trace_check.py` | 30 errors, all older; **none for REQ-SRD-087..094, REQ-SWR-054, TC-SRD-087..099, TC-SWR-058..060** (the same count as in the slice 8 and 9 reports) |
| `goal_check.py` | 113 errors (GL4 once, GL5 112); 16 GL5 lines are the new A-20 requirements (in both goal scopes, not frozen: the family of F-8 of slice 8); nothing new in kind |
| `req_graph.py` | G7 for REQ-SYN-035..042 (top-level items), nothing for A-20 or A-21 |
| `req_lint.py` | no errors; four L0-GROUP warnings (groups with 11, 12, 13, 11 requirements, more than 10 per verdict: "Reading", "Vocabulary", "Writing", "Language forms") |
| `model_sync.py --check` | 0 errors, 0 warnings |
| `test_doc_check.py` | 10 errors, all T2 "no `Example:` line": five in the protected `test_read_structure_a20.py` (TC-SRD-087, 089, 092, 096, 098), two in the unit file `test_package_forms_reader.py`, three older; one T4 warning for `test_if_002_v7.py` (docstring does not start with a TC id) |
| `req_prototype_tests.py`, bandit, vulture, semgrep, dependency audit, license bill | not run (`pyyaml` and the tools are not in the environment); no change of `pyproject.toml`, the lock file, `containers/` or `.claude/` in the range. By reading: `library_members` only parses the stub files named in a fixed table with `ast`; nothing is executed or imported, no path comes from the model |
| Mutations (`a20/mutate.py`, `mut.txt`, `mut2.txt`): 74 mutations of `reader/packages.py`, `structure.py`, `actions.py`, `states.py`, `lib/__init__.py`, `writer/packages.py`, `structure.py`, `actions.py`, `states.py`, `requirements.py` (the whole suite, `-x`) | **67 killed, 7 survived** (F-5). Killed among others: both library member checks and the member list; each of the four taken-name checks and the recording of comment names; alias as base, as member type, as attribute type; the defined-later check (off, definitions only), late string (off, first statement, no recursion, as error); second doc (no warning, first kept); foreign import (off, `typing`, `__future__`); nested part visibility, both marks, precedence, arguments, kinds; `as` on a member, on the from form of a module, bare `import snakeoil.lib.isq`; alias of alias; dotted target; **each of the six `doc` constructions in the reader** (unit type, nested part, action, nested action, machine, state) and in the writer, plus part, attribute definition, port definition and module documentation; the body rule of a unit type, attribute definition and state; the position of the machine doc (after `ref` fails the Snake golden); `break_marks` on a single and a multi-line comment, `rstrip` of comment lines; quoting of alias, alias target, comment name and `about`; the visibility keyword |

## Pilot comparison (check 4)

No model that `translate` accepted with exit 0 was rejected by the pilot, except F-1 (two models). No construct vanishes without a message in the areas of A-20 and A-21 (the late-string, foreign import, repeated doc and visibility cases all report), and every error carries a line. Warnings of the pilot ("Duplicate of other owned member name") appear only in F-2.

## Verification matrix

| Requirement | Check | Evidence | Result |
|---|---|---|---|
| REQ-SRD-087 | TC-SRD-087 | `test_read_structure_a20.py`, probes (import, `isq.X`, alias target, scalar module), mutations | pass |
| REQ-SRD-088, 079 | TC-SRD-088 | acceptance, 14 probes of name clashes, mutations | pass; gaps F-2, F-3 |
| REQ-SRD-089 | TC-SRD-095 | acceptance, probes in module, part, nested part, state, machine, requirement, usage and derivation classes | pass |
| REQ-SRD-090 | TC-SRD-096 | acceptance, mutations | pass |
| REQ-SRD-091 | TC-SRD-091 | acceptance, probes for alias target, `comment` and `doc` about, alias chain | pass |
| REQ-SRD-092 | TC-SRD-090 | acceptance, probes for base, member, attribute, library alias, `Ref`, `Many`, `Conjugate`, usage | pass; message gap F-4; survivors F-5 |
| REQ-SRD-093 | TC-SRD-097 | acceptance, probes (7 import forms) | pass; survivor F-5 |
| REQ-SRD-094, 073 | TC-SRD-092, 093, 094 | acceptance, probes (star, `as` name, bare, deep, two modules, `as` twice) | pass |
| REQ-SRD-077, 078 | TC-SRD-089, 094, 098 | acceptance, probes (nested part, both marks, unit type, action, arguments, chain) | pass |
| REQ-SRD-080, 081 | TC-SRD-099 | acceptance, all six element kinds, probes with several paragraphs, tab, unicode, `*/`, `/*/`, empty, whitespace only, CR, f-string, concatenated, bytes, raw | pass |
| REQ-SWR-047, 050, 054 | TC-SWR-058, 059 | acceptance, quoted keyword names in the output, pilot | pass; survivor F-5 (multi-line doc) |
| REQ-SWR-049 | TC-SWR-060 | acceptance, golden diffs, probes (doc with and without members, state with doc only, with actions and doc, machine doc before `ref`) | pass |
| REQ-RDR-015, IF-002 v7 | TC-IFC v7 | `test_if_002_v7.py`, field comparison above | pass |
| TR-SL8-002, 003, 005, 007 | | Applies-to lines, golden diff, isolation by the suite | met |

## Code against specification, both directions (check 6)

Specified and implemented, including the error cases. The decisions the brief lists (each is not in the requirement text):

- **A named comment whose `about` is wrong still takes its name** (`C = comment("x", about=Nope)` then `C = comment("y")` gives two errors, the second a consequence of the first). Reasonable; the cascade is noise. No finding, wording amendment suggested.
- **A library import placed below its use is not "defined later"**: `T = TorqueValue` before `from snakeoil.lib.isq import TorqueValue`, and `isq.TorqueValue` in a class before `import ... as isq`, translate; pilot ACCEPTED and strict mypy clean (mypy does not flag them), so the rationale of REQ-SRD-091 does not contradict it. Python itself would raise a `NameError`, but nothing is executed. Wording amendment suggested.
- **The late-string warning names the element `string`**: fine.
- **A unit type gets a body only with documentation; a state is `state x;` only without actions and documentation; a machine's doc stands before `ref`**: all confirmed by the goldens and the pilot.
- **`test_behavior_scenarios.py` (TC-BEH-002) finds `ref`** instead of line 1, and **`test_f6_decisions_slice4.py` uses `import typing`**: both unprotected, intent unchanged, as the log says.
- **Behavior in the code that no requirement states**: `import snakeoil.lib.isq as x` followed by `import snakeoil.lib.scalar_values as x` silently rebinds `x` (the later error names the wrong module: "'TorqueValue' in 'a' is no member of the library module 'scalar_values'"); mypy accepts the rebinding. A second `public_import(X)` is silent. A unit type body `...` is an error ("unsupported construct in unit type"), older behavior. Problems are reported in the order of the checks, not by line (the late-string warning of line 3 comes before the foreign statement of line 2); no requirement asks for an order. None of these is a defect against a requirement.

## Findings

| ID | Severity | Requirement | Finding |
|---|---|---|---|
| F-1 | medium | REQ-SRD-078, 083 (reader), REQ-SWR-052 (writer); interplay with slice 9 | An alias of a `@usage` context class and a comment about it are accepted, but the context is written lowercased, so the target does not exist: the **pilot REJECTS** a translation with exit 0. Minimal model (header `from snakeoil import Part, usage, ref, comment`): `class A(Part): ...`, `x = A()`, `@usage` / `class C(Part): x = ref(x)`, then `B = C` (or `comment("n", about=C)`). Written: `part c { ref :>> x; }` and `alias B for C;` / `comment about C /* n */`; pilot: `Couldn't resolve reference to Element 'C'` at line 13. The same context class named `C` is also in the set of definition names for `about` and alias targets. Expected: an error "a context is no definition" (or write the lowercased name). Files: `/tmp/.../a20/o5/alias_of_ctx_part.pyoil`, `comment_about_ctx_part.pyoil` |
| F-2 | low | REQ-SRD-088 | The taken-name check compares Python names, not the SysML names after lowering. `c = comment("n")` next to `@usage class C(Part)` is accepted and written `part c {...}` and `comment c /* n */`; the pilot warns "Duplicate of other owned member name" (twice) and ACCEPTS, the very symptom F-2 of slice 8 was about. For an alias (`c = A`) the slice 9 check catches it ("'c' and 'C' both become 'c'"), for a comment name it does not. Expected: the same error for a named comment |
| F-3 | low | REQ-SRD-079, 088 | A library import and a definition of the same name are accepted: `from snakeoil.lib.isq import TorqueValue` with `class TorqueValue(Part): ...` (also with the import below the class) translates; the pilot gives no message, strict mypy rejects ("Name already defined" / "Incompatible import"). The same clash with a usage (`TorqueValue = A()`) or a requirement class is an error ("the name ... is already taken"), so the checks are inconsistent between definition kinds. The log and the slice 8 report call it a pinned edge case (F-5 of slice 8) but no scenario pins it. Expected: an error like the other kinds, or a stated limit |
| F-4 | low | REQ-SRD-092 | An alias used as the type of a derivation end gives a message that does not name the alias and a misleading consequence: `B = R1`, `b: Derived[B]` reports "derivation 'D': the end 'b' is typed by 'B', which is no requirement definition; it needs at least one Derived end". REQ-SRD-092 asks for the alias and the words "an alias is no type name" (the requirement names base class and member type; derivation ends are slice 9). Expected: the message of the other cases |
| F-5 | low | TC-SRD-090, 097, TC-SWR-059, TC-RQW-015 | Checks that cannot fail for the right reason (mutations the committed suite does not kill, 4 real of 7): (a) the alias check in `Ref[B]`, `Many[B]` and `Conjugate[B]` can be removed (the error then comes from the old "needs a part class" check without the word "alias"): no test uses an alias there; (b) `from .snakeoil import x` (relative, module name starts with an allowed name) is no test: dropping the `level` branch keeps all green and would let this import pass silently; (c) the `*/` break in a multi-line `doc` block (`prose_lines`, multi-line branch) is not tested: TC-SWR-059 covers comments, TC-RQW-015 a single line. The writer is correct (see `o2/d_comment_end_ml.sysml`, pilot ACCEPTED). Equivalent or harmless survivors: `found >= line` in `later` (same line cannot hold both), removal of the `*` test in the from import (still an error with another message), the final `rstrip` of block lines |
| F-6 | low (process) | tests | Stage 0 `ruff format --check src tests` fails for three slice 8 test files (the A-20 log says "left as they are"); the `test_doc_check` errors above (T2) include five in the protected A-20 test file (docstrings without an `Example:` line); the new groups exceed the review limit of 10 (four L0-GROUP warnings); the shipped `thermostat_structure.pyoil` has an unsorted import block (isolated ruff I001) |
| F-7 | low | docs | Stale: `plan.md` T-42 and T-43 are still "Planned ... after maldun installs" (no done mark, no commit); `handover.md` keeps "T-43 done ... was the next task" and the recipe (lines 105-111) and its list "Next" (line 190) still names T-43 and the re-verification as open; `deployment/current-state.md` line 5 "this line was last rewritten for slice 7, the tail below is older" and `Date: 2026-11-30` although slices 8 and 9 are covered; `docs/deviations.md` D-13 still says "to be confirmed by maldun" (the decision log has E10 open); `implementation-log.md` still has the truncated `Approved by: maldun, 2026-11-2` before A-18 (known). Not stale: A-20, T-42, A-21, T-43 entries, `decisions-needed.md` E3 to E9, `prototype/status.md` row of slice 8 |
| F-8 | low (process) | goal scope | GL4 once, GL5 112 times (16 for the new A-20 requirements), requirements `Draft`, review batches of A-20 and A-21 not in `review-log.md`, `prototype-tests.yaml` lacks PRT-18 and PRT-19. Same family as F-8 of slices 8 and 9; not findings by the brief |

Severity: F-1 is the only finding where a model passes `translate` and fails the pilot; it needs a decision (error, or write the right name) before the acceptance of G-MVP.CORPUS. F-2 to F-5 are small reader checks or tests, all fit the style of A-20; F-6 to F-8 are housekeeping.

## Process notes

- Requirements of A-20 and A-21 are `Draft`; the owner approves them. I changed no Status line, requirement, test or code; the only commit is this report.
- Suggested order for the owner: decide F-1 (error or write the context name; test first), decide F-2 and F-3 together as one amendment "names are compared after lowering and imports count as names", add the three missing checks of F-5, then mark T-42 and T-43 in `plan.md`, refresh `handover.md` and `current-state.md`, and run `ruff format` on the three test files through an amendment.
- For Phase 7: whether the rule "an alias is no type name" and "a name must be defined above its use" feel natural to people who write models by hand; whether a late string deserves a warning when it is a deliberate comment.
