# Verification report: amendments A-24 and A-25 with tasks T-50 and T-51 (constructs dropped without a message)

**Verdict proposal: Verified with findings.** G-1 of the second G-MVP verification is fixed for all six cases (a) to (f) and for most of what I derived from the Python grammar. No shipped example, no OMG port and no probe model of a valid form fails now that translated at `8a980e1`, and the output of all 13 examples and all 10 ports is byte-identical to `8a980e1`. Protected material equals the staged copies and the only changes of earlier checks are the two intended ones. No blocker. Two medium findings: G-2 is fixed only where `third_party/` and a container engine exist (on any other machine stage 3 is green with all 18 large acceptance checks skipped), and G-1 is not closed: extra arguments of `@requirement(...)` and assignments to non-name targets inside a part class still vanish without a message. Seven low findings (more silent drops of the same family, one double error, a requirement text the messages do not meet, mutation survivors, requirement wording, stale documents, approval records). The verdict itself is for people (maldun). I changed no code, test, requirement or Status line.

- Reviewer: AI reviewer (Claude Sonnet 5.5), fresh session without the implementation chat, 2026-12-06. Owner: maldun.
- Verified commit: `1fd625a` on `goal/mvp` (HEAD at the start; it follows `d2fa2dd` and changes no code or check). Range of the amendments: `8a980e1..HEAD` (`2333d7c` A-24, `aafaad9` T-50, `b36aac9` A-25, `5bd67dc` T-51). Nothing is pushed, there is no CI: every result below is a local run, not merge-gate evidence.
- Environment: scratch git worktree of `1fd625a` (`wt`) with the repository's `.venv` and `third_party/` linked, Python 3.12, rootless container engine present (real pilot, `jupyter-sysml-kernel-0.63.0`). A second worktree of `8a980e1` (`old`) for the same-probe comparison. Scratch folder: `/tmp/claude-1000/s/757339349888/scratchpad/` with `p/` (probe models `p1.py` to `p7.py`, runner `run.py`, `run4.py` for the mark matrix, outputs under `p/out/{wt,old}`, results `r2.txt` to `r6.txt`, `r4.json`), `mutate.py` with `mut.txt` and the mutation copy `mut/`, `bare/` (copy without `third_party/`), `ex/` (translations of the examples and ports of both versions), `stages-log.jsonl`, `stages-out.txt`.

## G-1 and G-2, re-checked

| Case | Result | Evidence |
|---|---|---|
| Reproduction of the G-MVP report (nested state `Dim` plus a machine method without `@transition`) | **fixed** | exit 1, two errors with line: "the state 'On' holds the class 'Dim'" and "the method 'sw' is not read: it has no @transition"; at `8a980e1` exit 0, no message (`p1.py` repro) |
| (a) state nested in a state | **fixed** | one error at the class |
| (b) machine method without or with a misspelled `@transition` | **fixed** | one error each (`@transiton`, `@staticmethod` only, plain async, `@property`) |
| (c) state method without or with a misspelled `@on_entry` / `@on_exit` | **fixed** | one error each |
| (d) other member of a state or machine (`foo = 3`, `inital = True`, annotations, `if`, `for`, `try`, `with`, `match`, `import`, call, `del`, `assert`, tuple and attribute targets, `while`, lambda members) | **fixed** | one error each; `inital = True` gives a second, independent error (no initial state), as before |
| (e) requirement class: second constraint as method or `constraint2 = ...`, other method or assignment, nested class, every compound statement | **fixed** | one error each; late string is a warning (REQ-RQR-033) |
| (f) unknown decorator or class keyword on part, action, machine, state, unit type, attribute and port definition, requirement, derivation, usage context, nested part and action | **fixed** | `@final`, `@privat`, `metaclass=type`: one error each; matrix of 22 places by 15 decorators in `p/r4.json` |
| Constructs I derived beyond (a) to (f) | **partly**, see F-2, F-3 | extra arguments of `@requirement(...)`, non-name assignment targets in a part, type parameters, arguments of `@on_entry`, repeated or non-bool `initial`, defaults, annotations |
| G-2: `accept-pilot` runs every large check under `tests/acceptance` | **fixed** | `stages.yaml` stage 3, `required_for_merge: [1, 3]`; `pytest tests/acceptance -m large` collects the 18 large checks of `tests/acceptance` (2 in `test_flashlight.py`, 16 in `test_omg_ports.py`, none other is marked large); equal to the staged `stages.yaml` (`cmp`) |
| G-2: it fails, not skips, when ports or engine are missing | **not fixed**, F-1 | in `bare/` (no `third_party/`): `18 skipped`, exit 0. The 18 checks carry `skipif` for a missing engine or port. No requirement states "fails", but the brief expects it, and a green stage 3 without the evidence is the G-2 problem again |

What a machine without `third_party/` reports: stage 3 step `accept-pilot` is green (exit 0, 18 skipped, the reasons only in `-rs`); the same holds for `integrate-pilot` and `smoke`, older.

## Protected material (check 2)

| Item | Result |
|---|---|
| Installed A-24 tests against `staging/a24/tests/` (`cmp`): `test_read_requirements_a24.py`, `test_read_states_a24.py`, `test_translate_a24.py` | byte-identical |
| `test_read_structure_a24.py` against the A-24 staging | differs in exactly the three lines the A-25 patch `staging/a25/patch_tc_srd_114.py` names (`@snakeoil.private` to `@typing.private`, twice in the case "attribute form", once in the docstring); nothing else |
| `test_read_structure_a25.py` against `staging/a25/` | byte-identical |
| `stages.yaml` against `staging/a24/stages.yaml`; `git diff 8a980e1 HEAD -- stages.yaml` | identical; one line added (`accept-pilot`) |
| `test-requirements.md` | the five new blocks TR-A24-001 to 003, TR-A25-001, 002 equal the staged text; the group table lines list them; no older block changed. All five are `Draft` (known) |
| `git diff 8a980e1 HEAD -- tests` | besides the new files only `test_requirement_problems_a04.py` (TC-RQR-018: the misspelled `constrant` replaced by a class with a subject only, as the A-24 patch says) and the unprotected `tests/unit/test_lost_constructs.py` |
| TC-SRD-114 weakening by A-25 | the case "attribute form" now tests `@typing.private`: the intent (a dotted name that is no mark is an error) is kept; `@snakeoil.private` itself is covered by TC-SRD-124 |
| `skip` / `xfail` in the new tests | none |
| Amendment commits | `2333d7c` and `b36aac9` are commits of maldun (tags `plan-baseline-a24`, `plan-baseline-a25`), made outside the agent session that drafted them, as the log says |

## Approval records (P9)

The two `Approved by` lines of A-24 and A-25 were written by the implementing agent after the implementation (commit `1fd625a`, message "Approval: maldun, executed by Claude Sonnet 5.5 at their request"). What backs them: maldun installed, committed and tagged both amendments himself (`2333d7c`, `b36aac9`), which is a person's act outside the producing session and in my reading enough for the amendment gate. What is missing: `review-log.md` has no entry for either amendment (no group verdict), the only evidence of the request is chat, and the headings in `implementation-log.md` still read "(proposed 2026-12-05)". All requirements, test requirements and TR-A24/A25 are `Draft`. Finding F-9 (low); not a blocker, because no protected check was changed by the agent alone.

## Re-run table

| Command | Result |
|---|---|
| `pytest -q` | **841 passed**, 50 deselected (13 s) |
| `pytest -q -m large` (all directories, incl. the unit one, real pilot) | **50 passed** (284 s) |
| `.venv/bin/ruff check src tests` | all checks passed |
| `.venv/bin/ruff format --check src tests` | **3 files would be reformatted**, the three protected slice 8 test files (known, F-9 of the earlier report); not touched by A-24/A-25 |
| `.venv/bin/mypy --strict src` | no issues in 36 files |
| `run_stages.py --upto 3 --keep-going` (local, `stages-log.jsonl`) | format **fail** (known); accept pass (6.4 s); integrate pass; lint pass; types pass; accept-pilot pass (58 s, 18 passed); integrate-pilot pass (74 s); smoke pass (104 s). Not merge-gate evidence (not CI) |
| `snakeoil translate` of the 13 shipped examples | all exit 0; only `thermostat` has its two prose warnings; output byte-identical to `8a980e1` |
| `snakeoil translate` of the 10 OMG ports in `third_party/omg-ports` | all exit 0, no message; output byte-identical to `8a980e1` |
| `refcheck check` on the 13 + 10 translations (and the `8a980e1` copies) | **all ACCEPTED** |
| `mypy --strict` and the reader on a model using every attribute form (`@snakeoil.abstract`, `private`, `public`, `usage`, `requirement`) | mypy clean, reader exit 0, no message (`p/my/a25.py`) |
| Probe models: 7 batches, about 330 models (`p1.py` to `p7.py`) and a mark matrix of 22 places by 15 decorators (330 models), each run on `HEAD` and `8a980e1` | results in the sections below |
| `trace_check.py` | 0 errors, 31 warnings (the older missing markers) |
| `req_lint.py` over all `requirements.md` | 0 errors, 39 warnings (10 groups above 10 requirements, `REQ-SRD-108` 43 words, older); nothing new for REQ-SRD-109 to 119, REQ-RQR-030 to 033 beyond pronoun infos |
| `req_graph.py` | 31 errors G7, all REQ-SYN-012 to 042 (known) |
| `goal_check.py` | GL4 once and GL5 120 times (known; 121 at `8a980e1`) |
| `sysml_check.py --spec-dir specs/snakeoil` | 0 errors, 0 warnings, parsed with the pilot engine |
| `model_sync.py --check` | 13 node folders, 1390 mirrored items, 0 errors, 0 warnings |
| `decomp_check.py --require-files` | 0 errors, 10 warnings |
| `test_doc_check.py` | 10 errors (the same ten as before, none in a new file), 15 warnings; no finding for `test_read_*_a24.py`, `test_read_structure_a25.py`, `test_translate_a24.py`, `test_lost_constructs.py` |
| `check.py` (the one check command), `bandit`, `vulture`, `semgrep`, `pip-audit`, license bill | not run (`check.py` did not finish in reasonable time because `sysml_check` is slow, the others are not in the environment). By reading: no change of `pyproject.toml`, lock file, `containers/` or `.claude/` in the range; the new reader code only inspects `ast` nodes |
| Mutations (`mutate.py`, `mut.txt`, 68 mutations of `reader/structure.py`, `states.py`, `requirements.py`, `actions.py`, `source.py`, run against `tests/acceptance`, `tests/unit`, `tests/integration` without the dev-environment checks and TC-REF-002 which fail in the copy) | **51 killed, 17 survived**, F-6 |

## Probing

### Same probes on both versions (check 3)

About 130 probes of valid or nearly valid code compared between `8a980e1` and `HEAD`. Everything that translated and mapped to a requirement stays accepted. What changed from exit 0 to exit 1 is exactly what the decisions of maldun say: unknown decorators and keywords (`@final`, `metaclass=`), unmarked or misspelled methods in machines and states, other members of machines, states and requirement classes, a class in a state, `@usage` on a requirement class, `@property` on a transition, `@snakeoil.transition`, `@snakeoil.on_entry`, `@snakeoil.on_exit` (these three were silently lost before: the output had `state off; state on;` without the transition or action). No case found that worked at `8a980e1` and is rejected now without one of those reasons. A-25 holds: the four class marks in attribute form give the same model as the plain form, a misplaced one gives one error (22 places by 15 decorators). Plausible valid Python that is rejected and covered by a requirement: helper static methods or constants in a machine or requirement class (REQ-SRD-113, REQ-RQR-030), `@final`/`@dataclass`/`__slots__` (REQ-SRD-109).

### One error, not two (check 4)

For REQ-SRD-023, 039, 056, 058, 061, 077, 108, REQ-RQR-022, 029, plain and attribute form on 22 places, the count of problems is one in all cells that were one at `8a980e1` except the cells below (two independent causes, such as a derivation without ends, are not counted):

- `@typing.private` (any dotted name that is not `snakeoil` and ends in a class mark) on a state machine, on a top-level requirement class and on a requirement class below a decorator: **two errors** for the one decorator ("'@private' is only for part, ..." from the old check and "the decorator '@typing.private' is not defined" from the new one). At `8a980e1` one. F-4.
- `@requirement(...)` on a class with `StateMachine` base: three errors (decorator, no initial state, unsupported statement); one at `8a980e1`. Nonsense input, same finding F-4.

### Behavior no requirement states, as the brief lists it

| Behavior | Observed |
|---|---|
| `async` method without a mark | error of REQ-SRD-113 / 114 ("is not read: it has no @transition"); with a mark the older error "must not be async" |
| `@snakeoil.transition(...)` | counts as a missing `@transition`; message says "it has no @transition" although the decorator is there (F-7) |
| `subject: Lamp` without a value in a machine | one error "has no subject" only |
| `constraint: object = lambda ...` | error "unsupported statement" and the warning "has no constraint" (two messages for one line; the error is enough) |
| a class with any requirement decorator is left to the requirement reader for decorators and keywords | confirmed; mutation 4 shows no test needs it |
| wording of the new messages | readable, with name and line; see F-5 and F-7 |

### Silent constructs that remain (check 2 of the brief; derived from the grammar)

Exit 0, no message, something missing or changed in the output (all on `HEAD`, equally at `8a980e1`):

| Construct | What is lost |
|---|---|
| `@requirement(id="R", text="x")` or `foo=1`, also `@snakeoil.requirement(id="R", text="x")` | the extra keyword; the requirement is written without it (F-2) |
| `class A(Part): x, y = 1, 2`, `self.x = 3`, `d['x'] = 3` | the assignment; `part def A { }` (F-2) |
| `class A[T](Part)`, `Flow[T](StateMachine)`, `On[T](State)`, `Go[T](Action)`, `Low[T]`, `V[T](float)`, `def go[T](...)` | the type parameter (F-3) |
| `@on_entry(x)`, `@on_entry()`, `@on_entry(foo=1)` | the argument (F-3) |
| `initial = True` then `initial = True` or `initial = False`; `initial: str = True`; `initial: int = True` | the later value (Python keeps `False`, the reader keeps `True`) or the wrong annotation (F-3) |
| `def constraint(lamp: Lamp = None)`, `lamp: Lamp = None` in a guard, `-> int` on a guard, `l: int` or `l: Other` as guard parameter, `x: Port[In, int] = 3`, `def e(lamp, y)` of an entry action | default, return annotation, parameter annotation, extra parameter (F-3) |
| second `subject: Lamp` after `subject = Lamp` in a machine | accepted without the REQ-SRD-058 error (F-3) |
| `class A(Part, Part)` | the duplicate base (F-3) |
| `@private @private`, `@staticmethod @staticmethod`, `@on_entry @on_entry`, `@port @port` | the repeat; nothing is lost (info) |

The pilot ACCEPTED the probes of this table that I translated (`t_return_ann`, `r_constraint_def_retann`, `p_port_default`, `ut_tp`, `machine_state_lower_clash`, `state_entry_dup_name`, `t_param_other_part`); `state_entry_dup_name` (an entry and an exit action both named `e`) gets pilot warnings "Duplicate of other owned member name", the older family of F-2 of the A-20 report.

Reported correctly everywhere I probed: `if`, `for`, `while`, `try`, `with`, `match`, imports, calls, `del`, `assert`, augmented and annotated statements in the body of a part (older), attribute definition, port definition, unit type, action, derivation, requirement definition, state machine, state, requirement class; classes inside any of these; the nine OMG-style forms of bad requirement classes (not top level, two decorators, unknown form, Part/Action base); usage contexts (all 30 member probes give a warning or the older error, none is silent); top level `if`, `for`, `try`, `with`, `match`, assignments, calls, classes inside them (warning, REQ-SRD-027); top-level functions and classes in functions stay silent as REQ-SRD-027 says.

## Verification matrix

| Requirement | Check | Evidence | Result |
|---|---|---|---|
| REQ-SRD-109 | TC-SRD-114 | `test_read_structure_a24.py`, 10 kinds with `@final`, nested part and action, `@typing.private`, `@on_entry`, counter cases; matrix of 330 probes; mutations 5 to 20, 22 | pass; survivors 11, 13 to 16 are partly equivalent (F-6); the table of defined decorators lives in the Rationale (F-7) |
| REQ-SRD-110 | TC-SRD-115 | acceptance for 8 kinds, probes for all kinds | pass for the one-error part; the keyword is not named for action, nested action, machine, state, nested part (F-5) |
| REQ-SRD-111 | TC-SRD-116 | acceptance, mutation 3 | pass |
| REQ-SRD-112 | TC-SRD-117 | acceptance, mutation 57 | pass |
| REQ-SRD-113 | TC-SRD-118 | acceptance, probes, mutations 48 to 50, 52 | pass; survivors 48, 50 (F-6) |
| REQ-SRD-114 | TC-SRD-119 | acceptance, mutations 61 to 66 | pass; survivors 65, 66 are message wording |
| REQ-SRD-115 | TC-SRD-120 | acceptance, mutations 44 to 47 | pass |
| REQ-SRD-116 | TC-SRD-121 | acceptance, mutations 55, 56, 58 to 60 | pass; survivor 56; `initial` with another annotation or repeated is accepted (F-3, F-7) |
| REQ-SRD-117 | TC-SRD-122 | acceptance, mutations 42, 43, 54 | pass; F-4 |
| REQ-SRD-118 | TC-SRD-123 | acceptance, mutations 51 to 53, 62, 63 | pass; survivor 53 |
| REQ-SRD-119 | TC-SRD-124 | acceptance (6 forms, 6 misplaced), mypy and ruff on a model with all forms, mutations 17 to 23 | pass; survivor 21; the Rationale carries the scope (F-7) |
| REQ-RQR-030 | TC-RQR-032, TC-TRN-011 | acceptance, mutations 33 to 41 | pass; survivor 37 (ellipsis); the `@requirement` extra arguments and a second `subject: T` form are out of its reach (F-2, F-3) |
| REQ-RQR-031 | TC-RQR-033 | acceptance, mutations 25 to 30 | pass; survivors 28, 30 (`@abstract`, `@public` on a requirement class, F-6) |
| REQ-RQR-032 | TC-RQR-034 | acceptance, mutation 27 | pass |
| REQ-RQR-033 | TC-RQR-035 | acceptance, mutations 31, 32 | pass (agent's addition, not decided by maldun) |
| REQ-RQR-018, 029 (changed rationales) | TC-RQR-018, 032 | acceptance | pass; the behavior change sits in the rationales only (F-7) |
| REQ-REF-010 / TR-A24-003 | TC-REF-004, TC-REF-010 in stage 3 | stage log, `bare/` run | step exists and runs them; does not fail without the ports (F-1) |
| TR-A24-001, TR-A25-001 (isolation) | all new checks | inspection: strings only, no network, no engine, no file write outside a temp folder | met |
| TR-A24-002, TR-A25-002 (known answers) | all new checks | complete problem lists compared by kind and line in the tests I read; TC-SRD-115 does not ask actions for the keyword | met with the exception in F-5 |
| REQ-DGN-003, REQ-RDR-006, REQ-RDR-009, REQ-RDR-013, NFR-3 (the promise) | the above | G-1 cases (a) to (f) closed | met for the listed constructs; not met in full while F-2 stands |

## Code against specification, both directions (check 6)

Specified and implemented, with the exceptions below. Behavior in the code that no requirement text states (the Rationales of REQ-SRD-109, 117, 118, 119, REQ-RQR-018, 029, 030, 031 carry some of it, which does not count as the Text): the list of decorators defined per kind (`CLASS_DECORATORS`), the exemption of `abstract`, `private`, `public` in machines and requirement classes (reported by another check), the module name `snakeoil` as the only dotted prefix, that method marks have no attribute form, that `initial` may carry any annotation and may be repeated, that a nested requirement class and an annotated `subject` count as read in a requirement class, that `staticmethod` is the only decorator beside a transition, entry or exit mark. Specified and not met: REQ-SRD-110 says "naming the class and the keyword" and the messages for action, nested action, nested part, machine and state ("must derive from X only") name only the class. No change outside the task scope: `git diff --stat 8a980e1..HEAD -- src` touches the five reader files only. Security: the new code only walks `ast` nodes; no subprocess, file or network use.

## Findings

| ID | Severity | Requirement | Finding | Proposed destination |
|---|---|---|---|---|
| F-1 | medium | TR-A24-003, REQ-REF-010, G-2 | On a machine without `third_party/` (or without a container engine) the step `accept-pilot` is green with **18 skipped**, exit 0, because every large acceptance check carries `skipif`. Repro: copy `src`, `tests`, `pyproject.toml` without `third_party/` and run `pytest tests/acceptance -q -m large` (`scratchpad/bare`): `18 skipped`, exit 0. The implementer's claim and the plan ("stage 3 incl. `accept-pilot` green") are met on this machine only. The merge rule (`required_for_merge: [1, 3]`) would accept a clone that proved nothing. `integrate-pilot` and `smoke` behave the same (older) | Phase 2: amendment, for example a stage step that fails when the collected large checks are skipped (`--strict` for skip, or a preflight of `third_party/` and engine), and a line in TR-A24-003 |
| F-2 | medium | REQ-DGN-003, REQ-RDR-006, NFR-3, REQ-RQR-031 | G-1 is not closed: (a) extra arguments of the requirement decorator vanish: `@requirement(id="R", text="x")` and `@requirement(id="R", foo=1)` (also `@snakeoil.requirement(...)`) translate with exit 0, the keyword is not in the output (REQ-RQR-031 speaks of decorators besides, not of arguments); (b) assignments with a target that is no plain name inside a part class: `x, y = 1, 2`, `self.x = 3`, `d['x'] = 3` give exit 0 and `part def A { }` (`member()` loops over name targets only). Probes `r_req_kw_unknown`, `r_req_form_call_extra`, `p_tuple_target`, `p_attr_target`, `p_subscript_target` | Phase 2 (state error or warning), then Phase 3 with the test first |
| F-3 | low | same family | More silent drops (table above): type parameters of any class or method; arguments of `@on_entry`/`@on_exit`; `initial` repeated, `initial = True` followed by `initial = False` (the reader keeps True), `initial: str = True`; defaults, return and parameter annotations and extra parameters of guards, entry actions and `def constraint`; `x: Port[In, int] = 3`; a second `subject: Lamp` in a machine; `class A(Part, Part)`. Each loses information that is rarely meaningful, none produced a pilot rejection | Phase 2: decide per place error or warning |
| F-4 | low | REQ-SRD-117, REQ-RQR-031, TC-SRD-124 | Two errors for one decorator: `@typing.private` (any dotted `x.private`, `x.public`, `x.abstract`) on a state machine, on a top-level requirement class (above or below `@requirement`) gives "'@private' is only for part, ..." and "the decorator '@typing.private' is not defined". `@requirement(id=..)` on a `StateMachine` class gives three errors. TC-SRD-124 uses the `snakeoil` form only; unit test file the same. The mistake the brief expects is exactly this kind (A-25 repaired it for `snakeoil.`) | Phase 3, regression test first |
| F-5 | low | REQ-SRD-110, TC-SRD-115, TR-A24-002 | REQ-SRD-110 says the error names the class and the keyword; for action, nested action, nested part, machine and state the older message ("'G' must derive from Action only") names only the class. TC-SRD-115 exempts `action` in its code (`if kind != "action"`), the scenario says only "for the action exactly one error too", and the cases of machine, state and nested part are not in the test. A check that cannot fail for the right reason | Phase 2: wording of the requirement ("or the base-class message") or the messages; extend TC-SRD-115 |
| F-6 | low | TC-SRD-114, 118, 121, 123, 124, RQR-033, TR-A24-002 | Mutation survivors (17 of 68): (4) the `defined = None` line for a requirement-decorated class (equivalent for kind `plain`, only matters for a `Part` base); (11) `portdef` without `public` stays green (`@public` on a port definition is not asserted); (13, 14, 15, 16) entries `private` on unit type, `public` on action, requirement, derivation (partly equivalent: the older check reports first); (21) `CLASS_MARKS` extended by method marks (no test that `@snakeoil.port` or `@snakeoil.transition` is no mark of a class); (24) `decorator_text` without the call unwrap (message shows `@final(1)`); (28, 30) the `abstract` and `public` exemptions in `lost_header` (a requirement class with `@abstract` or `@public` could get two errors and nothing fails; only `private` is covered); (37) `...` in a requirement body; (48, 65, 66) the marks of async methods and the wording of the unmarked message; (50, 53) the exemption of a method with `@on_entry`/`@on_exit` in a machine and the `on_entry` exemption in `check_extra` (REQ-SRD-058's "one error" is not asserted exactly); (56) `initial = value.value` (last wins) | Phase 2: add the missing cases to TC-SRD-114/121/123/124 and TC-RQR-033 |
| F-7 | low | REQ-SRD-109, 116, 117, 118, 119, REQ-RQR-018, 029, 030, 031, 033 | Requirement quality: (1) the Text of REQ-SRD-109 and REQ-SRD-118 says "not defined for its kind" and "that its place does not define"; the definition lives only in the Rationale (table of kinds and decorators, `staticmethod`, D-10); REQ-SRD-117 and REQ-RQR-031 hide the exemption of the visibility marks in the Rationale; REQ-SRD-119 hides "only the module name `snakeoil`" and "method marks have no attribute form" there; REQ-RQR-030 hides the annotated `constraint` and the nested requirement class; REQ-RQR-018's Text still says "warning" while its Rationale makes the misspelled line an error; REQ-SRD-116's Text says `initial = True` or `False`, the code accepts any annotation and any repetition. (2) Message wording: `@snakeoil.transition(Off, On)` reports "has no @transition". (3) REQ-RQR-033 is the agent's addition, not decided by maldun (the log says so). (4) `constraint: T = ...` gives an error and the warning "has no constraint", two messages for one line. No contradiction between the new requirements and older ones found; REQ-SRD-058's "first subject is used" is not met for the annotation-only second form (F-3) | Phase 2: move the definitions into the Texts (amendment), maldun to decide REQ-RQR-033 and the wording items |
| F-8 | low | docs | Stale: `deployment/current-state.md` line 5 still says "slices 1 to 9 ... (T-01 to T-48) and amendments A-01 to A-21", no A-22 to A-25, T-49 to T-51, no word of the second G-MVP verification (the Date line is current); `handover.md` keeps "After T-50 ... Next" (decide the open question, verify A-24 and T-50), now obsolete, below the new "Start here"; `implementation-log.md` headings of A-24 and A-25 say "(proposed 2026-12-05)" though approved; `plan.md` T-50 "Done when ... stage 3 incl. `accept-pilot` green" does not say that skipped counts (F-1); `CHANGELOG.md` is untracked and says nothing about the new errors (an unreleased version, so no migration note needed, but "Known limits" should list F-2/F-3 items); `docs/deviations.md` and `prototype/status.md` (rows for T-50, T-51 present) are current | Phase 3 (docs) |
| F-9 | low (process) | P9, goal | Approval of A-24 and A-25 recorded by the agent after the fact (see section above); no item verdicts in `review-log.md`; REQ-SRD-109 to 119, REQ-RQR-030 to 033, TR-A24-001 to 003, TR-A25-001, 002 and the older REQ-RQR-018, 029 are `Draft`; `ruff format --check` still fails on three protected files (older F-9); `tests/unit/test_runner_concurrency.py` (large) is in no stage (older, listed in A-24 as out of scope); GL4 once, GL5 120 times | maldun: sign the Draft items in small batches; for the rest see the earlier reports |

Severity: no blocker. F-1 and F-2 should be decided before G-MVP is accepted, because both leave a promise of G-MVP (evidence for the OMG examples on a clean machine, nothing dropped silently) partly open. F-3 to F-9 are small and fit the style of A-24.

## Process notes

- I did not change code, tests, requirements, Status lines or `stages.yaml`; the only file written in the repository is this report, not committed. Scratch worktrees (`wt`, `old`) were added with `git worktree add --detach` and removed again at the end; no `git stash` or `git checkout` in the working tree.
- Verification matrix covers the scope of the brief; the other findings of both G-MVP reports (F-2, F-5 to F-7, F-9 to F-18, G-3 to G-5) and the goal acceptance are not checked here.
- Suggested order for maldun: decide F-1 (a failing stage when the large checks are skipped), decide F-2 and F-3 together (which of these places are errors, which warnings) as one amendment "A-26", with F-4 and F-5 as test additions; then the wording items of F-7 together with the Draft sign-off; refresh `current-state.md` and `handover.md`.
- For Phase 7: whether people who write models by hand meet the "an unknown decorator is an error" rule as helpful (`@final` is the plausible case), and whether helper functions in a machine or requirement class are wanted.
