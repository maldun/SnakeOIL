# Prototype run 06: G-OVERLAY.RULES

Sign with: M-x requirement-sign

**Kind:** prototype
**Authorized by:** Mal'Dun Finsterschreck
**Date:** 2026-12-22
**Level:** MVP
**Scope:** G-OVERLAY.RULES: NFR-13, NFR-2, NFR-3, NFR-7, NFR-9, FR-13; FR-25 keeps working
**Budget:** one agent session; the run stops there and reports
**Worktree:** .claude/worktrees/prototype-overlay
**Branch:** prototype/overlay (continues round 05)

## What the agent may do
- Work only inside the worktree; build the smallest version that fulfils the three outcomes of the goal, end to end: the sensor model still gives its plain model, and a model that tries something forbidden is stopped with the place, with nothing written and nothing outside changed.
- Try first how the code of a model is separated from the machine (R-17), at least two ways, and report which one holds and where it fails.
- Run Python code of models that the agent or maldun wrote for this run, and of no others.
- Write hostile test models, under the conditions below. Write spec drafts (`Status: Draft`).

## What the agent may not do
- Let a hostile test reach anything real: it deletes or changes only files that the test made in a temporary folder, reads only a marker file made for it, and connects only to a listener the test started on this machine. This holds also while the protection is expected to work.
- Change the top-level spec (only propose), touch the product code of the main working tree, change protected material, install software or change settings of the machine, run models or data from elsewhere, or present the result as verified, approved or secure.

## Stop rules
Stop at the budget, when an outcome looks unreachable, or when something not allowed above is needed. Write the report either way.

## Assumptions for this run (change them before signing)
| ID | Question | Assumed |
|---|---|---|
| ASM-A | Which places may the code of a model read (rule 2)? Nothing names them today | the folder of the model and what Python itself needs; nothing else |
| ASM-B | Which systems? | Linux only; another system refuses to run the overlay rather than run it unprotected |
| ASM-C | Time and chance (rule 4) | try to stop them; report honestly what cannot be stopped, and propose new wording if needed |
| ASM-D | `--pdb` and `breakpoint()` | must still work; if they cannot be had safely, report it |
| ASM-E | Limits on memory and running time | not one of the six rules; note what was seen, build nothing |

## TLS fingerprint (the protected part)
| Fingerprint | Reason | Decided by | Date |
|---|---|---|---|
| 978ad5f78f01 | state this run starts from (see Authorized by above) | – | 2026-12-22 |
| d4bad4f25cb8 | NFR-2 and NFR-13 adopted after the round 06 validation; FR-2 and FR-24 new texts; FR-28 added   | Mal'Dun Finsterschreck | 2026-12-23 |

## Validation plan
maldun goes through the results step by step with the agent: the sensor model, then one hostile model per forbidden act with the message and the proof that nothing changed, then the same model twice and in two folders, then an outdated and a hand-edited plain model. Verdicts go into `validation.md`, one row per top-level item in scope.
