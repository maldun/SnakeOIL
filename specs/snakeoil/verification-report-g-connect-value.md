# Verification report: G-CONNECT.VALUE (variants 1, 2 and the ports)

**Goal:** G-CONNECT.VALUE (subgoal of G-CONNECT), supervised
**Branch:** goal/connect.value @ `f6c04c7`   **Parent line of work:** goal/connect   **Plan baseline:** `plan-baseline-connect-value` (`c653f14`)
**Date:** 2026-12-26   **Reviewers:** maldun (human, not yet), Claude Opus 5.6 (AI; signs this report as the verifier; fresh session, did not implement)

Sign with: M-x requirement-sign

## Verdict
**Not verified.** Every planned check passes, but four faults outside the checks let a wrong model through or lose a statement (F-1 to F-4). Three need a fix (Phase 3), one needs an amendment first (A-84).

Proposed by: Claude Opus 5.6, 2026-12-26.

Approved by:

Scope: variant 3 (`assert_constraint`, OC-3) and formulas are not planned yet, so this report covers part of the goal. The goal cannot be closed with it.

## Findings
| # | Finding | Severity | Destination |
|---|---|---|---|
| F-1 | **Types with the same name from two files count as one.** `Speed(float)` of `motors.pyoil` bound to `Speed(str)` of `gears.pyoil`: exit code 0, no message. The same for two port definitions `P`, one `Out float`, one `In str`. The pilot warns on both lines ("Bound features should have conforming types"). Against REQ-DGN-035 and REQ-DGN-036 (both fixed). Cause: `support/value_types.py` and `_port_fault` compare bare names, `ModelSet.unit_bases` merges by bare name. | major | Phase 3 |
| F-2 | **The overlay loses a `bind` in building code without a message.** A class built in a function with `bind(Motor.speed, Gearbox.input_speed)` gives a plain model without the `bind`, exit code 0. Against NFR-3. With members that have values, or with a declared value, the overlay stops with an error, so only the class form is lost. Cause: `bind` is missing in `UNSEEN_CALLS` and `LANGUAGE_CALLS` (`overlay/constants.py`). | major | Phase 3, a task of its own (node of the overlay) |
| F-3 | **Ends written `Port[...]` or `@port` are not checked.** `bind(a.r, b.s)` with `r: Port[In, float]` and `s: Port[Out, str]`: exit code 0, no message; the pilot warns. Against OC-4 ("a port of another type or of the opposite direction"); no requirement covers these ports. In addition an own `Port[...]` port as an end is reported by ruff (F821), pyright and ty, against REQ-SYN-074. | major | Phase 2 (A-84), then Phase 3 |
| F-4 | **A member with `subsets(...)` or `redefines(...)` is accepted as an end, but the model does not run.** `main: Motor = subsets("motors")` with `bind(main.speed, other.speed)` translates; Python raises `AttributeError: 'NoneType' object has no attribute 'speed'`. Against REQ-SYN-073 (fixed). | major | Phase 3 |
| F-5 | REQ-LIB-042 (fixed) asks for a placeholder for every annotated name; an attribute with a default gives the default (`3.0`). An attribute named `usages` gives `{}`, because `Part.__init__` sets that name. | minor | wording: done, A-85; `usages`: Phase 3 |
| F-6 | REQ-DGN-034 (fixed) says any own port without a value is an error; by maldun's decision of 2026-12-26 `Port[...]` and `@port` stay usable. The text still says otherwise. | minor | Phase 2 (A-84) |
| F-7 | `contracts/IF-002-structure-model.md` still says "v11 planned by G-CONNECT.VALUE, not built". | minor | Phase 3 |
| F-8 | `bind(p, p)` with an own port without a value gives the message twice; T-69 asks for one message for each fault. | minor | backlog |
| F-9 | `bind(...)` is accepted if the file does not import it; Python then raises `NameError`. `connect` behaves the same since before this goal. | minor | backlog, for both |
| F-10 | Test gaps: 5 of 26 planted faults that no `test_connect_*` check notices and that matter: `bind(a, second=b)`; a `bind` of `float` with `int` in that order (only `int`, `float` is checked); a member named like a class; unit types that are imported through two files; the last declaration of an own port. Tried by hand, the first, second and fourth case behave correctly; the other two were not tried. | minor | Phase 3, unit tests with the fixes |
| F-11 | `decomp_check.py`: 17 requirements of this goal have no parent one level up or no `Whole-node:` mark. The baseline has the same errors, so they come from the plan. | minor | Phase 2 |

### Proposals for the fixes
- **F-1:** compare a definition together with the file it comes from. If that is too large for now: an error if two files give different definitions of the same name to one `bind`.
- **F-2:** add `bind` to both lists, with a regression test first.
- **F-3 and F-6:** maldun chose in chat (2026-12-26): both ends of a `bind` need the same port definition, and an own port as an end must use a `PortDef`; the overlay hides this later. Proposed as `amendment-a84-bound-ports-need-a-definition.md`. Found while preparing it: the pilot warns even for a correct `bind` of two different direct ports, because each gets a definition of its own; this also touches OC-6.
- **F-4:** report such an end like a member without a value; `Class.name` stays possible.

## The open points of the handover
| Point | Result |
|---|---|
| Same-named types or port definitions from different files | confirmed, F-1 |
| The overlay probably drops a `bind` | confirmed for the class form, F-2 |
| `bind(p, p)` gives its message twice | confirmed, F-8 |
| T-70 touched `model_set.py` and `support/imports.py` | read: needed so that types of imported parts keep their base; no interface changed. Accepted |
| REQ-LIB-042, default instead of placeholder | confirmed; an amendment of the wording is right, F-5 |
| REQ-DGN-034, `Port[...]` ends | wider than the wording, F-3 and F-6 |
| REQ-SRD-133, inherited members (T-65) | settled by A-83 |

## Automated checks
Run in a fresh clone of `f6c04c7` with the environment of the main checkout and links to `third_party`. Local, no CI. The log says "dirty" because of these links.

| Check | Result |
|---|---|
| Stages 0 and 1 (format, lint, types, pyright, ty, constants, complexity, node-borders, unit, accept, integrate) | all 11 pass; unit 640 passed |
| Stage 4 (unit-pilot, integrate-pilot, accept-pilot, smoke) | all 4 pass: 2, 13, 58 and 18 checks; `accept-pilot` and `unit-pilot` allow no skips (`tools/no_skips.py`) |
| Protected material against the baseline | tests/acceptance, helpers, smoke, integration, contracts, `stages.yaml`, `test-requirements.md`, `plausibility.yaml`, checker configurations: unchanged. `decomposition.yaml`: one line, `reader/connections.py`, by maldun's install script (`0673443`). `prototype-tests.yaml`: waivers signed by maldun (`a21eca3`) |
| skip or xfail in the checks of this goal | none |
| Amendment A-83 | approved by maldun; `2bc55c7` changes what the patch says, plus the mirror and the approval |
| `trace_check.py`, `test_doc_check.py` | errors, identical to the baseline (tests of the overlay and the imports); none from this goal |
| `goal_check.py --parent-ref goal/connect` | errors; those of G-CONNECT are the 325 unfrozen shared requirements that maldun accepted until LINK is planned, each in two lists. The requirements of the root node are unchanged since the baseline |
| `binding_check.py`, `refactor_check.py`, `agent_config_diff.py`, `req_lint.py` | no errors |
| `sysml_check.py` with the pilot parser | 0 errors, 0 warnings |
| `decomp_check.py` | errors, F-11 |
| Dependencies | lock file unchanged, no new import from outside |
| Security | no new process, file or network access in the diff; ruff `S` clean; a search of the diff for secrets finds nothing |
| **Not run** | gitleaks and semgrep (not installed), and with them vulture and bandit of `tool_env.sh`, which stops without gitleaks; pip-audit and the license check (lock file unchanged) |
| Example `irrigation.pyoil` | translates; pilot: accepted, no warning; read by `test_examples_checkers.py` |
| Planted faults (26, one at a time, in copies) | 20 found, 6 not found: 5 in F-10, 1 without effect (guard against circular general types) |

## Verification matrix
All checks ran in stage 1; TC-CON-011 and 012 also in stage 4.

| Requirement | Evidence | Result |
|---|---|---|
| REQ-SYN-065 to 072 | TC-CON-001 to 008, 025 | met |
| REQ-SYN-073 | TC-CON-009; tried by hand | **not met** for members with `subsets`/`redefines` (F-4) |
| REQ-SYN-074 | TC-CON-010, the example | met for the forms of the plan; not for own `Port[...]` ports (F-3) |
| REQ-STR-044 to 046 | TC-CON-011 to 013, 025 | met |
| REQ-DGN-031 to 033, 037 to 040 | TC-CON-014 to 016, 020 to 023 | met |
| REQ-DGN-034 | TC-CON-017 | met for typed ports; wording open (F-6) |
| REQ-DGN-035, 036 | TC-CON-018, 019; tried with two files | **not met** for same-named types of two files (F-1) |
| REQ-LIB-041 | TC-CON-001 | met |
| REQ-LIB-042 | TC-CON-009; tried by hand | met as worded by A-85, except for an attribute named `usages` (F-5) |
| REQ-SRD-020 (A-79), 131 to 134 | TC-CON-001, 003, 011, 012, 024, TC-SRD-020 | met |
| REQ-SWR-068, 069 | TC-CON-011, 012 | met; quoted names tried by hand, pilot accepts |

Test requirements TR-CON-001 to 011: met, read against the test code. The evidence that the checks fail without the change (TR-CON-001) is the recorded red run in the handover; it was not repeated.

## Outcome criteria
| OC | Result |
|---|---|
| OC-1, OC-2, OC-7 | hold |
| OC-6 | holds for typed ports; two different direct ports give a warning of the pilot (F-3) |
| OC-3 | not planned yet (variant 3) |
| OC-4 | does not hold in the cases F-1 and F-3 |
| OC-5 | holds for the forms of the plan; not in the case F-4 |
| OC-8 | holds for the four statements; the two of `Derivation Constraints` wait for formulas |

## Behavior that no requirement states
Read and found sensible; none needs a requirement before the merge: a name before the dot is first a member, then a class; `Ref` and `Many` members do not count for `Class.name`; `bool` and `int` are unrelated; names of `ScalarValues` count as the Python types; a nested part class may hold an end; one message about the definitions if ports differ in both.

## Accepted deviations
| Deviation | Reason | Accepted by |
|---|---|---|

## Notes for Phase 7
- VAL-005 and the relax checkpoint after slice 1 are open: a model of maldun's own.
- `connect` of two ports of the same direction or of different definitions gives no message, and the pilot accepts it too. No requirement asks for one; users may expect it, because `bind` checks both.
- `bind(a, motor.speed)` with an own attribute `a` says "is no value or port of a part member declared before". It could show the right form: `a: attribute[float] = motor.speed`.
