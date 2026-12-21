# Verification report: A-30, A-31, A-32 and the licence change

**Scope:** A-32 (`3c24516` baseline, `ab43010`), A-30 (`7d8d30c`, `054566a`), A-31 (`bdd7fd0`, `a0edca3`), licence (`33b9f48`). Not the whole goal.
**Branch:** `goal/mvp` @ `a0edca3`
**Date:** 2026-12-16   **Reviewer:** AI reviewer (Claude Sonnet 5.5), a session that wrote none of the changes. The commits name the same model as implementer: a fresh context, not a different model.

## Verdict (proposal)
| Change | Proposal |
|---|---|
| A-32 | **Not verified.** One silent change of meaning remains (H-1) and several hidden names still give output the pilot rejects with exit 0 (H-2). |
| A-30 | **Verified with findings.** No element lost, doubled or misplaced, apart from several statements on one line (L-1). The record is open (G-1). |
| A-31 | **Not verified.** The comparison reports "equal" for models that differ in an annotation target, a connection end, a parameter order or a string value (H-3). The ten translations may still be right; the check cannot show it for these kinds. |
| Licence | **Verified with findings** (low). |

Proposed by: Claude Sonnet 5.5, 2026-12-16.

## Findings

Model sources below start with `from snakeoil import ...`. `Stop` is `class Stop(Requirement): ...`, `Lamp` is `class Lamp(Part): ...`.
Translate with `python -m snakeoil translate m.pyoil`.

### High

**H-1 (A-32). A `satisfy` member can capture its own `by` path: exit 0, pilot accepts, other meaning.**
```python
lamp = Lamp()
@usage
class Ctx(Part):
    lamp = satisfy(Stop, by="lamp")
```
Output: `satisfy requirement lamp : Stop by lamp;`. The dumped model resolves `by` to `Ctx::lamp`, the requirement usage itself, not the part `lamp`. This is the class of the A-29 finding H-1. REQ-STR-043 and REQ-SWR-066 require an error. Cause: `_Collisions.hidden` (`src/snakeoil/writer/structure.py`) does not treat `SatisfyDecl` (nor a named `DerivationUse`) as a member that can hide. With `by="box.sub"`, or a satisfy or derivation member named like a requirement definition used beside it, the pilot rejects the output, also with exit 0.

**H-2 (A-32). Names that still hide: exit 0, pilot rejects the output.**
| Case (in a part definition unless said) | Pilot |
|---|---|
| `Real: attribute[int]` beside `speed: attribute[float]` (the check looks for `float`, the text says `Real`) | "An attribute must be typed by attribute definitions" |
| `class Base(Part): Engine: attribute[int]`, `class Car(Base): e: Engine` (inherited member) | "must be typed by occurrence definitions" |
| `ISQ: Wheel` beside `t: attribute[isq.TorqueValue]` | "Couldn't resolve reference to Type 'ISQ::TorqueValue'" |
| `CarPPort: attribute[int]` beside `p: Port[In, int]` in `Car` (generated port definition; also nested) | "A port must be typed by port definitions" |

Each control without the offending name is accepted. REQ-STR-043 (a member of a part definition) covers all four.

Same effect in bodies that REQ-STR-043 does not name, all exit 0 and rejected (a plan gap, partly older than A-32): a port definition feature named like its type or `Integer`; an attribute definition member `Real`; an action parameter or nested action named like a type; a module usage keyword `engine=Wheel()` beside `e=engine()`; an action parameter named like the port it is bound to (`perform(a.B, mp=mp.m)`).

**H-3 (A-31). The comparison overlooks real differences.** `python tools/model_compare.py a.sysml b.sysml` prints `equal` for each of these (both files accepted by the pilot):
1. The documentation of one alias moved to another alias (`tests/helpers/references/corpus_documentation.sysml`: move the `doc` from `alias Car` to `alias Torque`).
2. The same for a comment in an alias body (`corpus_comments.sysml`).
3. The targets of two unnamed `comment about X` / `comment about Y` swapped.
4. The end `d2 ::> ...` exchanged between two unnamed derivation connections: `{d1 ::> s2; d2 ::> s3}` and `{d1 ::> s3; d2 ::> s2}` against `{d1 ::> s2; d2 ::> s2}` and `{d1 ::> s3; d2 ::> s3}`.
5. `action one { out x : Msg; out y : Msg; }` with the two parameters swapped.
6. A string value `"a b"` against `"a  b"`; also double spaces or lost paragraph breaks in documentation.

Cause: elements without a declared name share one owner path, so their contents are pooled (1 to 4; an alias membership has no `declaredName`, and `_short` gives it an empty path); `ParameterMembership` numbering does not reach action parameters (5); `Dump.text` collapses white space in every attribute (6). REQ-REF-012 names documentation text and connection ends; the proposal and the tool's docstring say parameter order counts. 1 to 3 concern forms that the corpus and the OMG comment and documentation examples use, so REQ-REF-011 and 013 do not check them.

### Medium

**M-1 (A-32, A-31). Behaviour no check sees** (mutants surviving `tests/unit`, `tests/acceptance`, `tests/integration`):
- `names_used` returning nothing for member **types**: hiding a type is then never reported, and all checks pass.
- also nothing for a derivation definition, or for the `perform` of an interface.
- `Interface`, `PortUsage`, `PortDecl`, `AttributeDef` removed from the members that can hide (four mutants).
- A-30: an action usage merged into any preceding block, or into its definition across other elements (REQ-SWR-025/065, two mutants); the line of a usage context ignored (context order unchecked).

**M-2 (A-31). Coverage of the references.** No reference and no OMG pair holds a state machine, a requirement with constraint or subject, a signature port or a unit type (`snake`, `thermostat`, `thermostat_structure` have no reference). REQ-REF-011 is worded for corpus and lamp examples only, so this is a limit, not a breach.

**M-3 (A-31). Independence is partial.** `rules.md`, written by the implementer, states the SysML form of: the `ScalarValues` import in every file, nested classes as untyped part usages, the usage context as an untyped part, `ref :>>`, `satisfy requirement`, the derivation connection and its ends, `succession flow`, binding directions. For these the references confirm the guide. I read the references against the models and found no wrong form. The committed references and `notes.md` are byte-equal to the files left in the author's scratch folder; I could not check that the author saw nothing else. Same model family.

**M-4 (A-31). Two weakenings of the comparison pass all checks.** (a) Elements that only the translation has are not reported (`other - one` dropped): no planted change only adds. (b) A multiset replaced by a set: no planted change duplicates an element, though REQ-REF-012 names the number of elements. The unchanged tool reports both.

### Gate and records
- **G-1.** A-30 changes four **Approved** requirements' behaviour (REQ-SWR-021, 028, 031, 034); their texts still demand grouping by kind, so code and checks (TC-SWR-022, 030, 038 now expect the opposite) contradict approved requirements. The proposed texts are in the signed amendment, not applied. maldun.
- **G-2.** The requirements of A-30, A-31, A-32 (REQ-STR-042/043, REQ-SWR-065/066, REQ-REF-011 to 013, the changed ones) and TR-A30/31/32 are `Draft`; `review-log.md` has no entry for them. The amendment A-31 is signed in `amendment-a31-model-equality.md` before the requirements were prepared (said there), and its entry in `implementation-log.md` has empty `Decided by:` and `Date:`.
- **G-3.** `contracts/IF-002-structure-model.md` (v10, binding order) changed in the implementation commit `054566a`; the text of A-30 does not list it (it names only IF-008, unchanged). Confirm.
- **G-4.** `decomp_check.py` reports REQ-SWR-065 and 066 (and the older 063, 064) without a parent one level up (N-3 has no requirement for REQ-STR-041 to 043).

### Low
| # | Finding |
|---|---|
| L-1 | A-30: statements on one line come out grouped by kind, not in statement order. `c = comment("c"); Zed = Ol; u = Ol()` gives usage, alias, comment (REQ-STR-042). |
| L-2 | A-32: a harmless name is an error: `float: attribute[int]` beside `speed: attribute[float]` ("hides 'float'", the text says `Real`). |
| L-3 | A-31: rewrite rules that insert `private import ScalarValues::*;` are labelled D-4 (comment, documentation, generalization, subsetting, redefinition); it is D-16. The rules themselves I found justified, none too generous. |
| L-4 | A-31: the amendment says the OMG comparison is skipped without the originals; the stage `accept-pilot` runs through `no_skips.py`, so there a skip fails the stage (as for TC-REF-010). |
| L-5 | Licence: `specs/snakeoil/high-level-spec.md` section 5 still says the repository holds `COPYING` (GPL v3) and `COPYING.LESSER`; the same line is in `specification.sysml`. |
| L-6 | `test_doc_check.py`: new errors in `test_write_structure_a32.py` (TC-SWR-079) and two in `test_source_order.py`. `trace_check`: REQ-STR-043 has no `req` marker. |

## The questions of the brief
| Question | Answer |
|---|---|
| 1. Requirements met, pilot accepts, same meaning, dropped with exit 0? | A-30: yes, apart from L-1. A-32: no (H-1, H-2). A-31: REQ-REF-011/013 pass as run, REQ-REF-012 does not hold (H-3) |
| 2. Can checks fail; protected files | Most can; gaps in M-1 and M-4. Protected files: the six patched test files equal `patch_a30_checks.py` applied to the parent; staged new checks, references, rules and the golden file equal the installed ones; no protected test or helper changed after its baseline apart from later baselines. `contracts/`: G-3 |
| 3. A-30 loss, duplication, moves | None: the 13 examples and 10 OMG ports give the same lines as the writer of `7d8d30c`; 200 random models mixing all element kinds give the same lines and the order of their chunks; order inside actions, performs, states is kept |
| 4. A-32 | H-1, H-2, L-2 |
| 5. A-31 | H-3, M-2, M-3, L-3 |
| 6. Licence | `LICENSE` is byte-equal to `https://www.mozilla.org/media/MPL/2.0/index.txt` (sha256 `3f3d9e00...`). `pyproject.toml`, README, TLS, DEP-9, HR-003 name MPL-2.0. `COPYING*` are gone. One stale statement (L-5); historical mentions remain, as planned |

## Checks run
Own clone in the session scratchpad with a copy of `third_party/`, the repository `.venv`, `PYTHONPATH` on the clone.

| Check | Result |
|---|---|
| format, lint, mypy | pass |
| unit 356, acceptance 699, integration 21 | pass |
| large: unit 1, integration 13, acceptance 30, smoke 18 (real pilot, no skips) | pass |
| `trace_check` | 0 errors, 33 warnings |
| `model_sync --check` | 0 errors |
| `sysml_check` (pilot parser) | 0 errors |
| `refactor_check` | no errors |
| `decomp_check` | errors G-4 |
| `node_boundary_check` | 0 errors |
| `test_doc_check` | 13 errors, see L-6 |
| Mutants A-32 / A-30 | 16 / 22; survivors in M-1 |

| Mutants of A-31 (`model_compare.py`, `Dump.java`) | 8; 6 killed by TC-REF-012, 2 survive (M-4) |

## What I could not check
- CI (there is none); the stage ladder was run command by command, not through `run_stages.py`: no evidence for the merge gate.
- `gitleaks`, `bandit`, `vulture`, `semgrep` are not installed; `pip-audit`, `pyright`, `ty`, duplication not run. No dependency change in scope.
- What the reference author actually read (TR-A31-001, inspection).
- Legal questions of the licence change (sole ownership, no other copy): maldun's statements, taken as given.
- Whether the signatures in the documents were written by maldun.

## Notes for Phase 7
Do users name a `satisfy` member after the part it concerns (H-1)? Do they give members the capitalised names of types?

Probes and mutants: `/tmp/claude-1000/s/138105119158/scratchpad/v30/` (not durable).

- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-20
