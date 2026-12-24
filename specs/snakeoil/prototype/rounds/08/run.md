# Prototype run 08: G-CHECK.NEWTON

Sign with: M-x requirement-sign

Drafted by the agent on 2026-12-24. `tls-addendum-model-checking.md` is approved and merged.

**Kind:** prototype
**Authorized by:** Mal'Dun Finsterschreck
**Date:** 2026-12-24
**Level:** MVP
**Scope:** G-CHECK.NEWTON, outcomes OC-2 to OC-6: FR-28, FR-13, NFR-3, NFR-14
**Budget:** one agent session (Sonnet); the run stops there and reports
**Worktree:** .claude/worktrees/prototype-newton
**Branch:** prototype/newton (from goal/check.newton)

## What the agent may do
- Work only inside the worktree. Join the present pieces (`prototype/iteration/`, `prototype/newton/`, `prototype/prover-model/lean415/`) to one command that checks the one example with its proofs.
- Show for each claim: proved or not and why, what was assumed, that it holds for exact numbers, and with which prover and version it was checked. Show the table for rounding (2, 3 and 20 000 000 000). Check first whether the assumptions can be met.
- Use Lean 4.15 with its Mathlib, and z3. Run proof files only in the closed box. Write spec drafts (`Status: Draft`).

## What the agent may not do
- Let a hostile proof reach anything real: it reads only a marker file made for the test, changes only files in a temporary folder and connects only to a listener the test started on this machine.
- Change the top-level spec (only propose), touch product code or protected material, install software, change settings of the machine, ask a language model for proofs, or present the result as verified, approved or secure.

## Stop rules
Stop at the budget, when an outcome looks unreachable, or when something not allowed above is needed. Write the report either way.

## Assumptions for this run (change them before signing)
| ID | Question | Assumed |
|---|---|---|
| ASM-A | Does it translate to SysML as well (OC-1)? | no; the form by hand is enough, translation comes in Implement |
| ASM-B | How does the output get its name? | in the prototype by a mark on the method; the mark is a proposal, not a decision |
| ASM-C | Where does the proof lie? | beside the model, with the same name and another ending |
| ASM-D | Second prover (Rocq)? | not in this run |

## TLS fingerprint (the protected part)
| Fingerprint | Reason | Decided by | Date |
|---|---|---|---|
| ea6493d8ccc1 | state this run starts from, with NFR-14 (see Authorized by above) | – | 2026-12-24 |

## Validation plan
maldun goes through it step by step with the agent: the good model; one changed formula; a proof with a gap; a proof that tries to do harm; assumptions nobody can meet; an accuracy that is not reached; the table for rounding. Verdicts go into `validation.md`, one row per top-level item in scope.
