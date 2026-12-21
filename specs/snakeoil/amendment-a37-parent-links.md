# Amendment A-37 (proposed 2026-12-20): parent links of the requirement tree

Draft for maldun.

## Finding
`decomp-check` (rule 7 of the `decomposition` skill, requirement tree) reports 12 errors, all from A-29 to A-36:
- REQ-SWR-063 to 067 (N-3.1) name a top-level requirement as parent (REQ-STR-041 to 043), and no requirement of N-3, one level up, stands between them.
- REQ-STR-041 to 043 are therefore refined in no child of N-0 and carry no `Whole-node` reason.
- REQ-REF-011 to 014 (top level) are refined in no child of N-0 and carry no `Whole-node` reason either.

## Proposal
The same pattern as REQ-WRT-009 to 011 and REQ-STR-0xx before: one requirement of the node one level up for each.
- New in N-3 (Writer, level high, Draft): REQ-WRT-012 (members of a usage context, parent REQ-STR-041), REQ-WRT-013 (order of the model file, parent REQ-STR-042), REQ-WRT-014 (no hidden names, parent REQ-STR-043). Texts as the top-level ones, subject Writer; they reuse the checks of their parents (no new test).
- Changed in N-3.1: the `Parent:` line of REQ-SWR-063, 064 (now REQ-WRT-012), 065 (REQ-WRT-013), 066, 067 (REQ-WRT-014). Their texts, status and checks are unchanged.
- New in N-5 (ReferenceCheck, level high, Draft): REQ-CHK-012 (the model comparison reports changes, parent REQ-REF-012), with the checks of REQ-REF-012.
- Changed at the top: REQ-REF-011, 013 and 014 get a `Whole-node:` reason, as REQ-REF-010 has: they compare or accept the output of reader and writer together, so no single child can decide them. `decomposition.yaml` lists the three in `decides` of integration step 6 of N-0 (staged, protected).
- The model has a `satisfy` link for each of the four new requirements (`architecture.sysml`).
- New requirement items are Draft. The Status lines of the changed Approved items (REQ-SWR-063 to 067, REQ-REF-011, 013, 014) are not touched, as in A-13 to A-17; the review log will show them as changed since review.

## Behaviour that changes
None in code or checks. `decomp-check` goes from 12 requirement errors to 0 (14 warnings stay: K1 `code:` paths and the three border interfaces). `trace_check` 0 errors; four warnings more (no `req` marker for the four new requirements, as for REQ-SYN-012 to 042).

## Needs maldun
Install `decomposition.yaml`, regenerate the mirror and run the checks with one line:
`bash specs/snakeoil/staging/a37/install-a37.sh`. Then review the changed requirement files, approve the four new items (`M-x requirement-approve-drafts`) and commit.

## Open question
REQ-REF-012 and REQ-CHK-012 describe the model comparison. If you see the comparison tool (`tools/model_compare.py`) as part of the development environment (N-6) and not of the reference check (N-5), REQ-CHK-012 belongs to N-6.

- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-20
