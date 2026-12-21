# Verification report: fixes after the third verification of G-MVP

**Scope:** the findings of `verification-report-g-mvp-3.md` fixed in `3e63680` (H-1), `2e311a5` (H-2), `06d3b25` (M-1) and `0750c55` (M-2, L-1). Not the whole goal.
**Branch:** `goal/mvp` @ `8809095` (last code change `0750c55`), compared with `856526a`
**Added to the branch during the verification, not by the verifier and not verified:** `d10ca46` (a note in `ideas/`, no code) and an untracked `manual-tests.md`.
**Date:** 2026-12-13   **Reviewer:** AI reviewer (Claude Sonnet 5.5; signs as the verifier), a session that did not write the fixes. The implementer used the same model: a fresh context, not a different model.

## Verdict (proposal)
| Finding | Proposal | Remainder |
|---|---|---|
| H-1 output encoding | **Closed**, with findings | N-1, N-3, N-4 |
| H-2 `tests/unit` in no stage | **Closed** for running the checks | N-2; `tests/unit` unprotected; REQ-RQR-034 without its ID |
| M-1 port defaults and values | **Closed** for the two constructs | statements in a `@port` method body are still dropped silently |
| M-2 integers | **Closed** for integers | the other items of the M-2 row are open, as the log says |
| L-1 `trigger=None` | **Closed** | N-6 (test gap) |

**Overall for the four fix commits: Verified with findings** (no blocker, no high). No model that was valid before and has an ASCII file name is now rejected or translated differently, as far as probed. One narrow regression: N-1.

This says nothing new about G-MVP as a whole. B-1, B-2, H-3 and H-4 of the third report were not reassessed, so its proposal **Not verified** stands until a person closes them.

Proposed by: Claude Sonnet 5.5, 2026-12-13.   Approved by: – (a person; not filled in by the agent)

## Findings
No blocker, no high.

### Medium
| # | Finding | Destination |
|---|---|---|
| N-1 | **A non-ASCII file name in a non-UTF-8 locale (H-1 not complete; partly a regression).** The package name comes from the file name, which Python decodes with the locale. (a) ISO-8859-1 locale, `grün.pyoil` named in UTF-8: exit 0 with `package 'GrÃ¼n'`, while a UTF-8 locale gives `package 'Grün'`. The same model gives different bytes (OC-6); the pilot accepts the wrong name. (b) ASCII locale without UTF-8 mode: exit 2, `cannot write the output: ... surrogates not allowed`. At `856526a` a model with ASCII content and this file name translated correctly in (a), and in (b) to standard output; the old writer turned the name back into its original bytes. | Phase 3, regression test first |
| N-2 | **The change of `stages.yaml` (`2e311a5`) has no record in the implementation log**: no `A-nn`, no "Approved by". The commit message and `handover.md` say maldun ran the staged script, and the diff equals the script. It only adds steps. This is the pattern of B-1. The log's H-1 entry still says the new checks run in no stage. | maldun: record it |

### Low
| # | Finding | Destination |
|---|---|---|
| N-3 | **"A failed write leaves the output file" holds only for encoding failures.** With a write that fails after the file is opened (`ulimit -f 1`), `-o` ends with exit 2 and the message, but the old content is gone and 1024 bytes of the new text remain. The comment in `translate.py` ("a failure leaves an existing file as it is") and the commit body say more than the code does; the log entry is accurate. Related, older than the fix: a small output to standard output on a full device ends with exit **120** and "Exception ignored" (REQ-TRN-002 says 2). No check covers a failed write: with `OSError` removed from the `except`, all fast checks pass. | Phase 3 (temporary file and rename), or correct the comment |
| N-4 | **A lone surrogate (`"\ud800"`) in a docstring or string** is a fault of the model, but ends with exit 2 and a message without file, line or name. Before, it was a traceback, so this is better. Also: a very large hexadecimal literal in a constraint or guard is now an error instead of a traceback, but the message names it `Constant`. | Phase 2 decides |
| N-5 | **The new behavior is in no requirement** (UTF-8, errors for port values and port parameter defaults, integer range; the log says so and proposes texts). The errors can be read as REQ-DGN-003; the encoding cannot. `docs/deviations.md`, "Python forms that are errors", lists neither the two port errors nor the integer limit; `CHANGELOG.md` does. | Phase 2; maldun |
| N-6 | **Test gap:** reading any falsy constant as "no trigger" (`trigger=False`, `trigger=0`) passes all fast checks. The code is right today (`False`, `...` and a name are errors). | Phase 3 |
| N-7 | Workflow standard only (M-5 of the third report, not adopted): `StateReader.trigger` is now 13 in `complexipy` (limit 12; 14 to 15 functions); `constants_check` 42 to 43 errors. The project's own standard passes. | backlog |

## Per finding

### H-1 (`3e63680`)
- **Closed:** in the ASCII, ISO-8859-1, `PYTHONIOENCODING=ascii:strict` and C.UTF-8 environments, a non-ASCII docstring gives the same 102 UTF-8 bytes, to `-o` and to standard output. At `856526a` the first gave exit 1 and an empty file, the second Latin-1 bytes.
- Error messages with non-ASCII names in an ASCII locale are escaped, no traceback.
- Forms not covered: N-1, N-3, N-4.
- Mutants: 6 of 7 killed by `tests/unit`; the survivor is in N-3.

### H-2 (`2e311a5`)
- **Closed:** stages `unit` (334 passed) and `unit-pilot` (1 passed) run; stages 1 and 3 are required for the merge.
- Both can fail: with the call of `type_parameters` removed (the example of the third report) the unit checks fail; without a container engine `unit-pilot` exits 1 ("a skipped check proves nothing").
- The fast `unit` step does not fail on a skip; no fast unit check is skipped today.
- Still open from H-2's text: `tests/unit` is not a protected path (maldun's decision, noted in `handover.md`); no check or marker names REQ-RQR-034 / TC-RQR-036.
- Almost all checks of the other fixes live only here: of 29 mutants, acceptance and integration checks kill 1.

### M-1 (`06d3b25`)
- **Closed:** errors for a value on a port member, also in a nested part, as `None`, `redefines(...)`, `subsets(...)`, `Conjugate[P]`; errors for port parameter defaults (`None`, a call, on `self`, in a nested part). All of these except `Port[...]` values gave exit 0 before.
- Forms already errors before stay errors: keyword-only, positional-only, `*a`, `async def`, `@snakeoil.port`, members in a port definition, qualified or string annotations.
- A `connect` to ports with values gives only the errors for the values.
- **Still silent:** statements in the body of a `@port` method (`y = x * 2` probed), as the log says. No requirement says whether this is allowed.
- Mutants: 8 of 8 killed.

### M-2 (`0750c55`)
- **Closed for integers, checked with the real pilot** (pinned kernel, no network). Every output of the old code with an integer beyond 2147483647 (without sign) is rejected by the pilot: default (decimal, hexadecimal, `-2147483648`, an `int` default of a `float` attribute), constraint, `implies`, `always`, double negation, guard, trigger. Each is an error with a line now. So the new errors reject nothing the pilot read.
- The limits `2147483647` and `-2147483647`, the multiplicity bound at the limit, large and tiny floats (`1.797...e308`, `5e-324`), and a sum of two limits are accepted by translator and pilot.
- Numbers in entry and exit action bodies are written as comments; the pilot accepts them.
- String defaults and literals with newline, control characters, quote and backslash: the pilot accepts them.
- **Open, as the log says:** an id equal to a part definition name, the same name for entry and exit action, a wrongly typed default, a non-boolean constraint, `return "abc"` as a guard. Not probed again.
- Mutants: 9 of 10 killed; the survivor (keeping the rejected default) is equivalent, as nothing is written after an error.

### L-1 `trigger=None` (`0750c55`)
- **Closed:** `trigger=None` and `trigger=(None)` give the same text as no trigger; the pilot accepts it. `trigger` is keyword-only in the library, so the positional form stays an error.
- Mutants: 2 of 3 killed (N-6).

## Checks run (local clean clone, Python 3.12.16, new venv from `requirements-dev.lock`, `third_party/` copied in)
| Check | Result |
|---|---|
| Stage ladder (`run_stages.py --keep-going`) | 10 of 10 pass: format, lint, types, unit (334), unit-pilot (1), accept (677), accept-pilot (18), integrate (21), integrate-pilot (13), smoke (18). Not a CI run: no evidence for the merge gate |
| All checks in one run | 1082 passed, 0 failed, 0 skipped |
| Protected material since `856526a` | only `stages.yaml` (N-2). Acceptance, integration, smoke, helpers, requirements, test requirements and architecture unchanged; only new files in `tests/unit` |
| New tests against the old code | red as the log says: H-1 4 of 4, M-1 9 of 9; M-2 9 (the limit check passes, as expected), trigger 1 |
| 13 examples and 10 OMG ports, before and after | output, messages and exit code identical, all exit 0 |
| Traceability, model, mirror | `trace_check` 0 errors, 32 warnings; `sysml_check` 0 errors; `model_sync --check` no findings |
| `test_doc_check` | 10 errors, as before, none in the new test files |
| Static | ruff (complexity 10) and strict mypy pass; `bandit` 1.9.4 and `vulture` 2.16 on `src` report the same before and after; `complexipy`, `constants_check`: N-7 |

## What I could not check
- CI (there is none).
- A secrets scan (gitleaks is not installed); `semgrep`, `pip-audit`, `pyright`, `ty`, duplication: not repeated (the lock file is unchanged).
- Windows, macOS, docker, a second machine. A really full disk for `-o` (simulated with a file size limit and `/dev/full`).
- `python -m snakeoil.refcheck` in a non-UTF-8 locale (not part of these fixes).
- Offline run of the fast checks in the image, `decomp_check`, `goal_check`, the verification matrix, quality evidence, human review: not repeated.
- Mutation was targeted (29 mutants of the new lines), not a sample of the whole code.

## Notes for Phase 7
Do users have model files with non-ASCII names, or locales other than UTF-8? Do they write values on ports and expect them in SysML?

Probes, mutants and logs: `/tmp/claude-1000/s/060246469262/scratchpad/vfix/` (not durable).
