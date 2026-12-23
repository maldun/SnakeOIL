# Prototype validation: G-BEHAVIOR.DEMAND, round 07

Sign with: M-x requirement-sign

**Validated by:** Mal'Dun Finsterschreck
**Date:** 2026-12-23

Prototype state: branch `prototype/demand` · Where it runs: worktree `.claude/worktrees/prototype-demand`; steps in `start-here.md`

## Outcomes
| Item | What the user tries | What was observed | Result (met / partly / not met / not tried) | Finding |
|---|---|---|---|---|
| OC-1 | `forms`: the same demand short and long | |met | |
| OC-2 | `clock`: requirement R2 with several conditions and cases | |met | |
| OC-3 | `clock`: R3 and R4 as versions, pilot check | |met | |
| OC-4 | `mistakes`: nothing demanded, ending forgotten, value misspelt | |met | |
| OC-5 | `typo` with mypy | |met |only found by mypy, but it's ok that's why we have several checkers |
| OC-6 | the existing examples | |met | show a warning now, but that is under current rules ok |
| OC-7 | `clock`: the helpers `third` (unsafe) and `half` | |met | |

## Beyond the outcomes
- 

## What this changes
| Finding | Goes to | Change |
|---|---|---|
