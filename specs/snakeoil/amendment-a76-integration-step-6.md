# Amendment A-76: the demand requirements at integration step 6 (G-BEHAVIOR.DEMAND)

Sign with: M-x requirement-sign

Status: Approved

Source: `verification-report-g-behavior-demand.md`, P-9, and the follow-up of A-75. **The change is already in the file:** maldun ran the follow-up script on 2026-12-24 (`c81a7c9`). This amendment gives the change of the protected file its number and decision; signing changes nothing further in it.

## Why
A-75 gave 23 requirements the line `Whole-node: [...] decided on the whole translator at integration step 6 of N-0`. `decomposition.yaml` lists for each step which of these requirements it decides. Without the entry the two contradict each other, and the decomposition check reports 23 errors. A-75 did not name this file.

## Change in `decomposition.yaml`, integration of N-0, step 6 (child N-3), `decides`
- Today (before `c81a7c9`): 26 requirements, among them REQ-DGN-006 and REQ-DGN-007.
- Proposed (as installed): these 23 are added:
  - REQ-SYN-045 to 050, 061 and 063
  - REQ-DGN-008 to 012, 017 to 019 and 021 to 027

Nothing is removed. Nodes, interfaces, the order of the steps and the tests they name stay as they are.

## What decides them
Step 6 puts the real writer in, so from there on the whole translator can be checked. The 23 are checked by the acceptance tests that run the translate command (`test_translate_demand.py`, `test_translate_demand_problems.py`). The integration test of the step (TC-INT-007) does not cover them. The same holds for requirements already listed there, such as REQ-DGN-007 and REQ-REF-013.

## Effect
| Check | Before | After |
|---|---|---|
| Decomposition check | 20 errors before A-75; 23 with A-75 alone | 0 errors |
| Node borders | pass | pass |

No check is weakened. REQ-DGN-011 and REQ-DGN-025 to 027 have test cases that stay red until the fix task.

## If not accepted
The entry is taken out again, and the 23 requirements need a parent link from a child node instead of the `Whole-node:` line.

## Decision
- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-24
