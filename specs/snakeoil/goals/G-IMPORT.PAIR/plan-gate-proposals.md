# Plan gate proposals: G-IMPORT.PAIR

Sign with: M-x requirement-sign

Four drafts of the agent for maldun to decide. Nothing here is in force. After signing, the agent copies sections 1 to 3 to their places; section 4 is a script for maldun. To decide otherwise, change the text or say so before signing.

## 1. Validation criterion

Replaces `VAL-nnn` in the exit criterion of the goal, and is added to the table in `test-spec.md`.

| ID | Criterion | How we check | Who | Agreement |
|---|---|---|---|---|
| VAL-006 | A person can split a model of their own into two files, and the results say where each definition comes from | maldun writes two files that are not one of the examples, one using a part and a value type of the other; translates them, reads both results and has the pilot check them together; changes a definition in the imported file and translates again; then makes two mistakes on purpose (a wrong name, a missing file) and judges whether each message is enough to correct them without reading the documentation | maldun | descriptive |

VAL-005 is postponed until maldun is at home with the syntax. The same can be decided for VAL-006; it stays in the exit criterion either way.

## 2. Prototype tests: waivers

`req_prototype_tests.py` lists all 25 requirements as neither tested nor waived. A prototype was built (round 04), and the protected tests now say more than a prototype test would. Proposal: waive them, with these reasons.

| Requirements | Proposed reason |
|---|---|
| REQ-IMP-001 to 013, 015 to 017, 020 to 022 | tried: prototype round 04; TC-IMP of the requirement green on the prototype code (2026-12-27) |
| REQ-IMP-023, 024 | tried: prototype round 04; TC-IMP-023, 024 green, and the pilot accepts the example pair together (TC-IMP-026, 2026-12-27) |
| REQ-IMP-018, 019 | tried in a throwaway copy (2026-12-27): comparing definitions turns TC-IMP-018 and 019 green, and the pilot accepts the result of TC-IMP-019 |
| REQ-IMP-025 | tried in a throwaway copy (2026-12-27): the names are refused; two messages were still to be written |
| REQ-IMP-014 | trivial: the forms are refused today, only the words change |

## 3. Shared requirements: freeze them for G-IMPORT

All 25 requirements are derived from FR-14, FR-17, FR-19 or NFR-8. The other five subgoals of G-IMPORT work on the same items, so `goal_check.py` asks to freeze them: 50 errors. Frozen means that a later subgoal changes such a requirement only by a joint amendment.

**Proposal: freeze 24, all but REQ-IMP-014.**
- They get `Frozen: G-IMPORT` and a row in the table of `goals/G-IMPORT/goal.md`. The later examples build on exactly these rules. Tried in a copy: the errors go away, and the share of fixed requirements stays at 34 %.
- REQ-IMP-014 stays open and unfrozen, because G-IMPORT.HIDING and G-IMPORT.PACKAGES take their forms out of it. Its 2 errors are accepted until then.
- REQ-IMP-007 (only the folder of the model is searched) will need such an amendment in G-IMPORT.PACKAGES.

The alternative is maldun's decision for G-CONNECT: leave it until the next subgoal is planned, and accept 50 errors. There the requirements were already frozen for G-MVP; here that obstacle does not exist.

With the signature maldun also agrees to G-IMPORT.PAIR as a subgoal; the agent writes its row in the Agreement table of `goals/G-IMPORT/goal.md`. The other five subgoals stay unagreed until each is planned.

## 4. The node of `model_set.py` and `module_names.py`

Both belong to no node in `decomposition.yaml`. Proposal: N-0, next to `translate.py`, which uses them. Tried in a copy: `node-borders` has no error. The file is protected, so maldun runs, from the root of the worktree:

`bash specs/snakeoil/staging/import-pair-nodes/install.sh`

Also without a node, but not from this goal: `constants.py`, `file_limits.py`, `limits_calls.py`, `overlay/`.

Decided by: Mal'Dun Finsterschreck
Date: 2026-12-27
