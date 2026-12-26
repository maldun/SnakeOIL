# Prototype report: G-BEHAVIOR.DEMAND, round 07

Branch `prototype/demand` (worktree `.claude/worktrees/prototype-demand`), from `75d1076`. TLS fingerprint `d4bad4f25cb8`. Run on 2026-12-23. Nothing here is verified.

## Question
Can a demand be written as plain Python and reach SysML v2 unchanged in meaning, with the forms the approved requirements describe?

## Hard requirements (top-level only)
"Met?" is the agent's own view; maldun judges in `validation.md`.

| Item | Outcome (short) | Met? |
|---|---|---|
| OC-1 | short and long form give the same result | yes: same subject, explanation and condition (`try/forms.pyoil`) |
| OC-2 | each condition on its own, with its case | yes (`try/clock.pyoil`, R2) |
| OC-3 | a stricter version is a version with the new limit, other tools accept it | yes, pilot ACCEPTED; two cases are accepted with warnings, see F-1 and F-2 |
| OC-4 | typical mistakes are told with place and reason, nothing written | yes (`try/mistakes.pyoil`) |
| OC-5 | a misspelt member is found without the translator | yes, mypy (`try/typo.pyoil`) |
| OC-6 | existing example models give the same result | partly: SysML unchanged; `examples/overlay_sensors` gets one new warning (F-3) |
| OC-7 | helpers are told as left out, unchecked ones as unchecked code | yes (`try/clock.pyoil`, `third`, `half`) |

## What was built
- `vocabulary.py`: `requirement` also marks functions; new mark `unsafe`.
- `reader/demand.py` (new): constraint bodies (`assert`, `if`, local names, `return True`) and constant values.
- `reader/requirements.py`: requirement functions, `self`, values, versions.
- `reader/structure.py`: warnings for functions left out; requirement functions and versions are left to the requirement reader.
- `model.py`: the fields of IF-006 version 2.
- `support/expressions.py`, `support/rendering.py`, `writer/requirements.py`: `if ? :`, value references, one block per condition, values with `default =`, `:>` and `:>>`.

## Findings
| ID | Finding | Proposal |
|---|---|---|
| F-1 | A value named like the constraint's parameter (`c = 3.0` with `c: Clock`) is written without complaint; the pilot accepts it with "Duplicate of other owned member name", and the condition is ambiguous | new requirement: an error |
| F-2 | A version may give a value of another type (`count = 4.5` over a whole number); pilot warning "Bound features should have conforming types" | new requirement: an error, or (as for float over int in RQR-057) a rule for it |
| F-3 | A top-level function without a mark now warns; `examples/overlay_sensors` has one (`build`), which is meant to run in the overlay | decide: keep the warning and mark it `unsafe`, or no warning in overlay models |
| F-4 | Values are folded in Python: `-True` and `1 or 2` were accepted by the first version and are now refused | say in RQR that operators take numbers or bools only |
| F-5 | The "no return True" message reads "the constraint 'constraint' must end with ..." and names no requirement | name the requirement |
| F-6 | mypy reports a misspelt member twice on a short-form demand (also "Returning Any") | none; both point at the line |
| F-7 | 11 existing tests fail: they expect the old behaviour (silent helper, no conditional, no local variable, no class assignment) | change them in the test spec; TC-SRD-028 and others are protected, so a staged change |

No approved requirement was found to be wrong. F-1, F-2 and F-4 are gaps.

## Assumptions and choices the prototype made
- The requirement reader and the structure reader each work out which classes are versions.
- A lambda as a class value keeps the old "unsupported statement" message.
- Versions of a requirement imported from another file were not tried (requirement classes cannot be imported today).
- `always` inside an `if` was not tried with the pilot.

## Modules (the agent's split) and specification written during the run
`reader/demand.py` for bodies and values; everything else in the existing modules. No specification text was written.

## Proposed TLS changes (the agent only proposes; the owner decides)
None.

## Prototype tests (run once here; the developer's carry-over decision below decides what happens)
| Test | What | Result |
|---|---|---|
| PRT-20 | `runs/prt-20-requirement-versions.sysml` with the pilot | ACCEPTED |
| PRT-21 | `runs/prt-21-version-bound-value.sysml` with the pilot | REJECTED, "Cannot override a binding feature value" (so versions need `default =`) |
| try | `forms`, `clock` with the pilot | ACCEPTED |
| tests | unit and acceptance without medium/large | 1338 passed, 11 failed (F-7) |

## State of the code against the project's standard
`ruff format`, mypy `--strict`, pyright and ty pass. `ruff check` reports 5 functions over complexity 8 (C901). Constants are not yet in constants modules; node borders, `constants_check.py` and `complexipy` were not judged. No tests were written for the new behaviour. Implement has to do all of this.

## Carry-over (the developer decides)
| Item (requirement, spec text, decision, code, scenario) | Where | Decision: adopt / adapt / drop / stand-in | Reason |
|---|---|---|---|
| Demand reading | `reader/demand.py`, `reader/requirements.py` | adapt | works; needs tests and lower function complexity |
| Warnings for functions left out | `reader/structure.py` | adopt | behaves as the amendments say |
| Model fields | `model.py` | adopt | match IF-006 version 2 |
| Writing | `support/`, `writer/requirements.py` | adapt | same code standard cleanup |
| Examples | `rounds/07/try/` | adopt | reusable as test inputs |
| F-1, F-2 (value named like the parameter; changed value type) | requirements | adopt | new requirements, both errors |
| F-3 (`build` warning) | reader | drop | accepted in validation, OC-6 |
| F-4 (operators take numbers or bools only) | requirements | adopt | already built |
| F-5 (message does not name the requirement) | requirements | adopt | small fix |
| F-7 (11 tests expect the old behaviour) | test spec | adopt | change them; protected ones as a staged change |

<!-- The person signs below (requirement-sign fills both lines); the agent leaves them empty. -->
**Decided by:** Mal'Dun Finsterschreck
**Date:** 2026-12-23

## Effect on the TLS
None seen. G-BEHAVIOR.DEMAND needs no split because of this run.
