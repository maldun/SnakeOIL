# Handover after the verification of slice 8 (G-MVP.CORPUS)

> Superseded by `handover.md` ("Seventh session", 2026-11-30): F-1 to F-4, F-6, F-7, F-9, F-10 are fixed; the docstring part of F-3 is A-21 / T-43.

Written 2026-11-30 for a fresh session. Branch `goal/mvp`. Verified commit `4869586`; the report is `d4b93c6` (`specs/snakeoil/verification-report-slice8.md`, read it first). Use the nickname "maldun" for the owner. Scratch files go to the session's own tmp directory, not `/tmp`.

## State
- Slice 8 (package forms, T-39..T-41, A-18, A-19) is implemented and verified with findings. Proposed verdict: **Verified with findings**; the verdict is maldun's. No Status line, test, requirement or code was changed by the verifier.
- Fast suite 578 passed, `-m large` 20 passed, `mypy --strict src` clean, ruff: 2 findings in protected slice 8 tests (RUF015, I001; do not fix without an amendment).
- Run tools from the repo root with `PYTHONPATH=src` and `.venv/bin/*` (system python has no pytest/ruff/mypy). Translate: `python -m snakeoil translate FILE.pyoil -o OUT.sysml`; pilot: `python -m snakeoil.refcheck check FILE.sysml...` (needs the container engine).

## Open findings (details and minimal models in the report)
| ID | What | Suggested route |
|---|---|---|
| F-1 (medium) | `from snakeoil.lib.isq import Nope` / `isq.Nope`: translate exits 0, pilot rejects | Phase 2 scenario + Phase 3 fix: check the name against the stub in `snakeoil.lib` (reader/packages.py) |
| F-2 | duplicate names comment/alias/definition written, pilot only warns | amendment or wording |
| F-3 | silent drops: unit type / nested / action docstrings, `@private` on a nested part, `@private @public`, `x = isq.A.b`, late string, second `doc` | warning or requirement wording |
| F-4 | alias not usable as type/base (reader error, mypy accepts); misleading message for `doc` about a later alias | requirement or support |
| F-6 | 9 surviving mutants: quoting of alias/comment names, `break_marks`/`rstrip` in comments, alias of alias, alias vs import clash, `from ... import isq as q`, member `as`, private/public precedence | extra checks via amendment (protected tests) |
| F-7 | `model_sync.py --check` fails (test-spec.md edited in `e102d54`, mirror not regenerated); A-18/A-19 installed with no recorded approver | owner: log approval; `model_sync.py --write` |
| F-8 | GL4 (CORPUS goal unsigned), GL5 for 28 slice 8 requirements, G7 for REQ-SYN-030..037, review batches not logged, requirements `Draft` | owner |
| F-9 | stale: `handover.md`, `deployment/current-state.md`, `prototype/status.md` (still slice 7) | agent, docs only |

## Rules to keep
- `tests/` acceptance, helpers, goldens, `contracts/`, `test-requirements.md` are protected: changes only through an approved amendment (A-nn) installed by maldun. Fixes for F-1..F-4 start with a scenario in `test-spec.md` and a red protected test, then code.
- Do not set any requirement Status to Verified or Approved; people do that.
- Leftover files in `specs/snakeoil/` that maldun may delete: `test-requirements.md.bak-before-slice8`, `#requirements.md#`.

## Probe material (reusable)
The verifier's probe generators and results are in the old job directory `/home/maldun/.claude/jobs/6e3698a4/tmp/` (`probes.py`, `probes2.py`, `mut.py`, `mut2.py`, `probe/`, `probe2/`); it is deleted with the job, so copy what is needed (the models are also described in the report).

## Next steps, in order
1. maldun: record the A-18/A-19 approval in `implementation-log.md`, run `model_sync.py --spec-dir specs/snakeoil --write`, decide F-1..F-4 (amend, accept as deviation, or leave), sign GL4, decide the GL5 scope.
2. Agent (after decisions): refresh the three stale docs (F-9); implement approved fixes test first; re-run the fast suite, `-m large`, mypy, ruff and `trace_check.py`.
3. Then slice 9 (requirement derivation example) and the goal acceptance, not started.
