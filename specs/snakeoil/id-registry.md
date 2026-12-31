# ID registry

Which numbers of the numbered series (amendments, tasks, validation criteria, requirements, tests, ...) are taken or reserved. Goals work on branches side by side, so a number that is free on one branch may be taken on another (found on 2026-12-31: A-99 and T-95 to T-104 of G-CONNECT.LINK clashed with G-REDEFINE and G-BEHAVIOR.EFFECT).

## Rules
1. Before you take a number, run `tools/id_scan.sh` in any checkout. It reads **all local and remote branches** and prints the highest used number per series. Take the next one above the highest, not above what your own branch shows.
2. Write the number into the **Reserved** table below and commit that change to `main` (a small commit of its own, by path) before you use it. A reservation that is not on `main` protects nobody.
3. A range is reserved for a plan (for example the tasks of a goal), so the plan is numbered once.
4. When the work is merged, the row moves to **Taken** (only the highest number per series is kept there; the scan finds the rest).
5. A number is never reused or renumbered after it is signed, approved or merged. A clash that is found before that is solved by moving the younger work, and the move is logged in `implementation-log.md`.
6. Where a series is bound to a branch (`REQ-<node prefix>`, `TC-<prefix>`, `TR-<prefix>`) the owner of the prefix is the goal that created it; another goal asks that goal's branch first.

## Taken (highest number seen on any branch, 2026-12-31)
| Series | Highest | Where | Next free |
|---|---|---|---|
| A (amendments) | A-103 | `goal/behavior.effect` | A-104 |
| T (tasks) | T-105 | `goal/behavior.effect` | T-106 |
| VAL | VAL-008 | `goal/behavior.effect` | VAL-009 |
| HR | HR-036 | `goal/behavior.effect` | HR-037 (HR-022 to 029 are G-CONNECT.LINK's, the gap on purpose) |
| FB | FB-09 | `main` | FB-10 |
| KI | KI-04 | `main` | KI-05 |
| REQ-EFF | REQ-EFF-048 | `goal/behavior.effect` | REQ-EFF-049 |
| REQ-SYN, REQ-STR, REQ-DGN, REQ-LIB, REQ-SRD, REQ-SWR | 090, 058, 070, 047, 145, 078 | `goal/connect.link` | the next one |
| TC-CON, TR-CON | 069 and 025 | `goal/connect.link` | the next one |

`tools/id_scan.sh` gives the full list; this table is only the state at the date above.

## Reserved
| Series | Numbers | Owner (goal, branch) | Since | Note |
|---|---|---|---|---|
| A | A-104 | G-CONNECT.LINK, `goal/connect.link` | 2026-12-31 | was A-99 (connect between values); A-99 is G-REDEFINE's |
| T | T-106 to T-115 | G-CONNECT.LINK, `goal/connect.link` | 2026-12-31 | were T-95 to T-104; T-95 to T-104 belong to G-REDEFINE and G-BEHAVIOR.EFFECT, T-105 to EFFECT |
| VAL | VAL-009 | G-CONNECT.LINK, `goal/connect.link` | 2026-12-31 | was VAL-007; VAL-007 and VAL-008 are G-BEHAVIOR.EFFECT's |

The documents of `goal/connect.link` carry the new numbers since 2026-12-31 (log: `implementation-log.md`, "Renumbering of G-CONNECT.LINK").

## Known limits
- The scan looks at `specs`, `tests` and `src` and finds any text that looks like an ID, also one in a sentence about another series; it can therefore report a number too high, never too low. A wrong high number is cleaned here by hand.
- Branches that exist only on another machine are not seen.
