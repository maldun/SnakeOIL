# Implementation log: SnakeOIL

Goal: G-MVP.CORE (slice 1)   Line of work: goal/mvp.core   Supervision: supervised (Stefan Reiterer)

| Task | Status | Commit | Tests green (reported) | Notes |
|---|---|---|---|---|
| T-01 | done | see git log | TC-ENV-001, TC-ENV-002 | Containerfile on Temurin 21 JDK, python3.12 from the distribution, tools from the lock file; pins in tools/pins.toml |
| T-02 | partly done | see git log | TC-ENV-003, -004, -008 (5 of 11 test cases); TC-ENV-005, -006, -007 blocked by A-01 | `./dev` implemented; the six blocked cases fail because of a defect in the protected fake-tool helper |
| T-03 | done | see git log | TC-CHK-001 to 005, TC-CHK-011 | `check` with transcript parser (tests/unit/test_report_parse.py, 4 new unit tests); real runner stays a stub until T-06 |
| T-04 | done | see git log | TC-CHK-006, TC-CHK-007, TC-CHK-008 | `fetch` downloads into a scratch folder first, so a failed download changes nothing; extraction drops the archive's top folder and uses the `data` tar filter |
| T-05 | done | see git log | TC-CHK-009, TC-CHK-010 | `corpus`; `check_file` moved to `check.py` so check and corpus share it |

## Findings
| Finding | Task | Covered by test |
|---|---|---|

## Plan amendments
### A-01: fake tools need a shebang that works with a PATH holding only the fakes (TC-ENV-005, TC-ENV-006, TC-ENV-007, TR-ENV-001)
- Found in: T-02
- Problem: `tests/helpers/fake_tools.py` writes fake tools starting with `#!/usr/bin/env bash`. The checks run with PATH set to the fakes folder only, so `env` cannot find `bash` and the fake exits with 127 before ./dev matters. The six cases of TC-ENV-005/006/007 therefore fail whatever ./dev does.
- Recomputed without the product: a hand-made fake with `#!/bin/sh` in a PATH holding only that folder runs; `./dev test` then calls `pytest tests` and returns the fake's exit code 1 (checked in a scratch folder). The same fake with `#!/usr/bin/env bash` exits 127.
- Decision (proposed): change the shebang in `make_fake_tool` to `#!/bin/sh` (the fake only uses `echo` and `exit`). No requirement, scenario or test requirement changes.
- Kind: amendment (protected helper)
- Status: proposed
- Approved by: pending (a named person; the change is made outside this session)

## Stop conditions hit
| Date | Task | Condition | Escalated to | Outcome |
|---|---|---|---|---|
| 2026-11-16 | T-02 | a protected test helper seems wrong | Stefan Reiterer (A-01) | open; T-03 to T-05 continue, T-02 finishes after A-01 |

## Unspecified behavior (decisions no requirement covers)
| Decision | Where in code | Proposed requirement or amendment |
|---|---|---|
| A file that fails (missing, pilot failure) is not counted as rejected; the summary adds `, N failed` only when N > 0; the corpus exit code follows the same rule as check (failure wins) | src/snakeoil/refcheck/corpus.py | Add to REQ-CHK-010 |
| The examples are downloaded as the release tarball `archive/refs/tags/<tag>.tar.gz` of the SysML-v2-Release repository (not tried against the network yet) | src/snakeoil/refcheck/fetch.py | State the source URL pattern in REQ-CHK-006 or HR-002; verify in T-06 |
| A transcript without a verdict line counts as a pilot failure (exit code 2) | src/snakeoil/refcheck/report.py | Add to REQ-CHK-004: output without a verdict means the pilot failed to run |
| With several files, a failure wins over a rejection in the exit code | src/snakeoil/refcheck/cli.py | Add to REQ-CHK-004 (edge case already in the test spec for one file) |
| Base image is the `21-jdk` tag of eclipse-temurin, not pinned to a digest | containers/Containerfile | Pin the digest when the pins file gets a section for images |

## Decisions
- The container image installs the tools into /opt/venv and sets `DEV_MODE=local` so `./dev` inside the container runs the tools directly.
