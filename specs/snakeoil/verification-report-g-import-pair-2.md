# Verification report 2: G-IMPORT.PAIR, the fixes after report 1

**Goal:** G-IMPORT.PAIR (subgoal of G-IMPORT), supervised
**Branch:** goal/import.pair @ `e68fdb5`   **Compared with:** `1d23d45`, the commit of report 1
**Scope:** F-1, F-2 and A-93 only. Everything else stands as in `verification-report-g-import-pair.md`.
**Date:** 2026-12-28   **Reviewers:** maldun (human, not yet), Claude Opus 5.6 (AI; signs this report as the verifier; worked from the plan, the code and report 1, without the chat that made the fixes)

Sign with: M-x requirement-sign

## Verdict
**Proposed: verified with accepted deviations.** F-1 and F-2 are fixed, and A-93 is installed as signed. All 26 requirements are met, REQ-IMP-015 only with the fix of F-8.

- **F-8 is new:** a small rest of F-1. maldun ordered the fix during this Verify, so **the verifier wrote it (`57629f3`) and nobody else has checked it**. It is 5 changed lines of code. Signing accepts that, or another session looks at that commit first.
- To accept as deviations: F-4 to F-7 of report 1. F-9 is closed by two tests, also written by the verifier. F-3 is decided and goes to `goal/redefine`.

Proposed by: Claude Opus 5.6, 2026-12-28.

Approved by: Mal'Dun Finsterschreck, 2026-12-28

## The fixes
| Finding | Result | Evidence |
|---|---|---|
| F-1: an error of the writer in an imported file names the importing files | fixed; the rest is F-8 | three kinds of writer errors tried (two equal names, a member that hides a name, a name of the library), and two paths to one file. The named file and mere warnings get no such line |
| F-2: a requirement that hides an import | fixed | see the table below |

F-2 with own models. "Before" is the code of `1d23d45`, with the pilot's answer to its result:

| In `car.pyoil` | Before | Now |
|---|---|---|
| requirement function `Engine` | translated, pilot rejects | error |
| id `Engine`, on a function and on a class | translated, pilot rejects | error |
| id `engine`, on a function, on a version of a requirement, and above the class that uses the import | translated, pilot rejects | error |
| id `engine` or `Engine` with `import engine as e` | translated, pilot rejects | error |
| id `e` with `import engine as e` | translated | translated, pilot accepts |
| id or name of a file or class that only a deeper file imports | translated | translated, pilot accepts |
| parameter or value of a requirement named like the import or module | translated | translated, pilot accepts |

So the new check refuses what the pilot rejects, and none of the valid models tried.

## New findings
| # | Finding | Severity | State |
|---|---|---|---|
| F-8 | **An imported file that is nested too deeply does not say who imported it** (REQ-IMP-015: "every file that led to this file with the line of its import") | minor | fixed in `57629f3`, not checked by another session |
| F-9 | Four planted faults in the fixes survive the import tests; two are worth a test | minor (tests) | closed: both have a test now |

### F-8
`car` imports `gearbox`, `gearbox` imports `engine`, and `engine` has a sum of 500 terms. The message named `engine.pyoil` and `car.pyoil`, but not `gearbox.pyoil` and no line. It was so before F-1 too, and report 1 missed it. Now: "it (imported by gearbox.pyoil line 3, imported by car.pyoil line 2) is nested too deeply ...". Two test cases, one for the reader and one for the writer; both were red before the code, and each fails if its half of the fix is taken out.

### F-9
Ten faults were planted in the code of F-1 and F-2, one at a time, and the import tests run without the pilot. Six are found. The code is right in each of these cases:

| Fault that survives | Worth a test? |
|---|---|
| the chain is also told for warnings | yes; added |
| the chain is also told for a correct file after a wrong one | yes; added |
| the message names the last import line of a module instead of the first | no |
| the requirement is reported, but kept | no: the error stops the run anyway |

The two tests (`test_f_9_...`) pass on the code, and each fails with its fault planted again. With them the unit suite has 1061 tests, all pass; format and lint pass too. The other checks were not repeated for them, as only a unit test file changed.

## Protected material
| Question | Result |
|---|---|
| Changed since `1d23d45` | only `test_import_faults.py` and `test_import_names.py`, in `6c349eb` (A-93); tests were added, none changed |
| A-93 installed again in a clone | same content in all five files as the commit |
| Approver | A-93 carries maldun's signature; G-IMPORT has its row in "Joint amendments". The repository cannot prove who typed it |
| Tests red before the code | confirmed on the old `src`: 7 of 9 unit cases, 3 of 4 acceptance cases. The fourth, a function named `engine`, was refused already, as the log says |
| Mirror `specification.sysml` | in step with the texts |

## Checks
Clean clones, environment of the main checkout, local, no CI. Stages 0 and 1 of `e68fdb5` ran through `run_stages.py`. Stage 4 ran in eight parts side by side with `no_skips.py`, not through `run_stages.py`; so there is no stage log for the merge gate.

| Check | `e68fdb5` | with F-8 (`57629f3`) |
|---|---|---|
| Stages 0 and 1 | all 11 pass; unit 1057, acceptance 1096, integration 21 | all pass; unit 1059, acceptance 1096, integration 21 |
| Stage 4, 99 tests | 99 pass, no skip | 99 pass, no skip |
| The 71 `.pyoil` files, compared with `1d23d45` | same results, messages and exit codes | the same |
| `sysml_check.py` | `architecture.sysml`, with the pilot engine: 0 errors, 0 warnings | not run again: no model changed |
| `trace_check`, `goal_check`, `decomp_check`, `test_doc_check` | same findings as on `1d23d45` | not run again |
| `req_lint` | 0 errors; new: REQ-IMP-013 and 017 are longer than 35 words | no requirement changed |

## Records (with F-7)
- `amendment-a93-requirements-that-hide-an-import.md` still says "Status: proposed", as A-90 and A-91 do.
- `review-log.md` has no row for the new texts of REQ-IMP-013 and 017.

- The generated `nodes/N-3-writer/nodes/N-3.2-requirement-writer/specification.sysml`, line 276, gives an error S6 in `sysml_check.py --mirror` ("comment markers were probably lost"). The file is unchanged since `1d23d45`, so it is not from the fixes.

## Not checked
- The generated `specification.sysml` with the pilot engine: only its syntax rules and links were checked (no finding).
- bandit (not in the environment of the main checkout), gitleaks, semgrep and the merge gate.
- The overlay together with imports, as in report 1.
