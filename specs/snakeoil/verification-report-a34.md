# Verification report: A-34 (hidden names in every body, comparison with place and value)

**Scope:** A-34 only: baseline `e1613be`, implementation `79eeb09`. Not the whole goal.
**Branch:** `goal/mvp`, checked at HEAD `c0d2f81` (`79eeb09` plus two documentation commits that touch no code).
**Date:** 2026-12-19   **Reviewer:** AI reviewer (Claude Sonnet 5.5), a fresh session that wrote none of the changes. The commits name the same model as implementer: a fresh context, not a different model.

## Verdict (proposal)
| Part | Proposal |
|---|---|
| H-1 to H-3 of `verification-report-a30-a32.md` | **Fixed.** Every reproduction of the old report is rejected or reported at HEAD and was not at the baseline. L-2 is gone. No regression found. |
| REQ-SWR-066 (writer rule) | **Verified with findings.** Holds for the bodies it names. Names that hide through inherited library members (H-1) and three bodies it does not name (H-2) still give exit 0. |
| REQ-REF-012 (comparison) | **Verified with findings.** Every planted difference of H-3 is found. Two kinds of difference are still called `equal` (M-1). |
| REQ-STR-043 (parent, "in a body") | **Not verified as worded.** It says any body; the package, a state machine and a derivation definition are not covered (H-2). maldun decides: widen the code, or narrow the text and the CHANGELOG line "in every body". |

Overall: **A-34 does what its amendment lists; it does not close the class "hidden names" (H-1, H-2) and the comparison is not complete (M-1).** I propose *verified with findings* for the amendment as written, with H-1 and H-2 as new work, not as a failure of A-34's own scope.

Proposed by: Claude Sonnet 5.5, 2026-12-19.

## H-1 to H-3 of the old report
Re-run on the baseline clone (`e1613be`) and on HEAD, same probes. Files: `/tmp/claude-1000/s/271222264139/scratchpad/v34/` (not durable).

| Old finding | Baseline | HEAD | Result |
|---|---|---|---|
| H-1 `lamp = satisfy(Stop, by="lamp")` | exit 0, other meaning | error naming `lamp` | **fixed** |
| H-1 `by="box.sub"` with member `box`; member named like the requirement; derivation named like its definition | exit 0, pilot rejects | one error each | **fixed** |
| H-2 `Real: attribute[int]` beside `attribute[float]` | exit 0, pilot rejects | error | **fixed** |
| H-2 inherited member (also two levels, second base) | exit 0, pilot rejects | error | **fixed** |
| H-2 `ISQ` beside `isq.TorqueValue`; `Integer`, `Boolean`, `String` likewise | exit 0, pilot rejects | error | **fixed** |
| H-2 `RoomPPort` beside port `p` (also nested) | exit 0, pilot rejects | error | **fixed** |
| H-2 other bodies: port definition `Integer`, attribute definition `Real`/`ISQ`, action parameter, module usage keyword `engine=`, `perform(a.B, mp=mp.m)` (also nested) | exit 0, pilot rejects | error | **fixed** |
| L-2 `float: attribute[int]` beside `attribute[float]` | error | no error | **gone** |
| H-3.1 documentation of one alias moved (corpus file) | `equal` | different | **fixed** |
| H-3.2 comment in an alias body moved (corpus file) | `equal` | different | **fixed** |
| H-3.3 targets of two unnamed `comment about` swapped | `equal` | different | **fixed** |
| H-3.4 ends exchanged between unnamed derivation connections | `equal` | different | **fixed** |
| H-3.5 action parameters swapped | `equal` | different | **fixed** |
| H-3.6 `"a b"` against `"a  b"`; paragraphs of a documentation text | `equal` | different | **fixed** |

Every change of a probe from accepted to rejected (26 of 76 probes, set 1) matches a requirement text. For each, I ran the pilot on the baseline output: 24 were rejected by the pilot, and the two it accepted (`lamp = satisfy(Stop, by="lamp")`, and `s = satisfy(Stop, by="lamp")` beside `lamp = satisfy(Go, by="box")`) change meaning (H-1 class). So **no false error** among them. The harmless probes (`float`, `int`, `bool`, `str`, `isq` lower case, `ISQ` or `Real` unused, a member beside a type it does not use, sibling bodies, an inherited member that is not used in the child) stay accepted. The 14 examples and 10 OMG ports give **byte-identical** output at baseline and HEAD.

## Findings

Model sources below start with the header of `tests/acceptance/writer/test_write_structure_a34.py` (`Stop`, `Go`, `Split`, `Lamp`, `Box`, `lamp`, `box`). Translate with `python -m snakeoil translate m.pyoil`.

### High

**H-1. A name that a library feature of the body already has: exit 0, the pilot accepts, another element is meant.**
```python
start = Lamp()

@usage
class Ctx(Part):
    s = satisfy(Stop, by="start")
```
Output `satisfy requirement s : Stop by start;`. Dumped with the pilot, `by` resolves to `Parts::Part::start`, not to the part usage `start`. Same for `done`, `self`, `that`, `timeSlices`, `snapshots`, `incomingTransfers`, `localClock`, `subparts` (9 of the 15 library feature names I tried; `items`, `parts`, `ports`, `ownedItems`, `things`, `involvedInTransfers` resolved to the package element). With an action usage `start = A()` and `perform(start.B, mp=q.m)` in a part, the pilot rejects the output (`Must reference an action`). Cause: the rule only knows members that the text declares and members inherited from model parts, not what a part, a usage context or an action inherits from the kernel library. This is the class of the A-29 and A-30 finding H-1 (silent change of meaning). It is also at the baseline, so not a regression; no requirement text names inherited library features, so it is a plan gap.

**H-2. REQ-STR-043 says "a body"; three bodies are not checked: exit 0, the pilot rejects.**
| Case | Pilot |
|---|---|
| Package level: `class Real(Part): ...` beside a member `attribute[float]`; also `class Integer`, `class ISQ` (beside `isq.TorqueValue`), `class ScalarValues` | "An attribute must be typed by attribute definitions"; "Couldn't resolve reference to Type 'ISQ::TorqueValue'" |
| State machine: `@transition(A, B) def Gx(g: Gx)` with `subject = Gx` (a transition named like the subject type) | "Couldn't resolve reference to Element 'k'"; "A usage must be typed by definitions" |
| Derivation definition: `class Split2(Derivation): Stop: Original[Stop]`; `Go: Original[Stop]` beside `b: Derived[Go]` | "An association end must have exactly one type" |

`hiding.py` builds scopes for part definitions, contexts, attribute definitions, port definitions, action definitions and usages only. REQ-SWR-066 lists the same bodies, so code and child text agree; the parent REQ-STR-043 ("a body") and the CHANGELOG line "an error in every body (A-34)" say more than is done. State machine states, entry actions and guards that I tried (a state named like an attribute, `Boolean`, an entry action named like a state) were accepted by the pilot; only the transition case above was rejected.

### Medium

**M-1. The comparison still calls `equal` for two kinds of models that differ** (both files accepted by the pilot; `python tools/model_compare.py a.sysml b.sysml`):
1. Unnamed elements that are the target of a connection or succession: `package P { action def D { action { doc /* 1 */ } then action { doc /* 2 */ } } }` against the same with the two documentation texts swapped. Cause: `Dump.name` names an unnamed target by owner and class (`D::<ActionUsage>`), with no position, so both successions point to the same string; the two actions themselves are sorted. Same family as old H-3.3, for successions and connections between unnamed elements.
2. The bounds of a multiplicity: `part y : X [1..2]` against `[2..1]`. The two literals are sorted, not numbered.

Not a difference by design (member order): enumeration literals `enum a; enum b;` against `b; a` compare equal; the ordinal is probably meaningful. Decide whether that is wanted (REQ-REF-012 says "the order of other members ... is no difference").

**M-2. Differences reported for the same meaning:** `[0..*]` against `[*]`, and `[1]` against `[1..1]`, give `DIFFERENT`. A translation that writes the other form fails the comparison although the meaning is the same. Numeric formatting (`1.0`/`1.00`, `1000.0`/`1e3`, `1`/`01`), wrapping and trailing white space of a text, a leading indent inside a paragraph are `equal`, as the requirement says. `" a  b "` against `"a b"` in a text, a tab, a no-break space, `é` against `e` plus a combining accent, a paragraph break are `DIFFERENT`, as they should be.

**M-3. Mutants that survive the new checks.**
`writer/hiding.py` and the changed part of `structure.py`: 59 mutants, 46 killed, 13 survive (2 of them cannot change behaviour: the guard against an inheritance cycle; 11 are listed):
- inheritance deeper than one level (recursion removed) and the text "(inherited from ...)" of the message;
- the names of a `perform` of an interface (removed: `connect(..., perform=...)`; the performs of nested parts catch the same case in the tests);
- a library type of an attribute or port definition member (`isq.X`; first segment of the name);
- the port owner and the label of nested parts, the name of a nested action as a member, a nested usage spelled as a member, the spelling of an action usage;
- the line number of the error (set to 0); a second hiding member in the same body (only the first would be reported).

`model_compare.py` and `Dump.java`: 26 mutants against TC-REF-012/013/017/018, then the survivors against the corpus and OMG reference checks as well. 12 killed, 14 survive:
- 7 only change how a difference is shown or are equivalent (the early `equal` shortcut, `elements()` drops one side, multiset to set, the owner path, the position in the path, the unnamed membership name): `differences` falls back to a text diff of the two dumps, so a difference is still found. They cannot hide a difference, but they are not tested (the report text is). The earlier weakenings M-4a, M-4b of the old report no longer matter for the decision "equal".
- 2 escape rules of values (backslash, newline) are untested: with the backslash escape removed, a string with a real newline and one with a backslash and `n` would compare equal;
- the layout rules of a comment body (the asterisk and the indent are removed, in `text`) are untested by any check: removing either rule passes all 10 reference and OMG checks and the four comparison checks; so does applying the body rules to string values too;
- the two clauses that skip references to the container and to contained elements (probably equivalent).
Killed: the paragraph rules and the trailing space (4 mutants), the directed parameters (3), the ends numbering, the sort, the moved-lines fallback (3).

**M-4. Independence.** The implementation is the staged trial of the session that wrote the checks: `staging/a34/trial/hiding.py` is byte-equal to `src/snakeoil/writer/hiding.py`, and the changed lines of `structure.py`, `Dump.java`, `model_compare.py` equal `trial.patch`. The checks were written next to the trial; M-3 and the cases of H-1 and H-2 show what that design did not look at (library features, other bodies, unnamed targets).

### Gate and records
- **G-1.** The A-34 entry in `implementation-log.md` and `amendment-a34-hidden-names-and-comparison.md` have empty `Decided by:` and `Date:`. The checks were installed in `e1613be` (committed under maldun's name; no named approval in the amendment) and the code was implemented on "continue from handover" although the handover said to ask again; the log says so. Nothing for me to fix; the signature is maldun's.
- **G-2.** `REQ-STR-043`, `REQ-SWR-066`, `REQ-REF-012` and `TR-A34-001`, `TR-A34-002` are `Draft`; `review-log.md` has no entry for them. As in the old report (G-2).
- **G-3.** No protected file changed: `git diff e1613be HEAD -- tests/acceptance tests/helpers tests/smoke tests/integration stages.yaml specs/snakeoil/test-requirements.md specs/snakeoil/decomposition.yaml` is empty. The files of `79eeb09` are `CHANGELOG.md`, `implementation-log.md`, `hiding.py`, `structure.py`, `Dump.java`, `model_compare.py`. `git diff` on `contracts/` is empty, and IF-002 did not change.

### Low
| # | Finding |
|---|---|
| L-1 | The message of an inherited member reads `member 'Lamp' (inherited from 'A' of part 'C' hides 'Lamp'...` and the source word of the problem is `Lamp' (inherited from 'A`: the text is built by closing the quote inside the name. The line is the one of the member in the general part, the file is the one of the model. Readable, not clean. |
| L-2 | `trace_check`: REQ-STR-043 still has no `req` marker (all new checks mark REQ-SWR-066; same as L-6 of the old report). 0 errors, 33 warnings (unchanged). |
| L-3 | `test_doc_check`: 14 errors, one more than before: `test_tc_swr_084...` in `test_write_structure_a34.py`:152 has 8 code lines without `# Given / # When / # Then`. |
| L-4 | `req_lint`: REQ-REF-012 has 41 words and REQ-STR-043 39 (limit 35); REQ-SWR-066 passes. |
| L-5 | `test-spec.md`: the heading "TC-SWR-081 – Satisfy and derivation members hide nothing" says the opposite of its Then ("one error each"). |
| L-6 | TC-SWR-083's "nested" case already passes at the baseline: it does not show the change. |
| L-7 | The claim "all 13 examples" is now 14 (`snake_game.pyoil`, A-33); all 14 translate with identical output. |

## The questions of the brief
| Question | Answer |
|---|---|
| 1. H-1 to H-3 fixed? | Yes, all reproductions (table above) |
| 2. Hidden names still, false errors | H-1 (library features), H-2 (package, state machine, derivation definition). No false error found; L-2 gone. 76 + 32 + 20 + 17 probes, set 1 compared on baseline and HEAD |
| 3. Comparison | M-1, M-2; the "paragraphs differ, wrapping does not" rule holds in every probe (wrap, indent inside a paragraph, trailing space equal; paragraph break, double space, tab, no-break space different) |
| 4. Mutation | M-3 |
| 5. Protected material | diff empty (G-3); implementation equals the staged trial (M-4) |
| 6. Regressions | all green (see below); examples and ports: identical output |
| 7. Requirement quality | the three texts match the code for the bodies they name; REQ-STR-043 says more than the code does (H-2); `req_lint` L-4; no contradiction with REQ-STR-041, 042 found |
| 8. Docs | CHANGELOG: two A-34 lines right, "every body" too wide (H-2). `implementation-log.md`: entry present, unsigned. `handover.md` is **stale**: its first section still says "A-34 baseline committed, fix not implemented", "14 fast checks fail on purpose", "Next step: implement A-34". `merge-request-g-mvp.md`, `release-notes-v0.1.0.md`, `deployment/current-state.md` stale as before (not touched by A-34) |

## Checks run
Own clone `/tmp/claude-1000/s/271222264139/scratchpad/v34/repo` (HEAD `c0d2f81`) with a copy of `third_party/`, the repository `.venv`, podman with `snakeoil-dev`; a second clone `base` at `e1613be`.

| Check | Result |
|---|---|
| ruff format, ruff check, mypy strict `src` `tools` | pass |
| unit 357, acceptance 715, integration 21 (fast, 1093) | pass (claim confirmed) |
| large: unit 1, acceptance 33, integration 13, smoke 18 | pass, no skips |
| `run_stages.py --stages stages.yaml --keep-going` (10 steps, stages 0, 1, 3) | all pass (accept-pilot 175 s, smoke 78 s); not a CI run, dirty tree: no evidence for `merge_gate` |
| the new fast checks on the baseline | 14 fail, 1 passes (TC-SWR-083 nested, L-6): the checks can fail |
| `trace_check` | 0 errors, 33 warnings |
| `model_sync --check` | 0 errors |
| `refactor_check --base e1613be` | no refactoring commit, no findings |
| `req_lint` (top-level and N-3.1 requirements, N-5) | L-4 |
| `test_doc_check` | 14 errors, L-3 |
| `decomp_check` | run with `--record decomposition.yaml --root .` it reports model errors (M1, M3) because I had no model option; **not comparable** to the earlier run, so not judged |
| 14 examples, 10 OMG ports: translate at baseline and HEAD | identical output, exit 0; pilot accepts them (accept-pilot passed) |
| Probes | set 1: 76 models (baseline and HEAD, translate, the pilot on every accepted output), set 2: 32, set 3 (library names): 20 and a dump of 15 outputs, set 5: 17 harmless names; comparison: 41 + 21 + 5 pairs |
| Mutants | M-3: 59 + 26 + 7 |

## What I could not check
- CI (none); the stage run is local. `gitleaks`, `bandit`, `vulture`, `semgrep`, `pyright`, `ty`, `pip-audit`, duplication not run (not installed; no dependency change in A-34).
- `decomp_check` in the old form (see above); `node_boundary_check` reported 0 errors, 0 warnings.
- Whether every kernel library feature name hides (H-1 lists the 15 I tried, not the whole library).
- Pilot-accepted outputs of the harmless probes were not checked for a changed meaning, only for rejection.
- The independence of the references (M-3 of the old report) was not re-read; nothing changed there.

## Notes for Phase 7
Do users name a usage `start`, `done`, `self` or a part after a transition? Do users write multiplicities as `[1]` and `[*]` in reference models, so that M-2 matters?

Probes, mutation scripts and outputs: `/tmp/claude-1000/s/271222264139/scratchpad/v34/` (`genprobes*.py`, `cmp.py`, `probes/`, `mut_hiding.py`, `mut_compare.py`, `out/`; not durable).

Proposed by: Claude Sonnet 5.5

- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-20
