# Prototype run 07: G-BEHAVIOR.DEMAND

Sign with: M-x requirement-sign

**Kind:** prototype
**Authorized by:** Mal'Dun Finsterschreck
**Date:** 2026-12-23
**Level:** MVP
**Scope:** G-BEHAVIOR.DEMAND, outcomes OC-1 to OC-7: FR-4, FR-13, FR-21
**Budget:** one agent session; the run stops there and reports
**Worktree:** .claude/worktrees/prototype-demand
**Branch:** prototype/demand (from goal/behavior.demand)

## What the agent may do
- Work only inside the worktree. Build the smallest version that takes a model file to SysML: a requirement function, a requirement class with `assert`, `if`, values and a version, the `unsafe` mark, the warnings and the errors.
- Check the output with the pilot and the models with strict mypy and ruff.
- Start from the requirements approved in Plan; where one turns out wrong, unclear or not worth fixing, say so in the report and go on with what works. Write spec drafts (`Status: Draft`).

## What the agent may not do
- Change the top-level spec (only propose), change an approved requirement, touch the goal's line of work or protected material, install software or change settings of the machine, or present the result as verified or approved.

## Stop rules
Stop at the budget, when an outcome looks unreachable, or when something not allowed above is needed. Write the report either way.

## TLS fingerprint (the protected part)
| Fingerprint | Reason | Decided by | Date |
|---|---|---|---|
| d4bad4f25cb8 | run authorized (signed by Authorized by above) | – | 2026-12-23 |

## Validation plan
maldun tries the example models step by step with the agent: each outcome OC-1 to OC-7 as a model file, its SysML or its message. maldun may also write a model of their own. Verdicts go into `validation.md`, one row per top-level item in scope. The findings go to Plan, where the requirements are confirmed or amended, the binding map is decided and the test spec written.
