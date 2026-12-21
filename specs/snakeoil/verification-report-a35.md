# Verification report: A-35 (fixes of the A-34 findings)

**Scope:** A-35 only: baseline `79eeb09` (A-34 implemented), implementation `cfad8e3`. Not the whole goal.
**Branch:** `goal/mvp`, checked at HEAD `d1c203e` (`cfad8e3` plus the documentation commit of the brief; no code differs).
**Date:** 2026-12-19   **Reviewer:** AI reviewer (Claude Sonnet 5.5), a fresh session that wrote none of the changes. The commits name the same model as implementer: a fresh context, not a different model.

## Verdict (proposal)
| Part | Proposal |
|---|---|
| H-1 of the A-34 report (library features) | **Partly fixed.** `satisfy` paths and `perform` usages are errors now, and the 90 names are exact for `satisfy` (see Q2). The same names still hide silently in a `ref` (H-1 below), and 19 of them are false errors for `perform` (M-3). |
| H-2 of the A-34 report (package, state machine, derivation definition) | **Partly fixed.** `Real`, `Integer`, `Boolean`, `String`, `ISQ` in the package, a transition named like its subject type, and a derivation end named like its requirement are errors. `ScalarValues`, which the A-34 report named, and some more package names still give exit 0 and a pilot rejection (H-2 below). |
| M-1, M-2 of the A-34 report (comparison) | **Partly fixed.** The cases of the report are fixed. Unnamed elements that differ only in their type, in the order of their parameters, or in a hash collision are still `equal` (M-1 below); unnamed targets with a different layout of the same text are `DIFFERENT` (M-2 below). |
| REQ-SWR-066, REQ-SWR-067, REQ-REF-012, REQ-STR-043 | **Verified with findings** (as worded, the code does what the texts say; the texts leave out the places of H-1 and H-2, and REQ-SWR-067 says the pilot treats `perform` like `satisfy`, which it does not). |

Overall: **A-35 does most of what its amendment lists and breaks nothing that I could find (all checks green, examples and ports byte-identical). It does not close the class "hidden names" and not the comparison; the set `library_features.py` is checked only against itself.** I propose *verified with findings*; H-1 and H-2 are new work, M-3 is a regression class (a harmless model of the baseline is an error now). maldun decides.

Proposed by: Claude Sonnet 5.5, 2026-12-19.

## The findings of the A-34 report
Re-run on `79eeb09` (clone `base`) and HEAD, same probes (`v34/hp*` 150 probes, sets 1 to 6 of that report), pilot on every accepted output.

| A-34 | Reproduction | `79eeb09` | HEAD | Result |
|---|---|---|---|---|
| H-1 | `start`, `done`, `self`, `that`, `timeSlices`, `snapshots`, `incomingTransfers`, `localClock`, `subparts` as `satisfy(..., by=name)` | exit 0, pilot accepts, other element | one error each | **fixed** |
| H-1 | action usage `start`/`done` and `perform(start.B, mp=q.m)` in a part | exit 0, pilot rejects | error | **fixed** |
| H-1 | other places of the same class: `ref`, `connect(..., perform=)`, binding path of a perform | | exit 0 (as at baseline) | **not fixed**, new H-1, H-2 below |
| H-2 | package `Real`, `Integer`, `ISQ` beside a use | exit 0, pilot rejects | error | **fixed** |
| H-2 | package `ScalarValues` | exit 0, pilot rejects | exit 0, pilot rejects | **not fixed** |
| H-2 | transition named like the subject type (`Gx`) | exit 0, pilot rejects | error | **fixed** |
| H-2 | derivation definition: end named like its requirement (3 probes) | exit 0, pilot rejects | error | **fixed** |
| M-1.1 | `action { doc /* 1 */ } then action { doc /* 2 */ }` against the swapped texts | `equal` | `DIFFERENT` | **fixed** for this case; M-1 below for others |
| M-1.2 | `[1..2]` against `[2..1]` | `equal` | `DIFFERENT` | **fixed** |
| M-2 | `[1]` against `[1..1]`, `[*]` against `[0..*]`, `[2]`/`[2..2]`, `[0]`/`[0..0]`, on parts, attributes, connection ends | `DIFFERENT` | `equal` | **fixed** (not inside an unnamed target: M-2 below; `[n]` against `[n..n]` stays `DIFFERENT`: L-6 below) |
| M-3 | mutants | 13 of 59 and 14 of 26 survived | see Q5: 23 of 93 (and 84 of 90 table names), 4 of 18 | **partly** |
| M-4 | independence | | not asked to fix | **not fixed on purpose** |
| L-1 | message of an inherited member | `Lamp' (inherited from 'A` | `member 'Lamp' (inherited from 'A') of part 'C' hides 'Lamp'`, source word `Lamp` | **fixed** (the line is still the one of the member in the general part) |
| L-2 | REQ-STR-043 without `req` marker | warning | no warning for it (32 warnings, was 33) | **fixed** |
| L-3 | `test_doc_check` TC-SWR-084 | 14 errors | 14 errors; **13** after `install-a35.sh` (dry run) | **fixed in the staged file, not installed** |
| L-4 | `req_lint` length of REQ-REF-012, REQ-STR-043 | 41, 39 words | no L1-LENGTH for REQ-STR-043, REQ-REF-012, REQ-SWR-066, REQ-SWR-067 (limit 35) | **fixed** |
| L-5 | heading of TC-SWR-081 | "hide nothing" | "may not hide" | **fixed** |
| L-6 | TC-SWR-083 nested case passes at baseline | | same | **not fixed on purpose** |
| L-7 | "13 examples" | 14 | log says "all examples translate"; 14 translate | **fixed** |
| G-1, G-2 | signatures, review log | | not changed | **not fixed on purpose** |

Every change of a probe from accepted to rejected (18 of 150 probes in sets 1 to 6; scratchpad `cmpout.py`) matches a requirement text: 11 are `satisfy` or `perform` with a library name (REQ-SWR-067; the pilot accepted the 9 `satisfy` ones with another meaning and rejected the 2 `perform` ones), 7 are package, transition and derivation-end cases (REQ-SWR-066; the pilot rejected all 7 baseline outputs). No harmless probe of set 1 to 6 or of my own (sets 7 to 10, 60 more) became an error, except the `perform` names of M-3.

## Findings

Reproductions: `/tmp/claude-1000/s/271222264139/scratchpad/v35/repro/*.pyoil` (also in the text below). Translate with `python -m snakeoil translate m.pyoil -o m.sysml`; "pilot" means the pinned pilot 2026-09.1 in `snakeoil-dev`.

### High

**H-1. `ref` of a usage named like a library feature: exit 0, the pilot accepts, another element is meant.** (`ref` is in the brief's list; REQ-SWR-067 names only a `satisfy` path and a `perform`.)
```python
from snakeoil import Part, ref, usage

class Lamp(Part): ...

start = Lamp()

@usage
class Ctx(Part):
    start = ref(start)
```
Output `ref :>> start;`. Dumped with the pilot: `Redefinition redefinedFeature->Parts::Part::start`, not the usage of the model. 72 of the 90 names do it in `ref` (probe `lf/big/refall.pyoil`, 711 candidate names, one context each; the 18 that do not are the 18 that `perform` also accepts, and `that` does here). Same at the baseline; not a regression, not in any requirement.

**H-2. The class of H-2 of the A-34 report is not closed: exit 0, the pilot rejects.** Each is one file in `repro/` (a one-name probe; more names in `lf/` and `hp7/` to `hp10/`):
| Case | Repro | Pilot |
|---|---|---|
| package definition `ScalarValues` beside any scalar type (named in the A-34 report, not fixed) | `scalar.pyoil` | `Couldn't resolve reference to Type 'Integer'` (all 5 definition kinds, probes `hp7/*_ScalarValues`) |
| package definition `RequirementDerivation`, or `derivation`, `original`, `derive` (lower case), beside a derivation | `derivpkg.pyoil` | rejected |
| an alias named like a library type (`Real = Lamp`, also `Integer`, `Boolean`, `String`, `ISQ`, `ScalarValues`) beside its use | `alias.pyoil` | rejected |
| a definition `ISQ` beside `Torque = isq.TorqueValue` or `public_import(TorqueValue)` | `isqalias.pyoil` | `Couldn't resolve reference to Element 'ISQ::TorqueValue'` |
| `connect(X.p, Y.p, perform=start.f)`: the action usage of an interface named like a library feature | `iface.pyoil` | rejected for 71 of the 90 names (`lf/big/ico`, 711 files); the rule `captured` is not applied to `Interface.perform` |
| a port member named like a library feature, bound in a perform: `perform(a.B, mp=start.m)` | `binding.pyoil` | rejected for `done self start subactions that this timeSlices` (probe `portname_*`) |
| a definition class with a lower case library name used as a type: `class start(Part)` and `x: start`, also as attribute type, port definition, requirement type | `typed.pyoil` | rejected for `done self shape start subparts this timeSlices` (more for requirement types) |
| the subject of a requirement named like a library feature: `def constraint(self: Th)` | probes `reqparam_*`, `reqsubj_*` | rejected for `result self that this timeSlices` and, as a subject type, `actors constraints result self this timeSlices` |
The translator writes these without a problem. They are all "a name used where a member the writer does not look at hides it". Whether these are in the scope of A-35 is maldun's decision: REQ-SWR-066 and 067 do not name them, REQ-STR-043 says "a body".

### Medium

**M-1. The comparison says `equal` for models that differ** (`python tools/model_compare.py a.sysml b.sysml`, `cmp35.py` in the scratchpad; all files accepted by the pilot):
1. `action def D { action : A; then action : B; }` against `action : B; then action : A;`: `equal`. The signature of an unnamed element leaves out references (the typing), so both actions are named alike and the two successions look alike.
2. Unnamed actions with parameters in a different order (`in a; in b` against `in b; in a`, swapped between the two actions of a succession): `equal`. The signature sorts the contents and does not number parameters or ends.
3. Hash collision: `doc /* Aa */` against `doc /* BB */` on the two actions, swapped: `equal`. The name is `Integer.toHexString(String.hashCode())`, 32 bit and the weak Java string hash (`"Aa"` and `"BB"` collide, and so do all swaps of such pairs).
4. A chain of four or more unnamed actions with repeated content: `1 then 2 then 1 then 3 then 1` against `1 then 3 then 1 then 2 then 1`: `equal` (the same multiset of pairs of names). Contrived, but it shows the names are not a faithful key.
Order independence of the signature (sorted contents) is wanted for members; it is the cause of 1, 2 and 4.

**M-2. The comparison says `DIFFERENT` for the same meaning, inside an unnamed target** (the signature uses the raw values, the dump uses the normalised ones): the two actions of `action { doc /* one two three */ } then action {...}` with the first text wrapped on three lines, with an asterisk layout, or with trailing blanks; `[1]` against `[1..1]` and `[*]` against `[0..*]` in a part inside the first action. All `DIFFERENT` (probes `sig_*` in `pairs2.py`). Numbers (`1.0`/`1.00`, `1000.0`/`1e3`) and member order are `equal`. TC-REF-020 tests these forms only outside unnamed targets.

**M-3. 19 of the 90 names are false errors for `perform`** (a harmless model of the baseline is an error now): `actors assumptions concerns constraints enclosedPerformances endShot innerSpaceOccurrences involvedObjects longerOccurrence performers result shorterOccurrence spaceBoundary stakeholders startShot subperformances subrequirements that thisPerformance`.
```python
result = A()        # action usage; a part Car with q: MP
perform(result.B, mp=q.m)
```
Baseline: exit 0, the pilot accepts, the dump chains `A::b` and the package usage `result`. HEAD: `error: 'result' is used in part 'Car', where it means the feature 'result' that every part inherits from the library` (`repro/result.pyoil`). For `satisfy` all 90 names hide (exact, below); for `perform` only 71 do (`lf/big/pfo`: 640 of 711 names accepted, the 71 rejected are all in the table; the 19 accepted ones resolve to the package usage in the dump). REQ-SWR-067 and the code use one set for both. `result` and `constraints` are plausible usage names; the message tells the user a thing that is not true.

**M-4. The check of the table is the table.** `test_a_satisfy_path_may_not_start_with_a_feature_of_the_library` is parametrised with `LIBRARY_FEATURES`: removing a name from the set cannot fail it. 84 of 90 "remove one name" mutants survive all 1129 fast checks (the 6 killed are names that other checks use). Together with M-3 and H-1, a name that is wrong in the table or missing from it is found by nothing in the repository; TR-A35-001 (staged) says the check uses names of the table and names the pilot resolves to the package, but the only names of the second group are `parts items ports things lamps`, and none of the 19 of M-3.

### Low
| # | Finding |
|---|---|
| L-1 | REQ-SWR-067 has parent REQ-STR-043, whose text says "a name declared in a body"; a feature a part inherits from the library is not declared in the body. The parent does not cover the child. |
| L-2 | The text of REQ-SWR-066 says "its body or below it" without defining a body; the list of bodies is in the Rationale only. REQ-SWR-067 says "a library feature that a part inherits"; the pinned pilot release is in the Rationale, not in the text, and the table is checked nowhere against another release. |
| L-3 | Dead or untested rules of `hiding.py` (mutants that survive, Q5): states and entry/exit actions as members of a state machine (a name of a state is lower camel case, the subject type upper case: the existing error "would have the same name as the part" fires first, so I found no case where they are the only error); the package list for port definitions, action definitions, state machines, requirement definitions and derivation definitions (the rule works for them, `hp7/*`, no check shows it); the unit base type of a unit type; diamond inheritance; the first segment of a `satisfy` path (a library name in the last segment is no error, no check); nested parts for the library rule; the label and generated port of nested parts (A-34 M-3 list; four of its eleven survivors remain: port owner, label of nested parts, the spelling of a nested usage and of an action usage). |
| L-4 | `Dump.java`: expression bounds `[1..n]` against `[n..1]` are told apart only by the numbering of the bounds, and no check shows it (mutant "bounds numbering removed" survives); a consistent swap of lower and upper, "signature contents not sorted", and removing only the source or only the target of a connector survive too (the last two probably cannot hide a difference, the sorting is a wanted property that nothing tests). |
| L-5 | Tool call limits: `model_compare.py` fails the whole batch if one file does not parse (`[1+1]` is not parsed by the pilot parser used for the dump) and then compares one by one; 30 pairs took four minutes. Not a defect of the requirement. |
| L-6 | `[n]` against `[n..n]` (expression bound) is `DIFFERENT`; the literal forms are the same. Probably irrelevant for the translator, which writes literals. |
| L-7 | The staged script `install-a35.sh` leaves `model_sync --check` with drift (the mirror of `test-requirements.md` is regenerated); the handover says to run `model_sync.py --write` after the install, and that is right. |
| L-8 | The log says "90 names ... not proved complete". For `satisfy` I confirmed it: of 711 names in the kernel and systems library (every `feature`, `ref`, `part`, `item`, ... name in the files of the pilot), exactly the 90 names of the table hide, none is missing, none is wrong. It is "complete" for that statement, not for the others (H-1, M-3). |

## The questions of the brief
| Question | Answer |
|---|---|
| 1. Findings fixed? | Table above: H-1, H-2, M-1, M-2, L-1, L-2, L-4, L-5, L-7 fixed or partly; L-3 only in the staged file; M-3 partly. |
| 2. Library features | `satisfy` path (a context, `Ctx(Part)`): **exact**, 90 names hide, 621 other names do not. `perform`: 71 hide, 19 are false errors (M-3). `ref`: 72 hide, **missed** (H-1). Interface `perform=`: 71 hide, **missed** (H-2). Binding path of a perform: 7 of the names reject, **missed** (H-2). `connect` ends and the members of state machines are owned, nothing hides (dumps of `nestedpart_*`, `state_*`). `exhibit`, `assert`, `send`, `accept`, `bind` and `then` with a user name cannot be written by the translator (the keywords are only in the writer's reserved word list, `then` appears in `entry; then idle;` with an owned state). Requirement and constraint bodies: H-2 (subject names). Other library types: names of the Action, State, Port, Connection and Interface chain (`subactions`, `entryAction`, `source`, `target`, `thisParticipant`, ...) were in the 711 names; for `satisfy` and `ref` none hides in a part (not features of a part), so they are rightly not in the table; in a perform binding `subactions` does (H-2). |
| 3. Hidden names | Compared 150 + 72 + 32 + 16 + 41 probes on `79eeb09` and HEAD; the pilot on every accepted output. Changes accepted to rejected: 18 in sets 1 to 6, 25 in set 7 and 20 in set 10 (the package, `Real`, `Integer`, `Boolean`, `String`, `ISQ` against five definition kinds, attribute, port, requirement, action, state machine), each matches REQ-SWR-066 or 067. Still exit 0 and hides: H-1, H-2, M-3 for the false ones. Harmless names that became errors: M-3 only. The inherited message: right (`member 'ISQ' (inherited from 'Base') of part 'Car' hides 'ISQ', which is used inside it`); a name inherited through a chain, a second base and a nested part are errors; `inh_ctl_unused` and the other harmless inherited names stay accepted. Derivation uses (`end a ::> a`) resolve to the context member in the dump, so no hiding. Entry actions named like transitions or states are accepted by the pilot and resolve right. |
| 4. Comparison | M-1, M-2, L-4, L-6. `MultiplicityRange`: `[1]`=`[1..1]`, `[*]`=`[0..*]`, `[0]`=`[0..0]`, `[2]`=`[2..2]` equal; `[1..2]`/`[2..1]`, `[0..1]`/`[1]`, `[0]`/`[*]`, `[1..*]`/`[*]`, `ordered`, `nonunique` different; `[1..n]`/`[n..1]`, `[1..n]`/`[1..m]` different. Connector source and target: `connect x to y` against `y to x`, flow direction, `first a then b` against `first b then a`, unnamed connects, `bind`, state transitions: all different; same elements in another member order: equal. |
| 5. Mutation | below |
| 6. Protected material | `git diff 79eeb09 HEAD -- tests/acceptance tests/helpers tests/smoke tests/integration stages.yaml specs/snakeoil/test-requirements.md specs/snakeoil/decomposition.yaml` is **empty** (0 bytes). `staging/a35/` is not installed (dry run in a copy only). |
| 7. Regressions | All green (below). The output of the 14 examples and of the 10 OMG ports is **byte-identical** at `79eeb09` and HEAD; the pilot accepts all 24. |
| 8. Requirement quality | REQ-SWR-066 says one thing and matches the code for the bodies it lists; REQ-SWR-067 says one thing and matches the code, but its rationale says the pilot resolves `parts` and `items` to the package and implies the same for `perform` and `satisfy` (M-3); L-1, L-2. `trace_check`: 4 errors, the four TCs (TC-SWR-086, 087, TC-REF-019, 020), 32 warnings; `req_lint`: no length warning for the four requirements; `model_sync --check` 0 errors; `test_doc_check` 14 errors (the same as at A-34; 13 after the install). |
| 9. Docs | CHANGELOG: the new lines are right for what they name; "in every body" went out, and "A usage named like a feature ... is an error where a satisfy path or a perform starts with it" is true for the code and not for `ref` and an interface (H-1, H-2) and too wide for 19 names of `perform` (M-3). `implementation-log.md`: the entry exists, unsigned; its claims "1129 fast pass", "36 new cases", "all 10 stages pass", "all examples and ports translate" are confirmed; "90 library names complete" is confirmed for `satisfy` only. `handover.md`: the first section is current (A-35 not verified, four trace errors, the install, the signatures); the section "Earlier start (2026-12-16 ...)" is kept below and says "14 fast checks fail on purpose", stale but marked superseded. `merge-request-g-mvp.md`, `release-notes-v0.1.0.md`, `deployment/current-state.md` stale as before. Staging: `install-a35.sh` is **idempotent** (dry run in a clone: run twice, `git diff` identical; second run prints "TR-A35 is already in", then copies the same file); result: `trace_check` 0 errors, `test_doc_check` 13 errors, `test_write_structure_a34.py` 15 passed. |

### Mutation (Q5)
Scratch copies of the clone; each mutant runs the fast suites (`tests/unit`, `tests/acceptance`, `tests/integration`, 1129 checks) or, for `Dump.java`, the large comparison checks (`test_model_compare.py`, `test_model_compare_a34.py`, `test_model_compare_a34_findings.py`) with the real pilot. Scripts `mut_hiding.py`, `mut_dump.py`, output `mut_hiding.out`, `mut_dump.out` in the scratchpad.

- `hiding.py` and the changed part of `structure.py` (`library_name`, the spelling): 94 mutants, 1 not applied (the pattern occurs twice), **93 applied, 70 killed, 23 survive** (A-34: 13 of 59). Equivalent or nearly: `package used shared set copy`, `inherited seen not used` (cycle guard; diamonds are untested), `captured entry written->name` (message only). The others are listed in L-3: ids 12, 15, 17, 18, 23, 39, 40, 50, 57, 61, 65 to 69, 72, 73, 75, 76, 86 of the script.
- `library_features.py`: 90 "remove one name" mutants, **84 survive** (6 killed); "add `parts`", "add `items`", "add `lamp`": killed. See M-4.
- `Dump.java` (the lines of A-35: signature, `bound`, `range`, bounds numbering, connector source and target): 18 mutants, **14 killed, 4 survive** (A-34: 14 of 26 for the whole comparison; I did not repeat those, `model_compare.py` did not change in A-35). Survivors: signature contents not sorted, lower and upper swapped (equivalent), connector source only removed, connector target only removed (nearly equivalent), bounds numbering removed (a real gap: `[1..n]` against `[n..1]`).
- Not repeated: the A-34 survivors in `Dump.java` that the report listed (backslash and newline escape of values, layout rules); the implementation log says that the first two are untested on purpose.

## Checks run
Own clones under `/tmp/claude-1000/s/271222264139/scratchpad/v35/` (`repo` at `d1c203e` with a copy of `third_party/`, `base` at `79eeb09`, `dry` for the install script), the repository `.venv` (linked into `repo` for the stages), podman with `snakeoil-dev`.

| Check | Result |
|---|---|
| ruff format, ruff check, mypy strict `src` `tools` | pass (225 files formatted, all checks passed, 41 source files) |
| fast: unit 393, acceptance 715, integration 21 = 1129 | pass (claim confirmed; 36 new cases in `test_hidden_names_a34_findings.py`, 2 large in `test_model_compare_a34_findings.py`) |
| large: unit 3 (1 older, 2 new), acceptance 33, integration 13, smoke 18 | pass |
| `run_stages.py --stages stages.yaml --keep-going` (10 steps; stages 0, 1, 3) | all pass (accept-pilot 190 s, integrate-pilot 66 s, smoke 92 s, unit-pilot 49 s); not a CI run, tree dirty (`.venv` link, `third_party/`): no evidence for `merge_gate` |
| protected diff `79eeb09..HEAD` | empty |
| `trace_check` | 4 errors (the four TCs), 32 warnings; after the dry-run install: 0 errors |
| `model_sync --check` | 0 errors at HEAD |
| `req_lint` (top-level requirements, N-3.1) | no error; no length warning for REQ-STR-043, 066, 067, REQ-REF-012 |
| `test_doc_check` | 14 errors (older ones), 13 after the install |
| `refactor_check --base 79eeb09` | no refactoring commit, no findings |
| 14 examples, 10 OMG ports | identical output at `79eeb09` and HEAD, the pilot accepts all |
| Probes | `v34/hp` to `hp6` (150) and my own: `hp7` (72), `hp8` (32), `hp9` (16), `hp10`/`hp11` (45), `lf/p1` (342, 19 names, 18 families), `lf/big` (711 names for `satisfy`, `perform`, `ref`, interface `perform`), comparison pairs `pairs1` (32), `pairs2` (10), `pairs3` (3) |
| Mutants | 94 + 93 + 18, above |

## What I could not check
- CI (none); the stage run is local. `gitleaks`, `bandit`, `vulture`, `semgrep`, `pyright`, `ty`, `pip-audit`, duplication: not run (no dependency change in A-35; I did not check whether the tools are installed).
- `sysml_check.py --spec-dir specs/snakeoil`: stopped by my 110 s limit, not run to the end; `decomp_check` and `node_boundary_check`: not run (no change of structure in A-35, only the new REQ-SWR-067 node in `architecture.sysml`, and `model_sync --check` is clean).
- The 711 names are the names that my pattern finds in the library files (kernel and systems libraries, not the domain libraries' own types); a feature that the pattern does not match is not in the set. Names resolved by the pilot as features of other chains (state, port, connection) were checked for `satisfy`/`ref`/`perform` in a part only.
- Pilot-accepted outputs of the harmless probes were checked for rejection, and for the library names and `ref`/`perform` also for the resolved element; the other accepted probes (sets 1 to 10) not for a changed meaning.
- The independence of the checks (A-34 M-4) was not re-assessed; the unit checks of A-35 are written by the implementer next to the code (the table check is the example, M-4).
- A hash collision in a real model (M-1.3) needs a planned collision; I did not look for one in the corpus.

## Notes for Phase 7
Do users name an action usage `result`, `constraints`, `actors` (M-3), or write `ref` to a usage called `start` or `done` (H-1)? Do users write definitions in lower case, so that a class called `start` or `done` is likely (H-2)?

Probes, mutation scripts and outputs: `/tmp/claude-1000/s/271222264139/scratchpad/v35/` (`lf/gen.py`, `lf/big.py`, `gen7.py`, `gen8.py`, `cmp35.py`, `pairs1.py` to `pairs3.py`, `mut_hiding.py`, `mut_dump.py`, `repro/`, outputs; not durable).

Proposed by: Claude Sonnet 5.5

- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-20
