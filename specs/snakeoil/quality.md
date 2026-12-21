# Quality model: SnakeOIL

Sign with: M-x requirement-sign

**Model:** ISO/IEC 25010:2023 (product quality), ISO/IEC 25019 (quality in use)   **Walked:** 2026-12-21 by Claude (draft for maldun to walk)

**Status:** Approved

Draft written from the top-level spec (NFR-1 to NFR-7, section 3.5), the requirements and the results of A-52 and A-54. maldun walks it; nothing here is decided until the status is `Approved`. A requirement named in the table carries a `Quality:` line in `requirements.md` (A-56).

## Context of use
- Users: Python programmers of the project group who have never written SysML, and coding agents that read the documentation
- Tasks: write a small system as a `.pyoil` model, translate it, check the result against the OMG pilot implementation
- Environment: developer machine (Linux), command line, no server; the pilot check runs in a container, offline after the install
- Not covered: Windows and macOS, models over a few hundred classes, concurrent use, input from untrusted parties other than model files and OMG example files

## Characteristics
| Characteristic | Requirements (IDs) or `not now` | Reason for `not now` | Step-up path (security, safety only) |
|---|---|---|---|
| Functional suitability | REQ-REF-003, REQ-DGN-006 | | |
| Performance efficiency | not now | the owner decided on 2026-11-16 that there is no hard bound (high-level spec, section on bounds); translation time is only watched by the fast checks (about 10 s for 1209 checks) | |
| Compatibility | REQ-REF-001 | | |
| Interaction capability | REQ-DGN-001, REQ-TRN-002 | | |
| Reliability | REQ-REP-001, REQ-DGN-005, REQ-TRN-006 | | |
| Security | REQ-SYN-002, REQ-TRN-005, REQ-TRN-007, REQ-ENV-009, REQ-ENV-010, REQ-CHK-013, REQ-CHK-014, REQ-CHK-015, REQ-REP-006, REQ-REP-002 | | |
| Maintainability | REQ-REP-007 | | |
| Flexibility | not now | one language dialect and one output format are the whole scope of the first goals; other targets are listed as out of scope in the top-level spec | |
| Safety | not now | the tool writes text files from text files; no person or plant depends on its output | if a translated model is ever used to release or certify a system, qualify the tool per the standard of that domain before use |

## Quality in use (judged in Validate, in the context above)
| Dimension | Measure | Target |
|---|---|---|
| Effectiveness | share of Python programmers of the group who write a small model from the documentation and get valid SysML without help (NFR-1, VAL-001) | to be set by maldun in Validate |
| Efficiency | time from a saved model to the SysML text | no bound (owner decision 2026-11-16); the author does not wait noticeably (NFR-4) |
| Satisfaction | questionnaire item "I would write my next model in SnakeOIL" (5-point) | median at least 4 (proposal) |
| Freedom from risk | translations that look valid and are not: models the pilot rejects although the tool accepted them (NFR-3, VAL-002) | none in the example corpus |
| Context coverage | the nine OMG ports and the demo game covered; other systems listed as not covered | as listed in the context |

## Measured on 2026-12-21 (evidence, not a requirement)
| Item | Result |
|---|---|
| Dependency audit | `pip-audit` 2.10.1 on `requirements-dev.lock` (16 packages, hashed): no known vulnerabilities, with and without dependency resolution. Not covered: the base image, the pilot zip, the examples tar (pinned by digest or checksum) and the Node runtime that `pyright` downloads at first run |
| Bill of materials | `sbom.cdx.json`, 19 components, `make_sbom.py --check` up to date |
| Code standard (A-54, A-56, A-60) | `src` and `tools`: ruff (C901 limit 8, rules S) clean, mypy strict clean (53 files), pyright standard 0 errors, ty clean, `complexipy` limit 8 clean, `constants_check` 0 errors |
| Fast checks | 1220 passed on `eb8af7f` (unit 435, acceptance 764, integration 21), 89 deselected as large; about 12 s |
| Stage ladder | all 15 steps PASS on `eb8af7f` (2026-12-21, local run, not CI evidence): format, node-borders, unit, accept, integrate, lint, types, pyright, ty, constants, complexity in 11 s; accept-pilot 56 checks 324 s (with the real-container check TC-CHK-016), integrate-pilot 13 checks 60 s, smoke 18 checks 91 s. unit-pilot (2 checks) passed in the run (248 s), but another session changed files of the working tree during that step, so I ran it again on a clean export of `eb8af7f`: passed, 255 s |

## Open points
- Targets of quality in use are maldun's to set in Validate.
- The four `not now` reasons and the satisfaction target are accepted for now (maldun, 2026-12-21).
