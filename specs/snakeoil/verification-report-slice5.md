# Verification report: slice 5 of G-MVP (Flashlight actions, tasks T-24 to T-28)

Verifier: independent AI reviewer (Claude Sonnet 5.5), fresh session, 2026-11-27. Branch `goal/mvp` at 6697b96, baseline tag `plan-baseline-slice5` (98bcec7, the install of the protected checks). Range `dee988b..HEAD`.
Scope: REQ-SYN-017..022, REQ-STR-016..020, REQ-LIB-018..021, REQ-RDR-012, REQ-WRT-007, REQ-SRD-029..041, REQ-SWR-022..029, REQ-REF-004 (full); the checks and contracts named in the brief. Slices 1 to 4 not re-verified. I changed no code, test, requirement or Status line; scratch files were in `/tmp/claude-1000/-home-maldun-prog-Skills-SnakeOIL/v5/`.

## Verdict proposal: Verified with findings (one defect to fix first)
Every protected check is green in my own runs (423 fast tests, 12 large checks against the real pilot, nothing skipped), the protected material is unchanged since the baseline, the code follows the architecture and the IF-002 v3 contract, and the full Flashlight port is accepted by the real pilot. About 60 own probe models found one real defect that the 30-odd acceptance checks do not pin (F-1: an action usage whose name starts with an upper-case letter is declared in lower case but performed as written; `translate` exits 0, the pilot REJECTS), one smaller case of the same kind (F-2), and several specification gaps (F-3 to F-6). I propose: fix F-1 and F-2 in Phase 3 (regression test first), decide F-3 to F-6 in Phase 2, accept the rest as listed. No blocker for REQ-REF-004.

## 1. Protected material (check 2)
- `git diff --stat plan-baseline-slice5 HEAD -- tests contracts stages.yaml specs/snakeoil/test-requirements.md specs/snakeoil/test-spec.md specs/snakeoil/decomposition.yaml`: **empty**. Everything since the baseline is documentation (implementation log, review log, prototype results, proposed PRT-01..08 file); no source or test file.
- The tag exists (98bcec7 is the install commit `test: acceptance tests for slice 5`), so there is no process gap about the baseline. What the install commit changed beyond the new files: `tests/acceptance/contract/test_if_002_slice4.py` (Interface fields now `name, ends, line, perform`; 6 lines), `tests/acceptance/reference/test_flashlight.py` (second test for the full port, `skipif` moved from module to test; this is TC-REF-004 as amended by the plan), `contracts/IF-002-structure-model.md` (v3), `test-requirements.md` (TR-SL5-001..003, groups), `prototype-tests.yaml` (PRT-09).
- Approval: amendment **A-12** in `implementation-log.md` (`Kind: amendment`, Status approved and applied 2026-11-27, Approved by maldun) and the review-log rows of 2026-11-27 (TC and TR-SL5-001..003 approved by maldun). The change matches A-12 line for line. Same caveat as in the slice 4 report: one git author, so approval rests on the log.
- Process note (logged by the implementer): T-25 (488b94f) was committed with this protected test red instead of stopping at the stop condition; the log table says so. The owner installed the amended copy. Not a finding against the code, but a stop condition was not honoured.
- No `skip`/`xfail` in the slice 5 acceptance tests; the only `skipif` is "no container engine" (smoke) and "port not fetched" (TC-REF-004), neither fired.
- No change to `pyproject.toml`, lock files, `.claude`, `stages.yaml`; no `refactor:` commit in the range.

## 2. Re-run (check 1), in `.venv`, `PYTHONPATH=src`
| Command | Result |
|---|---|
| `ruff format --check src tests` | 98 files already formatted |
| `ruff check src tests examples` | All checks passed |
| `mypy src` (strict via pyproject) | no issues in 27 source files |
| `pytest -q` | 423 passed, 12 deselected |
| `pytest -q -m large` (real pilot 2026-09.1 via podman, run alone) | 12 passed, 0 skipped, 66 s; includes SMOKE-TRN-003 and both TC-REF-004 tests (structure port and full `flashlight.pyoil`, both present) |
| `mypy --strict` on `examples/lamp_actions.pyoil` and on the full port (as `.py`) | clean |
| `ruff check` on both as `.py` | clean; with `--ignore-noqa` exactly 4 findings each, all F821, one per `# noqa: F821` (D-8). No other rule is silenced. The reader uses `ast`, so comments do not matter (probes with comments and docstrings in action classes read the same) |
| `snakeoil.refcheck check` on `translate examples/lamp_actions.pyoil` | ACCEPTED, text identical to `tests/helpers/golden/lamp_actions.sysml` |
| `translate third_party/omg-ports/flashlight.pyoil` then `refcheck check` | ACCEPTED; text identical to `prototype/runs/prt-09-flashlight-def-usage.sysml` (which is also ACCEPTED on its own) |
| `trace_check.py --spec-dir specs/snakeoil --tests-dir tests --src-dir src` | 59 errors; slice 5 ones: TC-LIB-018, TC-SRD-030..041, TC-SWR-024..029 have no test requirement (F-6), REQ-SRD-041 has no `satisfy` link, WARN no `@pytest.mark.req` for REQ-SYN-017..022 (system level, as before). Known older gaps (BEH, DGN, REF-003/005/006, REP, STR-001..010, SYN) unchanged |
| `goal_check.py` | GL4 (CORPUS agreement, owner step, known) and GL11 warning; nothing new |
| `model_sync.py --check` | stale mirror: `specification.sysml` lacks TR-SL5-001/002/003 in the test-requirement groups (F-6) |
| `req_prototype_tests.py` (requirements.md only) | PRT-09 declared, outcome pass, fingerprint stale warning (a covered requirement changed since 2026-11-27), "covers unknown requirement" warnings only because node requirements were not passed |
| `ruff --select S src` | S101 (3 asserts, one new in `reader/actions.py:237`, type narrowing behind a call check), older S310/S603 in refcheck. bandit, vulture, semgrep, pip-audit, import-linter, gitleaks not installed in `.venv`; not run. No dependency change in the range |

Test requirements (a): TR-SL5-001 (stand-in fidelity: look-alike against the OMG Flashlight example), TR-SL5-002 (the real port, skip is not pass) and TR-SL5-003 (strict type and style check with the project rules, noqa part of the example) were met as written: pinned pilot, podman, ACCEPTED, no overlapping pilot run, the port present. Stand-in fidelity: the look-alike uses the same constructs (action with three nested actions, typed and untyped parameters, two succession flows, usage, performs with bindings in three parts, performs in two interfaces); I did not find a construct of the example missing from it. The OMG example in `third_party/omg-examples/` is present (no network needed).

## 3. Verification matrix
| Requirement | Code | Check | Result |
|---|---|---|---|
| REQ-SYN-017..022 | via LIB, SRD, SWR items | no own test (system level, `Verified by` node checks) | pass through the node checks |
| REQ-LIB-018 Action | `vocabulary.Action` | TC-LIB-018 | pass |
| REQ-LIB-019 Param, bare In/Out | `vocabulary.Param` | TC-LIB-019 | pass |
| REQ-LIB-020 flow, perform, connect(perform=) | `vocabulary` | TC-LIB-020 | pass |
| REQ-LIB-021 strict type and style check | example | TC-LIB-021, my own mypy and ruff runs | pass |
| REQ-SRD-029 action definitions | `reader/structure.py` `classify_action`, `actions.definition` | TC-SRD-030 | pass |
| REQ-SRD-030 nested actions | `actions.nested` | TC-SRD-031 | pass; three levels deep read and written correctly, pilot ACCEPTED (probe a12) |
| REQ-SRD-031 parameters | `actions.parameter` | TC-SRD-032 | pass; part class accepted as type beyond the text (F-5) |
| REQ-SRD-032 flows | `actions.flow` | TC-SRD-033 | pass |
| REQ-SRD-033 usage statements | `actions.usage` | TC-SRD-034 | pass |
| REQ-SRD-034 performs in parts | `actions.perform`, `part_ports` | TC-SRD-035 | pass; usage name casing broken (F-1), duplicate keyword (F-2) |
| REQ-SRD-035 performs in interfaces | `actions.interface_perform`, `structure.interface` | TC-SRD-036 | pass |
| REQ-SRD-036 unknown names | `resolve`, `perform`, `binding`, `flow_end` | TC-SRD-037 | pass; probes: unknown usage, nested action, flow, parameter, `Act.A`, `act.A.B` all give an error naming the item and line |
| REQ-SRD-037 binding value | `actions.binding` | TC-SRD-038 | pass; probes: `cp`, `cp.nothing`, `5`, `other.cmd`, `cp.cmd.x`, port of another part or of the outer part, declarative and signature ports: each one error |
| REQ-SRD-038 malformed statements | various | TC-SRD-039 | pass; probes for 0, 1, 3 ends, keyword ends, `**kwargs`, `*args`, `perform()`, `x = Act(1)`, `a, b = Act()`, `a = b = Act()`: error each (note: `flow` with a non-attribute end reports the same message twice, F-8) |
| REQ-SRD-039 nested class no action | `actions.nested` | TC-SRD-040 | pass (`Part` in an action, `Action` in a part: errors naming the class) |
| REQ-SRD-040 flow end through levels | `flow_end` | TC-SRD-041 | pass |
| REQ-SRD-041 module-level Action plus other base or keyword | `classify_action` | TC-SRD-041 (via classify) | pass (`Action, Part`, `metaclass=` give errors) |
| REQ-RDR-012 / IF-002 v3 | `model.py` | TC-RDR-012, `test_if_002_slice5.py`, amended slice 4 contract test | pass; I compared `contracts/IF-002-structure-model.md` with `model.py` field by field, all types, fields, defaults and the source-order rule match; the provider fills them, the writer consumes exactly these |
| REQ-SWR-022 definitions | `writer/actions.action_block`, `_nested` | TC-SWR-024 | pass |
| REQ-SWR-023 parameters | `_parameter` | TC-SWR-025 | pass |
| REQ-SWR-024 flows | `_flow` | TC-SWR-026 | pass |
| REQ-SWR-025 usages | `action_block` | TC-SWR-027 | pass |
| REQ-SWR-026 performs | `perform_lines` | TC-SWR-028 | pass |
| REQ-SWR-027 performs in interfaces | `member_lines` | TC-SWR-029 | pass |
| REQ-SWR-028 order | `action_blocks`, `write_structure` | TC-SWR-030 | pass |
| REQ-SWR-029 collisions in actions | `_Collisions.actions` | TC-SWR-031 | pass for the text; usage against package-level definitions not covered (F-3) |
| REQ-WRT-007, REQ-STR-016..020 | writer plus `translate` | TC-WRT-007, TC-TRN-005 (golden), SMOKE-TRN-003 | pass (pilot ACCEPTED) |
| REQ-REF-004 (full) | `docs/deviations.md` | TC-REF-004 both tests | pass (pilot ACCEPTED) |

## 4. Code against architecture, contract and specification (check 4 and 6)
- Architecture: new modules `reader/actions.py` and `writer/actions.py` are sub-files of the existing parts (reader, writer); `reader/actions.py` depends on `snakeoil.model` and `reader.source` only, `writer/actions.py` on `model` and `writer.names`. No import without a flow in the model. The reader/structure pass reads action classes before parts and collects port features first (as the design says); the order in which `Host.problem` is called therefore differs from source order (c12 probe: line 23 reported before lines 20 and 21). No requirement demands source order of problems (REQ diagnostics: "reporting order"), so this is only Info (F-8).
- Contract IF-002 v3: provider and consumer match the text (see matrix). Old v1 and v2 models stay valid (new fields default).
- Security: the reader uses `ast` only; `perform(...)`, `flow(...)`, `x = X()`, decorators and `**{...}` arguments are never evaluated (no code ran in any probe). No subprocess, file or network use in the new code.
- Both directions, specified but missing: none of REQ-SRD-029..041 / REQ-SWR-022..029 unimplemented. Behaviour in the code that no requirement states: see F-5 and F-8 (decisions to add to the log's "Unspecified behavior" table, which has no slice 5 rows).
- D-1..D-9: the port's translation differs from the original `Flashlight Example.sysml` in these places: package name (D-4), `part def Context` instead of `part context` (D-1), camel case from snake case (D-2), action as `action def IlluminateRegion` plus `action illuminateRegion : IlluminateRegion;` (D-7), actions written before the parts and ports before performs (D-9), the four `succession flow` lines written after the nested actions instead of interleaved with them and the interface at the end of the part instead of between parts (covered only loosely by D-9: it speaks of ports and action classes before parts, not of the interface or flow position; Info), `private import ScalarValues::*;` added (every translation, REQ-SWR-002, not an action deviation), `out light: Light` spacing. Nothing else differs. D-8 (noqa) does not show in the SysML text.

## 5. Adversarial probes (own models, `translate`, then the real pilot)
About 60 models in the scratchpad (`p/a*.pyoil` ... `p/f*.pyoil`), each run through `snakeoil translate` and, when exit 0, `snakeoil.refcheck check`.
| Probe | Result |
|---|---|
| usage name with a capital first letter (`Region = Act()`, `ACT = Act()`) and a perform on it | exit 0; pilot REJECTED: `Couldn't resolve reference to Feature 'Region'` (F-1) |
| `perform(act.A, cmd=p.cmd, cmd=p.cmd)` (repeated keyword) | exit 0, both bindings written; pilot REJECTED (F-2) |
| `connect(..., perform=act.f, perform=act.f)` | exit 0, second keyword silently ignored (F-8) |
| usage name equal to an attribute def (`glow`) or to its own class (`act9 = act9()`) | exit 0; pilot ACCEPTED with warnings "Duplicate of other owned member name" (F-3) |
| `start`, `done`, `self` as action members or parameters | no reserved-name warning; pilot warns "Duplicate of inherited member name ... from Action" (F-4) |
| `Param[In, PartClass]` with a part class without scalar members | exit 0, pilot ACCEPTED, though REQ-SRD-031 and IF-002 say "attribute definition or unit type" (F-5); `Param[In, PortDefOrActionOrUndefined]`, `list[int]`, `X | None`: errors |
| keyword names as parameters, nested actions, flows, usages (`state`, `part`, `action`, `Flow`, `perform_`), connect with perform on a quoted usage | quoted correctly (`'state'`, `'part'`, `'flow'`), pilot ACCEPTED |
| perform before its port, before the usage statement, usage statement before the action class, action class after the parts | accepted, ports written first (D-9), pilot ACCEPTED |
| flow end that is a later nested action, three levels, non-parameter, one or three ends, `flow` assigned to non-name | errors (forward reference is an error: stricter than REQ-SRD-032, F-8) |
| flows `flow(A.p, A.p)` and duplicate performs of the same action | accepted, pilot ACCEPTED (with duplicate-name warnings for the duplicate perform); no spec statement (F-8) |
| `perform` inside an action class, `x = perform(...)`, `perform(...)` outside a part, usage in a function or an `if`, in a part body, annotated `c: Act = Act()`, decorated action class | error or warning naming the construct; decorated class and function-level usage ignored silently (existing rule for the top level) |
| action class inside a part class, part class inside an action class, action def named like a part def or an attribute def, two nested actions or members that camel-case to one name (`my_x`/`myX`/`MyX`, `State` and `state`) | error naming both (good) |
| empty action class, unit type as parameter type, docstring and comments in action classes | accepted, pilot ACCEPTED |
| default on a parameter (`l: Param[In, Cmd] = 3`) | no message, default ignored (F-8; same pattern as slice 4 F-7e) |
| an `in` parameter bound to an `out` port feature (no direction check against the feature, as REQ-SWR-026 says) | written with the parameter direction, pilot ACCEPTED |

## 6. Findings
Severity: Major = invalid output for a model the translator accepts; Minor = gap or missing check; Info = no wrong output.

**F-1 (Major, Phase 3 defect, REQ-SWR-025, REQ-SWR-026, REQ-SRD-034)** An action usage whose Python name starts with an upper-case letter or is all caps is declared in lower case but referenced as written.
Minimal model: header with `class Act(Action)` containing `class A(Action): p: In`, then `Region = Act()` and `class P(Part): class U(Part): perform(Region.A)`. `translate` exit 0, text `action region : Act;` but `perform Region.a;`; real pilot: REJECTED (`Couldn't resolve reference to Feature 'Region'`; `Must reference an action`). Same with `ACT` (`action aCT`, `perform ACT.a`). Cause: `writer/actions.action_block` names the usage with `action_usage_name` (always lower-case first), `perform_lines` and `interface_perform_line` use `lower_camel` (lowers only if an underscore was removed). Expected: the same function for declaration and every reference (perform with and without bindings, interface perform). Proposed regression test (unit, red first): usages `Region`, `ACT`, `Act_x` with a perform in a part and in an interface; every `perform X.` name appears as an `action X` name in the text; large: ACCEPTED.

**F-2 (Minor, Phase 3, REQ-SRD-038)** A repeated keyword in a perform (`perform(act.A, cmd=p.cmd, cmd=p.cmd)`) gives two bindings, exit 0, pilot REJECTED ("Redefining feature must have a compatible direction"). The source is invalid Python (the interpreter refuses it), the reader never compiles, so it passes. Expected: error naming the parameter and the line. Same family: a second `perform=` in `connect` is ignored silently (F-8).

**F-3 (Minor, Phase 2 and 3, REQ-SWR-029)** The collision check of action usages covers only usages against each other. A usage with the name of an attribute, port, part or action definition (`glow = G()` with `class glow(Attribute)`, or `act9 = act9()` that rebinds its own class) gives exit 0 and a package with two members of one name; the pilot ACCEPTED with "Duplicate of other owned member name" warnings and the model is wrong. Brief item 2: definition against definition is checked (action def against part def or port def: error, probes c08 and c10), usage against definition is not. Fix the requirement (usages share the package namespace) and the check, regression test with `glow`.

**F-4 (Minor, Phase 2, REQ-SWR-012)** No reserved-name warning for members of an action definition (`start`, `done`, `self` as parameters, nested actions or flows). The pilot reports "Duplicate of inherited member name 'start' from Action". Part members warn, nested part members warn since the slice 4 fixes. Decide: extend REQ-SWR-012 to action members or document. Regression test when decided.

**F-5 (Minor, Phase 2: behaviour beyond the text)** A parameter type may be a part class (and the scalar types; the latter plausibly intended): `in a : PP;` is written and the pilot accepts. REQ-SRD-031 and IF-002 v3 say "an attribute definition or unit type of the model". Either extend the requirement or reject part types.

**F-6 (Minor, process and Phase 2)** (a) `trace_check.py`: TC-LIB-018, TC-SRD-030..041 and TC-SWR-024..029 are in no `Applies to:` line of `test-requirements.md` (TR-SL5-001..003 cover only TC-LIB-019..021, TC-RDR-012, TC-WRT-007, TC-TRN-005, SMOKE-TRN-003, TC-REF-004); brief item 8 expected all slice 5 TC ids covered (the unit-level checks need the same "fast checks use stand-ins" TR as the slice 4 line). (b) REQ-SRD-041 has no `satisfy` link in `architecture.sysml`. (c) `specification.sysml` is a stale mirror (`model_sync.py --check`; run `--write`). (d) PRT-09 reported stale by `req_prototype_tests.py` after the requirement changes of 2026-11-27: re-run that test only.

**F-7 (Minor, docs)** Documents disagree with the code state. `specs/snakeoil/deployment/current-state.md`: header says "slices 1 to 4 implemented (T-01 to T-23)", date 2026-11-24, "slices 3 and 4 not yet [verified]", while its body lists slice 5 and real runs on 2026-11-27; no commit is named, so it cannot be matched to the verified commit 6697b96. `prototype/status.md` row for slice 5 still says "the staged checks run from temporary copies until the owner installs them" (installed in 98bcec7). `handover.md` still says the protected checks are staged and not installed. `docs/deviations.md` is consistent with the code (D-7 to D-9 match what I saw; D-3 correctly points to them). The deviations table does not mention the position of flows and the interface in the output (Info, see section 4).

**F-8 (Info, Phase 2: unspecified behaviour; add to the log's table or specify)** Behaviour only in the code: a flow end must name a nested action that comes before the flow (error with a message "no nested action before the flow"; REQ-SRD-032 is silent about order); a second `perform=` keyword of `connect` is ignored silently; `flow(A.p, A.p)` and the same perform twice are accepted; defaults on parameters are ignored without message; a flow with a non-attribute end reports its error twice (`flow(A, B)`); the order of problems follows the reading passes (action classes and port definitions first), not the source order; the implementation log's "Unspecified behavior" table has no slice 5 rows. Also: no `tests/unit/` regression tests were added for edge cases of slice 5 (all checks are the staged acceptance tests), so none of F-1..F-5 is pinned.

**O-1 (outside the scope, existing since slice 2, for the owner)** A scalar part member without an attribute form (`class PP(Part): q: float`, also with `= 1.0`) is written `part q : Real;` and the pilot REJECTS ("An occurrence, item or part must be typed by occurrence definitions"). Reproduced on the tree before slice 5 (`dee988b`), so not a regression of this slice. The attribute form `attribute[float]` is the documented one; the reader should report a bare scalar member as an error instead of writing a part usage. Needs a decision in Phase 2.

## 7. Other checks
- Fixed and open: not applicable (no `binding.yaml` change). Requirements remain `Draft`; status updates are for Phase 5. No Status line was touched by me.
- Deferred items: none opened or closed.
- Documentation: the Flashlight port header names D-1, D-2, D-4, D-5, D-7, D-8 and the order of ports and actions (D-9 in substance); `docs/deviations.md` has D-1..D-9. No README change for the new forms (not required by the plan). Examples run (the look-alike and the port translate and are ACCEPTED).
- Quality evidence (M32): functional suitability by the staged checks plus both pilot runs; reliability and security by the probes (no traceback in about 60 inputs, nothing executed); maintainability: ruff C901 limit 10 and format clean, strict mypy clean; performance, compatibility, interaction: not now (no bound for this slice).
- Usability (CLI): every faulty input ended with a message naming construct, name and line, and exit 1; the silent or misleading cases are in F-2, F-3, F-8.

## 8. Notes for the team
- `prototype-tests.yaml` declares only PRT-09; PRT-01..08 are to be pasted by the owner from `prototype/proposed-prototype-tests-prt01-08.yaml`. This is a note, not a finding against the code; until then `req_prototype_tests.py` warns "no prototype test and no waiver" for older requirements.
- The Flashlight port stays untracked in `third_party/omg-ports/` (EPL-2.0), so TC-REF-004 skips on a machine that does not have it; stage 4 evidence depends on this machine (pinned pilot 2026-09.1, podman 5.x).
- GL4 (CORPUS agreement) remains an owner step. Slice 6 (Snake) is not started.
- Whether part types as parameter types (F-5) and the reserved names of action members (F-4) are wanted is the owner's decision.
