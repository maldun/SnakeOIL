# Verification report: amendment A-26 (fixes F-1 to F-8 of the A-24/A-25 verification)

**Verdict proposal: Verified with findings.** F-1 to F-7 of `verification-report-a24-a25.md` are fixed as far as that report described them. F-8 is only partly fixed. The checks I could run pass: 922 fast checks, 50 large checks, `accept-pilot` through `tools/no_skips.py` (18 passed), ruff, strict mypy, the pilot parse of the model, the pilot (refcheck) acceptance of all 13 examples and 10 ports. The output of all of them is byte-identical to `1fd625a`. Protected material equals the staged copies. No blocker. Two medium findings:
- Duplicate errors from the new type-parameter check.
- The new unit checks of F-3 are too weak for the scenarios and test requirement they are now attached to. This is why the entry-action annotation rule of REQ-SRD-122 is not met and nobody noticed.

Seven low findings follow, among them a stale mirror (`model_sync --check` fails at HEAD, against the implementer's claim) and a top-level function with type parameters that is now an error against REQ-SRD-027. The verdict itself is for people (maldun). I changed no code, test, requirement or Status line.

- Reviewer: AI reviewer (Claude Sonnet 5.5), fresh session without the implementation chat, 2026-12-11. Owner: maldun.
- Verified commit: `4026b46` on `goal/mvp` (HEAD at the start, working tree clean; it only adds docs after `65dfd58`). Range: `1fd625a..4026b46`. Nothing is pushed, there is no CI: every result below is a local run, not merge-gate evidence.
- Environment: scratch clone of HEAD with the repository's `.venv` (Python 3.12) and a copy of `third_party/` (never committed); `git worktree` of `1fd625a` (`old`) for same-probe comparisons; podman present (real pilot, `jupyter-sysml-kernel-0.63.0`). Scratch folder: `/home/maldun/.cache/a26-verify/` with `p/` (probe models `b1.py` to `b6.py`, runner `probe.py`, outputs `b1.out` to `b6.out`), `mutate.py` with `mut.txt` / `mut.json` and the mutation copy `mut/`, `bare/` (clone without `third_party/`), `p/ns/` (probes of `no_skips.py`), `ex/` (translations of both versions), `large1.txt`, `lint.txt`, `ms.txt`, `sysml.txt`.

## F-1 to F-8 of the earlier report

| Finding | Result | Evidence |
|---|---|---|
| F-1 skipped large checks are green | **fixed** | `tools/no_skips.py` in step `accept-pilot`. Clone without `third_party/`: 18 skipped, exit 1, "no_skips: 18 skipped ...". No engine (`PATH` empty): same, exit 1. Collection error: exit 2. Failing check: exit 1. Error in a fixture: exit 1. No tests collected: exit 5. Nonexistent path: exit 4. With ports and engine: 18 passed, exit 0 (46 s). Side effects, see F-A6 |
| F-2 extra `@requirement(...)` arguments, non-name assignment targets | **fixed**, with a gap | keyword, `**kw`, `*a`, attribute form: one error naming the argument (`b2.py`); `x, y`, `[x, y]`, `*x, y`, `self.x`, `d['x']` in a part and a nested part: one error naming the target (`b1.py`). Positional arguments are not tested (F-A5). In usage contexts, port definitions, attribute and action definitions the error is the older one, or the member is only a warning (usage context, by decision) |
| F-3 more silent drops | **fixed**, with a double error, a hole and a weak check | type parameters of class, nested class, state, requirement class: one error each. Of methods: two identical errors (F-A1). Arguments of `@on_entry`/`@on_exit`, repeated or mis-annotated `initial`, second `subject` (also annotation only), guard defaults, annotations and return, extra parameter of an entry action, `Port[...]` default, repeated base: one error each. Not an error: an annotation or return annotation of an entry or exit action (F-A2) |
| F-4 two errors for one decorator | **fixed** | 22 places by 15 decorators were checked in the earlier report; here `@typing.private`, `@x.y.public`, `@typing.abstract`, `@typing.usage` on machine, state, requirement class (above and below `@requirement`), nested part, action and others: one error each at HEAD (`b3.py`, 110 probes). `@requirement` on a machine: one error (old: two errors and a warning). `@private @public @requirement`: three errors (one per decorator and the "both" error), as before |
| F-5 keyword errors do not name the keyword | **fixed** | `metaclass=type`, `x=1`, `**kw` on 10 kinds (part, attribute, unit, port definition, action, machine, state, nested part, nested action, usage context) and on a requirement class: one error each, the keyword in the message (`b3.py`). A state with a keyword no longer gets a second "no initial state" error. `TC-SRD-115` is unchanged (the action stays exempt in its protected code, as decided) |
| F-6 mutation survivors | **partly**, see F-A5 | the 11 killed survivors are covered by `test_lost_constructs_f6.py`; I re-evaluated the six "equivalent" ones below and agree. My own mutation run (59 mutants of the new code) finds 11 more survivors (not equivalent) in the new code |
| F-7 requirement wording and messages | **partly** | Texts are in. `@snakeoil.transition` / `on_entry` / `on_exit` say "write @transition, not @snakeoil.transition" (fixed). The message for `@snakeoil.port` does not (F-A4). Annotated `constraint: T = ...` is one error without the extra warning (fixed). REQ-RQR-033 stays a warning, as decided |
| F-8 stale documents | **partly** | `current-state.md` is stale again (F-A8). The A-24/A-25 headings now say "drafted, awaiting approval" but the same sections carry `Approved by: maldun` lines and tags `plan-baseline-a24` / `a25` exist. `plan.md` T-50 "Done when" is unchanged. `CHANGELOG.md` is now tracked and its Known limits are right |

### The six "equivalent mutants" of F-6
- Survivors 13 to 16 (`private` / `public` added to the table entry of unit type, action, requirement, derivation): **equivalent, I agree**. The branch `mark in (private, public) and kind not in (part, attribute, portdef)` in `kind_of` reports first and `check_decorator` is never reached for these marks.
- Survivor 21 (method marks added to `CLASS_MARKS`): **equivalent in what a user sees** (the message uses `decorator_text`, the written form, and the error count is unchanged). I did not re-run it.
- Survivor 56 (`initial = value.value`, last wins): **equivalent since F-3**: a repeat is an error, so no translation is written.
- Not decided, my opinion: `@private @private` repeats lose nothing, I agree to leave them. TC-SRD-115 exempting the action in its protected code: it stays a check that cannot fail for the action case, but the new `test_lost_constructs_f5.py` (5 cases) does cover it; fine until maldun promotes the test. `ruff format` of three protected files and `test_runner_concurrency.py` in no stage: unchanged, outside A-26, I agree they stay open.

## Protected material (check 2)

| Item | Result |
|---|---|
| `git diff 1fd625a HEAD -- tests/acceptance tests/helpers tests/smoke tests/integration` | **empty** |
| `specs/snakeoil/decomposition.yaml`, `plausibility.yaml`, `deferred.md` | unchanged |
| `stages.yaml` | one line (`accept-pilot`). Applying `staging/a26/install-a26.sh` to the `1fd625a` file gives a **byte-identical** file |
| `test-requirements.md` | three hunks: TR-A24-001, TR-A24-002 (four new IDs in "Applies to") and TR-A24-003 (Text). Applying `staging/a26/install-a26-test-requirements.sh` to the `1fd625a` file gives a **byte-identical** file |
| New tests | only unprotected `tests/unit/test_lost_constructs_f2.py` to `_f7.py` and `test_no_skips.py`; no `skip` / `xfail` in them; no older test changed |
| Approval record (P9) | see below |

**Approval records.** A-26 is headed "proposed" and has no `Approved by` line, no `plan-baseline-a26` tag and no entry in `review-log.md`; the earlier amendments A-24 and A-25 were committed and tagged by maldun. What exists: the wording proposal has `Status: Approved` (written in the file, 2026-12-11); log part 7 says that maldun installed F-1, approved the wording and decided REQ-RQR-033; the installed bytes equal the staged scripts. But the two protected changes (`95c24db` `stages.yaml`, `65dfd58` `test-requirements.md`) are commits with the `Co-Authored-By: Claude` trailer, and `65dfd58` also changes `implementation-log.md`. Git shows no second author, so the commits do not name the approver or the executor of the installation, and they are not separate commits "that name the approver" as P9 asks for a delegated approval. This is not enough to call the amendment approved. It is enough to say that no protected check was changed without maldun's staging and install scripts and that the content is exactly what he was shown. Finding F-A7 (process); the Draft items stay Draft (F-9, not in scope).

## Re-run table

| Command | Result |
|---|---|
| `pytest -q` (clone of HEAD) | **922 passed**, 50 deselected (11 s) |
| `pytest -q -m large` (all directories, real pilot) | **50 passed** (222 s) |
| `python tools/no_skips.py tests/acceptance -q -m large` | 18 passed, exit 0 (46 s) |
| `ruff check src tests`, `ruff check tools` | all checks passed |
| `ruff format --check src tests` | 3 files would be reformatted (the three protected slice 8 test files, known, F-9 of earlier report); `tools` and `tests/unit` formatted |
| `mypy --strict src`, `mypy --strict tools` | no issues |
| `stages.yaml` stage 1 and 3 steps other than the above | not run as `run_stages.py` (only the commands above, in a scratch clone, not CI) |
| `snakeoil translate` of 13 examples and 10 OMG ports, HEAD against `1fd625a` | all exit 0; only `thermostat` has its two prose warnings; every output **byte-identical** (the brief says "nine ports", there are ten) |
| `snakeoil.refcheck check` on the 23 translations | **all ACCEPTED** (104 s) |
| `trace_check.py` | 0 errors, 35 warnings (31 older REQ-SYN markers and the four new requirements without `req` marker, as the brief says) |
| `req_lint.py` over all `requirements.md` | 0 errors, 55 warnings. New: REQ-SRD-109 (78 words, 3 sentences), REQ-SRD-110, 116, 117, 118, 119, REQ-RQR-030 (67 words), 031, REQ-SRD-120 (36), REQ-SRD-122 (58 words, six conditions in one "shall") |
| `req_graph.py` | 31 errors G7 (known, REQ-SYN-012 to 042) |
| `goal_check.py` | 121 errors (GL4 once, GL5 120 times; known) |
| `sysml_check.py --spec-dir specs/snakeoil` | 0 errors, 0 warnings, parsed with the pilot engine |
| **`model_sync.py --check`** | **1 error M2**: `specification.sysml` is stale against `test-requirements.md` (TR-A24-001/002 "Applies to" lacks the four new IDs, four dependencies missing). The brief and `handover.md` claim "clean". F-A3 |
| `decomp_check.py --record decomposition.yaml --require-files` | runs, integration order printed (the `--spec-dir` form of the brief does not exist) |
| `test_doc_check.py --tests-dir tests` | 10 errors, 15 warnings: the same ten as before, none in a new file |
| Probe models, 5 batches, about 330 models, each on `1fd625a` and HEAD | results in the sections below |
| Mutations (`mutate.py`, 59 mutants of `structure.py`, `states.py`, `requirements.py`, `source.py`, `actions.py`; full fast suite per mutant) | **48 killed, 12 survived** (one of them equivalent), F-A5 |

## Probing

### Same probes on both versions (check 4)
About 330 probes compared (`b1` to `b6`). What changed from exit 0 to exit 1, and the requirement behind it:
- type parameters (REQ-SRD-120; for methods and top-level functions see F-A1, F-A4); repeated base (REQ-SRD-120); port default (REQ-SRD-120); non-name target (REQ-SRD-121); extra decorator argument, including positional (REQ-RQR-034);
- `initial` twice, annotated other than `bool` (also `Final`, `ClassVar[bool]`, `'bool'`, `snakeoil.bool`), second `subject: Lamp`, `@on_entry(1)`, `@on_exit(1)`, `@on_entry(x=1)`, entry action with default, extra, keyword-only, `*a`, `**k`, positional-only parameter or no parameter (REQ-SRD-122);
- guard or constraint with a default, with a return annotation other than the name `bool` (`-> None`, `-> int`, `-> 'bool'`, `-> builtins.bool`), a parameter annotation other than the plain name of the subject (`'Lamp'` as a string, `mod.Lamp`, `int`) (REQ-SRD-122 for guards; for constraints see F-A4);
- `def e(self, lamp: Lamp)` in a state (an extra parameter, REQ-SRD-122).

Valid-looking Python that is now rejected and a library user could plausibly write: a forward-reference string annotation of the subject (`l: 'Lamp'`) or a string return annotation (`-> 'bool'`) in a guard or constraint. They are covered by the Text ("an annotation that is not the subject"), so no finding beyond F-A4's note; maldun may want to decide whether a string form counts as the subject. A keyword-only parameter and a lambda with defaults were rejected in `1fd625a` already. A generic top-level helper function: F-A4. Nothing else that worked at `1fd625a` is rejected without a requirement, apart from the items in the findings.

### One error, not two (check 3)
Count of errors per probe for the new errors, plain and attribute form: one everywhere, except:
- every **method** with type parameters: two identical errors at the same line and column (F-A1);
- `class V(Attribute, Attribute)`, `V(PortDef, PortDef)`, `V(float, float)`, requirement class `V(Lamp, Lamp)`: two errors ("names a base class more than once" and the older "has several base classes", or the missing-annotation error). Two causes, but the first message makes the second redundant (F-A1, low part);
- `x = self.y = 3` in a part: two errors (the older one for `x`, the new one for `self.y`: two independent targets, acceptable);
- `p: Port[Up, int] = 3`: two errors (default and direction: independent, acceptable);
- `@requirement('R')` (positional id): the new "unsupported argument" error and the older "has no id" error; the first one is misleading (F-A5 note).

### Spec against code
See the findings.

## Verification matrix

| Requirement | Check | Evidence | Result |
|---|---|---|---|
| REQ-SRD-109 (Text now lists the defined decorators) | TC-SRD-114 | `test_read_structure_a24.py`; matrix of 110 probes (`b3.py`); mutations S7, S11 killed | pass; the Text says "any other class none", which is true except that a requirement class is read by REQ-RQR-029 to 031 |
| REQ-SRD-110 ("names the class keyword for every class kind") | TC-SRD-115, `test_lost_constructs_f5.py` | 10 kinds, 3 keyword forms; mutations S13, S14, A1, O1, O2, T2 to T5 killed | pass |
| REQ-SRD-116 (initial once, bool) | TC-SRD-121 | probes; T9, T10, T13 killed | pass; the same rule is in REQ-SRD-122 (F-A7b) |
| REQ-SRD-117, 118 (new sentences) | TC-SRD-122, 123 | probes, F-4 tests | pass |
| REQ-SRD-119 ("message ... says to write the mark without the module") | TC-SRD-124, `test_lost_constructs_f7.py` | transition, on_entry, on_exit pass; **port does not** | partly, F-A4 |
| REQ-SRD-120 (type parameters, repeated base, port default) | TC-SRD-125, f3 tests | class: pass. Method: duplicate error. Top-level function: error against REQ-SRD-027 | partly, F-A1, F-A4 |
| REQ-SRD-121 (assignment target) | TC-SRD-126, f2 tests | pass (exactly one, names target, line not asserted) | pass |
| REQ-SRD-122 | TC-SRD-127, f3 tests | initial, subject, on_entry arguments, guard: pass. **Entry-action annotation: not met** | partly, F-A2 |
| REQ-RQR-018, 030, 031 | TC-RQR-018, 032, 033 | probes, R6 to R8 killed | pass |
| REQ-RQR-034 | TC-RQR-036, f2 tests | keyword, `**kw`, `*a`, attribute form pass; positional untested (R1 survives) | pass, F-A5 |
| REQ-REF-010 / TR-A24-003 | TC-REF-004, TC-REF-010 | stage step; `no_skips.py` probes | pass |
| TR-A24-001 (isolation) | all new unit checks | strings only, no engine, no file outside a temp folder (`test_no_skips.py` writes into `tmp_path`) | met |
| **TR-A24-002 (complete list of problems by kind and line)** | TC-SRD-125, 127, TC-SRD-126, TC-RQR-036 | f3 tests assert only `assert errors` (any error); f2 tests compare count and name but not line | **not met**, F-A2 |
| Quality / TR for TC-SRD-125 to 127, TC-RQR-036 | the unit tests | carry no `req` marker and no TC id; `trace_check` warns | warning, as the brief says |

## Code against specification, both directions (check 6)

Specified and not implemented: the annotation rule for entry actions (REQ-SRD-122), the string-free message for `@snakeoil.port` (REQ-SRD-119). Behavior in the code that no requirement states: the default, positional-only and return-annotation errors of `def constraint` in a requirement class (`requirements.py`, no requirement of N-2.2 mentions them; REQ-SRD-122 is a BehaviorReader requirement), the exit action signature check (REQ-SRD-122 says "entry action"), a keyword on a state that is still read (message text), `@requirement` on a StateMachine being skipped by the requirement reader, the errors for type parameters of top-level functions and classes inside functions. No change outside the five reader files and `tools/`. Security: the new code only walks `ast` nodes; `no_skips.py` runs `sys.executable -m pytest` with the caller's arguments and a temp folder, no shell.

**Split of REQ-SRD-120.** The proposal's single REQ-SRD-120 listed "a class or method has type parameters". The split REQ-SRD-120 (N-2.1) says only "a class has type parameters", so "or method" is **lost** from the Text although the code handles methods (and everything in the file). Nothing else is lost: the structure part (type parameters, repeated base, port default) is in REQ-SRD-120, the behavior part (initial, subject, on_entry arguments, guard and entry action) in REQ-SRD-122, F-2b in REQ-SRD-121. No contradiction between 120 and 122 found, but the "initial once / bool" rule is stated twice (REQ-SRD-116 and 122).

## Findings

| ID | Severity | Requirement | Finding | Proposed destination |
|---|---|---|---|---|
| F-A1 | medium | REQ-SRD-120, TC-SRD-125, TR-A24-002 | **Every method with type parameters gets the same error twice** (same line and column). `type_parameters` in `reader/structure.py` walks the whole tree with `ast.walk` *and* looks at the methods of each class, so a method is reported by its class and again as a node of its own. Repro (`b1.py` `tp_method_part`): `class A(Part):\n    @port\n    def p[T](self, x: int) -> int: ...` gives two identical `error: unsupported: 'p' has type parameters, which are not read [p]` at 8:5; a class and one method give three errors (`tp_two`); a method of an action gives three. Mutation S1 (drop the methods list) survives: no test asserts one error. Low part: a repeated base of an attribute, port definition, unit type or requirement class gets two messages ("names a base class more than once" and the older "has several base classes"). | Phase 3: regression test first (exactly one error per method), then drop the redundant methods list |
| F-A2 | medium | REQ-SRD-122, TC-SRD-127, TC-SRD-125, TR-A24-002 | **The unit checks of F-3 cannot fail for the right reason, and one rule of REQ-SRD-122 is not implemented.** `test_lost_constructs_f3.py` asserts `assert errors` (at least one error, no name, no line). TC-SRD-125 and 127 demand "one error each, naming it", TR-A24-002 (now applied to them) demands the complete list by kind and line. Consequences: (1) F-A1 passes; (2) REQ-SRD-122 says an entry action with "an annotation that is not the subject (`bool` as return)" is an error, but `@on_entry` with `def e(l: int) -> None`, `def e(l: Lamp) -> int` or `def e(l: 'Lamp')`... are accepted: `check_signature` counts parameters and defaults only, only guards go through `check_function_form` (probe `e_otherann`, `e_ret_int`: exit 0, no message); (3) five branches of `check_signature` (`*args`, `**kwargs`, keyword-only, positional-only, default of an entry action) survive mutation (T18 to T22) and the guard positional-only branch (T25) survives. Also the code checks exit actions, the Text says entry action only | Phase 3 / Phase 2: decide whether entry (and exit) actions check annotations; add exact, named cases for TC-SRD-125 and 127; keep Text and code aligned |
| F-A3 | low | model sync (M49), implementer's claim | **`model_sync.py --check` fails at HEAD** (error M2 on `specification.sysml`: the mirror lacks the four new IDs in TR-A24-001 and TR-A24-002). The mirror was regenerated before maldun installed the test requirements (`65dfd58`); nobody re-ran `--write`. `handover.md` and the brief say "clean". `sysml_check` itself passes | Phase 3: `model_sync.py --write`, check again, commit |
| F-A4 | low | REQ-SRD-027, REQ-SRD-119, REQ-SRD-120, REQ-RQR-030 | Spec and code differ in four places. (a) A top-level function with type parameters (`def f[T](x: T) -> T`) or a class inside a function (`def f(): class B[T]: ...`) is now an error, because `type_parameters` walks the whole tree; REQ-SRD-027 says function definitions stay silent (they may hold classes read elsewhere), and REQ-SRD-120 says only "a class" (the proposal said class or method). A top-level `type X[T] = list[T]` is only a warning. Repro `ok_toplevel_gen`, `tp_class_in_func`. (b) REQ-SRD-119 says the message for method marks says to write the mark without the module; `@snakeoil.port` on a part method says "unsupported construct in part 'B': FunctionDef [p]" (probe `mm_port`). (c) `def constraint` with a default, positional-only parameter or a return annotation other than the name `bool` is an error in `requirements.py` (and `-> 'bool'` or `-> None` are rejected); no requirement of N-2.2 states it, and the message does not name the class. (d) `def e(l: Lamp, /)` (one parameter) says "needs exactly one parameter", which is not true of the code the user wrote | Phase 2: state or drop each behavior; Phase 3 for (b), (d) |
| F-A5 | low | TC-RQR-036, TC-SRD-114/121/123/124, TR-A24-002 | Mutation survivors of the new code (11 of 59 not equivalent, listed with their mutation id of `mutate.py`): S1 (methods list), S3 (`async` method type parameters not tested: `async def f[T]`), S12 (a `@snakeoil.private` plus `@public` pair: only the plain pair is tested), R1 (positional arguments of `@requirement("R", ...)`: only keywords are tested), R9b (positional-only parameter of a constraint), T18 to T22 (entry action signature: `*args`, `**kwargs`, keyword-only, positional-only, default), T25 (guard positional-only). S10 (default value of a port definition member dropped from the model) is equivalent since an error stops the output. Also: the F-2 tests do not assert the line of the error | Phase 3: add the cases to the f2/f3 files; maldun may promote them to scenarios with `req` markers |
| F-A6 | low | TR-A24-003, `tools/no_skips.py` | Properties of the wrapper: (1) a **strict xfail** (a deferral, M26) is written by pytest into the junit file as `<skipped>`, so it counts as a skip: today `tests/acceptance` has none, but the first deferral of a large acceptance check makes stage 3 fail with the message "1 skipped" (`p/ns/t1.py`); (2) the message does not say why a check was skipped (the stage command has no `-rs`; a machine without `third_party/` or without an engine gets "18 skipped ... proves nothing" and the reasons only if pytest is called with `-rs`); (3) a `--junitxml` argument of the caller is silently replaced by the wrapper's own; (4) `tools/` is covered by no stage (ruff, mypy and format pass when run by hand, `stages.yaml` runs them for `src tests` only). The wrapper never hides a failure: the exit code of pytest is kept, output is passed through. `test_no_skips.py` (3 cases) does not test a missing port file, a collection error, a fixture error, an xfail or exit code 5 | Phase 3: say "skipped or xfailed" and the reasons; add cases; optional: lint `tools/` in stage 1 |
| F-A7 | low (process) | P9, goal | Approval record of A-26: see "Approval records". A-26 is "proposed", no tag, no review-log entry; the two protected-file commits carry the agent's trailer and `65dfd58` mixes the test requirements with a log edit. (b) Requirement quality: REQ-SRD-122 is one "shall" with six conditions (58 words), REQ-SRD-109 has three sentences (78 words), REQ-RQR-030 67 words; the "initial once / bool" rule is stated in REQ-SRD-116 and REQ-SRD-122; REQ-RQR-030 says the warning of REQ-RQR-018 does not repeat an annotated constraint, but a misspelled `constrant = lambda ...` still gives the error and the warning; REQ-SRD-110 "names the class keyword" is vague (the keyword text, not the class kind, is named). All requirements are `Draft` (F-9, not in scope) | maldun: tag or record the approval of A-26 in a commit of his own; Phase 2: split REQ-SRD-122 by rule in the next amendment |
| F-A8 | low | docs | Stale: (1) `deployment/current-state.md` State and Date lines: "A-24 to A-26 proposed, not approved ... F-1 stays open until the owner runs `staging/a26/install-a26.sh`" (he ran it), Date "2026-12-07, last commit `d44c82f`" (HEAD is `4026b46` and the requirements and checks changed since); (2) `implementation-log.md` headings of A-24 and A-25 "drafted, awaiting approval" contradict their own `Approved by: maldun` lines and tags; (3) `handover.md` "Start here": HEAD `4179a83` (now `4026b46`), "`model_sync --check` clean" (F-A3), "50 large checks passed after F-6" (they pass at HEAD, shown here); (4) `plan.md` T-50 "Done when ... `accept-pilot` green" does not say that a skip fails; (5) `docs/deviations.md` has no word on the new errors (not required, but the dialect now rejects `@final`, type parameters and so on) | Phase 3 (docs) |

Severity: no blocker. F-A1 and F-A2 should be fixed before the goal is accepted, because a duplicate message and an undetected rule gap sit in the exact area (nothing dropped silently, one clear error) that A-24 to A-26 repair. F-A3 is a one-command fix.

## Process notes

- I did not change code, tests, requirements, Status lines or `stages.yaml`. The only file written in the repository is this report, not committed. Scratch work lives in `/home/maldun/.cache/a26-verify/`, including a `git worktree` of `1fd625a` inside the scratch clone (not the working tree). No `git stash`, no `git checkout` in the working tree.
- Not done: `run_stages.py` as a whole, `bandit`, `vulture`, `semgrep`, `pip-audit`, the license bill, `check.py` (one check command). By reading: no change to `pyproject.toml`, lock file, `containers/` or `.claude/` in the range.
- Not in scope and not looked at: older G-MVP findings, goal acceptance, F-9 (Draft items).
- For Phase 7: whether string annotations (`l: 'Lamp'`) in guards and constraints should be accepted, and whether people writing models want generic helper functions beside the model.
- Suggested order for the next session: F-A3 (`model_sync --write`), F-A1 and F-A2 test first (exact, named cases for TC-SRD-125 and 127), decide F-A4 (a) to (d) together with maldun as a wording amendment, then F-A5, F-A6, F-A8 and the approval record F-A7.
