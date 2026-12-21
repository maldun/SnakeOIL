#!/usr/bin/env python3
"""A-50: the goal records of G-MVP describe the work as it was done (M-4). Idempotent."""
import sys
from pathlib import Path

G = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("specs/snakeoil/goals")
NOTE = "worked in the line of G-MVP (`goal/mvp`), no branch of its own; verified with the whole goal (`verification-report-g-mvp-4.md`); merged with G-MVP (A-50)"


def edit(code, pairs):
    path = G / code / "goal.md"
    text = path.read_text(encoding="utf-8")
    if "(A-50)" in text:
        print(f"{code}: already changed")
        return
    for old, new in pairs:
        if text.count(old) != 1:
            sys.exit(f"{code}: expected once, found {text.count(old)}: {old[:70]}")
        text = text.replace(old, new)
    path.write_text(text, encoding="utf-8")
    print(f"{code}: changed")


def subgoal_rows(plan_text):
    return [
        (f"| Plan | {plan_text[0]} | {plan_text[1]} |", f"| Plan | done | {NOTE} |"),
        ("| Implement | open | |", f"| Implement | done | {NOTE} |"),
        ("| Verify | open | |", f"| Verify | done | {NOTE} |"),
        ("| Commit | open | |", "| Commit | in progress | to be merged with G-MVP into main; no branch `goal/mvp.%s` was made, the work is on `goal/mvp` (A-50) |"),
    ]


corpus = subgoal_rows(("open", "starts after G-MVP.CORE"))
corpus[3] = (corpus[3][0], corpus[3][1] % "corpus")
snake = subgoal_rows(("in progress", ""))
snake[0] = ("| Plan | in progress | |", snake[0][1])
snake[3] = (snake[3][0], snake[3][1] % "snake")

edit("G-MVP.CORPUS", [("- Status: Proposed", "- Status: Agreed")] + corpus)
edit("G-MVP.SNAKE", snake)
edit(
    "G-MVP.CORE",
    [
        (
            "goal/mvp is not merged into main (368 commits ahead); `merge-request-g-mvp.md` and `release-notes-v0.1.0.md` are stale; the goal's own Commit follows the whole-goal verification |",
            "goal/mvp is not merged into main; the merge request and the release notes are drafted (`merge-request-g-mvp.md`, `release-notes-v0.1.0.md`); CORE, SNAKE and CORPUS are merged with G-MVP (A-50) |",
        )
    ],
)
edit(
    "G-MVP",
    [
        (
            "| Plan | in progress | G-MVP.CORE: done (slices 1 to 9, amendments A-01 to A-42); G-MVP.SNAKE: in progress (the Snake example came with A-33); G-MVP.CORPUS: starts after G-MVP.CORE, split agreed 2026-12-20 |",
            "| Plan | done | G-MVP.CORE, G-MVP.SNAKE and G-MVP.CORPUS: done (slices 1 to 9, amendments A-01 to A-50); the Snake example came with A-33; the three subgoals were worked in one line, `goal/mvp` (A-50) |",
        ),
        (
            "| Implement | in progress | G-MVP.CORE: done (T-01 to T-51, amendments A-01 to A-42); G-MVP.SNAKE and G-MVP.CORPUS: open |",
            "| Implement | done | G-MVP.CORE, G-MVP.SNAKE and G-MVP.CORPUS: done (T-01 to T-51 and the amendments); the six further examples and the Snake model translate (A-50) |",
        ),
        (
            "| Commit | open | nothing is merged into main: goal/mvp is 368 commits ahead of main; the merge follows the verification of the whole goal |",
            "| Commit | in progress | nothing is merged into main yet; `merge-request-g-mvp.md` and `release-notes-v0.1.0.md` are drafted; `Accepted by` of the four goals is signed by maldun at the merge (A-50) |",
        ),
        ("| G-MVP.CORE | Stefan Reiterer | 2026-11-16 |", "| G-MVP.CORE | Mal'Dun Finsterschreck | 2026-11-16 |"),
        ("| G-MVP.SNAKE | Stefan Reiterer | 2026-11-16 |", "| G-MVP.SNAKE | Mal'Dun Finsterschreck | 2026-11-16 |"),
        ("| G-MVP.CORPUS | [x] Mal'Dun Finsterschreck | 2026-12-20 |", "| G-MVP.CORPUS | Mal'Dun Finsterschreck | 2026-12-20 |"),
    ],
)
