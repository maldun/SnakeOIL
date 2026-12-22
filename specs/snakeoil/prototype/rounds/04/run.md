# Prototype run 04: G-IMPORT.PAIR

Sign with: M-x requirement-sign

**Kind:** prototype
**Authorized by:** maldun (answered in chat; recorded by the agent at their request)
**Date:** 2026-12-22
**Level:** MVP
**Scope:** G-IMPORT.PAIR: FR-14, FR-17 (same folder only), FR-19, FR-23, NFR-8
**Budget:** one agent session; the run stops there and reports
**Worktree:** ../SnakeOIL-prototype-import
**Branch:** prototype/import

## What the agent may do
- Work only inside the worktree; build the smallest version that fulfils the outcomes in scope, end to end: the engine/car pair translates, the OMG pilot accepts both results together, every failure case stops with file, line and reason, names through a module work.
- Change reader, translator, command line and reference check there, split into modules where that keeps rework local, and write spec drafts (`Status: Draft`).

## What the agent may not do
- Change the top-level spec (only propose), touch the product code of the main working tree, change protected material, or present the result as verified or approved.

## Stop rules
Stop at the budget, when an outcome looks unreachable, or when something not allowed above is needed. Write the report either way.

## TLS fingerprint (the protected part)
| Fingerprint  | Reason                                                                   | Decided by |       Date |
|--------------|--------------------------------------------------------------------------|------------|------------|
| c64652edba27 | run authorized (see Authorized by above)                                 | –          | 2026-12-22 |
| 342c5e506a4f | FR-15 has a new text (public unless private), approved by maldun in chat | [x] Mal'Dun Finsterschreck | 2026-12-22 |

## Validation plan
maldun tries the prototype with `validation.md` (one row per top-level item in scope). Findings go to the next run or to Plan.
