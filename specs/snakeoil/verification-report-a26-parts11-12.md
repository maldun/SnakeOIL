# Verification report: A-26 parts 11 and 12 (2026-12-13)

Verified `b62fae7` (code of `56786e1` and `4f6a468`) by a session that had written neither.

**Verdict proposal: Verified with findings.** No blocker. The verdict is for maldun. This is a
focused check of the two diffs, not of A-26 as a whole (see `verification-report-a26-a27.md`).

## Checks on `b62fae7`
- 998 fast and 50 large checks pass (real pilot).
- Mutants of the changed lines, fast suite per mutant: 18, of which 15 killed and 3 survived.
- Probes of guard, repeated-base and type-parameter forms behave as parts 11 and 12 say.
- `ruff format --check` fails on the three protected slice 8 test files (known).

## Findings
| # | Severity | Finding |
|---|---|---|
| P-1 | medium | `trigger=` of a transition drops a default, `*a`, `**k` and keyword-only parameters without a message, and reads `lambda a, /, g:` with `g` as the subject, against REQ-SRD-051 (first parameter). Seen in part 12, not fixed there. |
| P-2 | low | No check fails if a definition that is no part class, with a repeated base, is read as a part (`structure.py`, `classify`). |
| P-3 | low | No check has a class inside an `async` function. |
| P-4 | low | No check has `--junitxml` as the last argument of `no_skips.py`. |

## After the report
The same session then fixed P-1 to P-4 (log "A-26, part 13"). Those changes are **not** verified
by a second session.
