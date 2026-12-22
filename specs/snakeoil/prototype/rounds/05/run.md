# Prototype run 05: G-OVERLAY.BUILD

Sign with: M-x requirement-sign

**Kind:** prototype
**Authorized by:** Mal'Dun Finsterschreck
**Date:** 2026-12-22
**Level:** MVP
**Scope:** G-OVERLAY.BUILD: FR-25, FR-24 (the plain model is written and translated; names through a module as far as round 04 has them), FR-1, FR-2, FR-13, NFR-3
**Budget:** one agent session; the run stops there and reports
**Worktree:** ../SnakeOIL-prototype-overlay
**Branch:** prototype/overlay (starts from prototype/import, round 04)

## What the agent may do
- Work only inside the worktree; build the smallest version that fulfils the outcomes in scope, end to end: `sensors.pyoil` reads a data file with three sensors, the overlay writes `sensors.pure.pyoil` with three parts and three requirements with the finished numbers, the core translates it and the OMG pilot accepts the result.
- Try first how a finished rule is got out of running code (R-16), at least two ways, and report which one holds and where it fails.
- Run Python code of models that the agent or maldun wrote for this run, and of no others: the rules of NFR-13 are not enforced yet.
- Add a command for the overlay, let the core leave `.pure` out of the module name, and write spec drafts (`Status: Draft`).

## What the agent may not do
- Change the top-level spec (only propose), touch the product code of the main working tree, change protected material, run models or data from elsewhere, or present the result as verified or approved.

## Stop rules
Stop at the budget, when an outcome looks unreachable, or when something not allowed above is needed. Write the report either way.

## TLS fingerprint (the protected part)
| Fingerprint | Reason | Decided by | Date |
|---|---|---|---|
| 978ad5f78f01 | state this run starts from (see Authorized by above) | – | 2026-12-22 |

## Validation plan
maldun goes through the results step by step with the agent, as in round 04: the data file, the model, the plain model and the SysML, then a fourth sensor, then the wrong cases (code that fails, a rule that cannot be read back). Verdicts go into `validation.md`, one row per top-level item in scope.
