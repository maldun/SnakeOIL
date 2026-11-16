# Verification report: G-MVP.CORE, slice 1 (N-5 reference-check, N-6 dev-environment)

Branch goal/mvp.core at b5f4b1e; verifier: independent session (did not see the implementation chat). Date 2026-11-16.

**Verdict proposal: Verified with findings** (no blocker; 2 medium, several low findings below).

## 1. Protected material against plan-baseline
`git diff plan-baseline..HEAD -- tests/acceptance tests/helpers tests/smoke specs/snakeoil/test-requirements.md stages.yaml specs/snakeoil/plausibility.yaml specs/snakeoil/decomposition.yaml` shows exactly 3 files, 24 insertions, 2 deletions:

| Hunk | Amendment | Judgement |
|---|---|---|
| tests/helpers/fake_tools.py: shebang `#!/usr/bin/env bash` to `#!/bin/sh` | A-01 | matches the amendment text exactly |
| tests/smoke/test_real_pilot.py: new SMOKE-CHK-003 test | A-02 | matches (new protected check, scenario in test-spec.md) |
| test-requirements.md: SMOKE-CHK-003 added to TR-GEN-002 "Applies to" | A-02 | matches |

No change to tests/acceptance, stages.yaml, plausibility.yaml, decomposition.yaml. No skip/xfail in acceptance tests (only a module-level skipif in smoke for missing engine). Both amendments are logged with "Approved by: Stefan Reiterer" and say the approver applied the protected-file changes; I cannot verify the approval outside the log (git commit e8c9f4a/8101a89 author not checked against a person). Left for the team to confirm.
tests/unit/ is new (4 tests, not protected; added by T-03, documented in the log). refactor_check.py: 0 refactor commits; agent_config_diff.py: no config changes.

## 2. Automated results (re-run by me)
- `./.venv/bin/pytest -q`: 28 passed, 4 deselected (large).
- `./.venv/bin/ruff check src tests`: all checks passed.
- `./.venv/bin/mypy src`: no issues in 11 files (strict).
- `./.venv/bin/pytest -q tests/smoke -m large`: 4 passed in 15.9 s (podman, cached pilot; this run did not re-test the download of the pilot or of the examples).
- test_doc_check.py: 0 errors, 0 warnings. refactor_check, agent_config_diff: clean.
- goal_check.py: 0 errors, 1 warning GL11 (large scope without subgoals; goal-level, not slice 1).
- trace_check.py over the whole spec: the errors/warnings listed are for slice 2+ requirements (BEH, DGN, REF, REP, RQT, STR, SYN: not yet implemented, out of scope). None for REQ-ENV-*/REQ-CHK-* in the lines I filtered for.
- Not run: `stages.yaml` stage 0 `ruff format --check` (not asked; not run), CI/`run_stages.py` (no CI here, so this is not CI evidence), a fresh checkout/clean clone (I used the existing .venv and working tree), bandit/semgrep/vulture/pip-audit (not available offline / not installed).

## 3. Verification matrix
All tests carry `@pytest.mark.req(...)`. All below ran and passed (acceptance/unit in the default run, SMOKE in the `-m large` run).

| Requirement | Check | Test | Result |
|---|---|---|---|
| REQ-ENV-001 | TC-ENV-001, SMOKE-ENV-001 | acceptance/devenv/test_container_files.py::test_tc_env_001..., smoke::test_smoke_env_001... | pass, pass |
| REQ-ENV-002 | TC-ENV-002 | test_tc_env_002_lock_file_pins_every_tool | pass (see F-8: lock has no hashes) |
| REQ-ENV-003 | TC-ENV-003 | test_dev_script.py::test_tc_env_003... | pass |
| REQ-ENV-004 | TC-ENV-004 | test_tc_env_004_venv_recipe_prints_commands | pass |
| REQ-ENV-005 | TC-ENV-005 | test_tc_env_005_test_command_follows_pytest | pass |
| REQ-ENV-006 | TC-ENV-006 | test_tc_env_006_lint_command_follows_ruff | pass |
| REQ-ENV-007 | TC-ENV-007 | test_tc_env_007_types_command_follows_mypy | pass |
| REQ-ENV-008 | TC-ENV-008 | test_tc_env_008_missing_container_engine_is_reported | pass |
| REQ-CHK-001 | TC-CHK-001, SMOKE-CHK-001, SMOKE-CHK-003 | test_check_one_file::test_tc_chk_001..., smoke 001, smoke 003 | pass |
| REQ-CHK-002 | TC-CHK-002, SMOKE-CHK-002 | tc_chk_002, smoke 002, unit tests of the parser | pass |
| REQ-CHK-003 | TC-CHK-003 | tc_chk_003 | pass |
| REQ-CHK-004 | TC-CHK-004 | tc_chk_004 | pass (0/1/2 exact) |
| REQ-CHK-005 | TC-CHK-005 | tc_chk_005 | pass |
| REQ-CHK-006 | TC-CHK-006 | test_fetch::test_tc_chk_006... | pass (fake downloader; the real download is not covered by any check, see F-5) |
| REQ-CHK-007 | TC-CHK-007 | tc_chk_007 | pass |
| REQ-CHK-008 | TC-CHK-008 | tc_chk_008 | pass |
| REQ-CHK-009 | TC-CHK-009 | test_corpus::test_tc_chk_009... | pass |
| REQ-CHK-010 | TC-CHK-010 | tc_chk_010 | pass |
| REQ-CHK-011 | TC-CHK-011 | tc_chk_011 | pass |

Requirements without a running test: none. Weak spots: REQ-ENV-003/005/006/007 are verified in dry-run/with fakes only (as specified); the real container path of `./dev test|lint|types` is not run by any check (SMOKE-ENV-001 only builds the image and checks the tools inside). I did not run `./dev test` for real.

## 4. Checks against their test requirements
- TR-ENV-001 (fakes record args, exit with given code): `make_fake_tool` does this; no contract suite against real tools exists, though TR says "contract suite". Low.
- TR-ENV-002/003 (dry-run with a fake engine, no container, no image build): inspected; fake podman on PATH, `--dry-run`. Met.
- TR-CHK-001 (transcripts unedited real pilot output): accepted_flashlight.raw.txt is a full unedited transcript (library lines, log4j lines, verdict at line 98). The other three (accepted_clean, accepted_with_warning, rejected_broken) contain only the verdict and message lines, with file names `in/thermostat2.sysml`, `in/snake_warn.sysml`, `in/broken.sysml`: consistent with "library lines removed", but provenance (pilot release 2026-09.1, a real container run) is not recorded in the files; I could not verify it. The raw file's name is not used by the acceptance tests (the clean transcript is used where the verdict is ACCEPTED). Smoke tests (SMOKE-CHK-001/002) are the contract against the real pilot and passed. Met with the provenance caveat (F-9).
- TR-CHK-002 (re-record on a pilot change): process requirement, review; nothing to check yet.
- TR-CHK-003 (fake downloader raises the same error type, never touches network): FakeDownloader raises `DownloadError` as UrlDownloader does; no network. Met.
- TR-CHK-004 (exit codes as exact numbers): asserted with `== 0/1/2` in tc_chk_004, tc_chk_005, tc_chk_008. Met.
- TR-GEN-001 (stage 0/1 offline, venv, no engine): the acceptance tests ran with no engine use. Met (the run was in the existing .venv).
- TR-GEN-002 (smoke on rootless podman >= 5.7 with network): ran here on this machine with the cached pilot; I did not check the podman version. Partially unconfirmed.
- TR-GEN-003 (each check in its own temp folder, project folder unchanged): conftest `root`/`project` fixtures use tmp_path; `git status` was clean after all runs. Exception: SMOKE-CHK-003 writes a fixed file name `/tmp/snakeoil_smoke_broken.sysml` (cleaned in `finally`; a parallel run or a foreign file of that name would clash); this follows from the scenario (file directly in /tmp). Low.

## 5. Code against specification, both directions

### Behavior in the code that no requirement states
Already listed in the implementation log under "Unspecified behavior" (copy to temp folder, image name `snakeoil-dev`/podman-else-docker, failures not counted as rejected in corpus summary, no-verdict means pilot failure, failure wins in multi-file exit code, source URL pattern, unpinned base image: now pinned to the `21-jdk-noble` tag, log is stale on this point). Additional ones I found:
- `./dev` builds the image automatically when it does not exist (ensure_image), and never rebuilds a stale image when the Containerfile or lock changes (only `./dev image` does).
- `./dev` mounts the project folder with `:Z` under podman, which permanently relabels the whole project folder for SELinux.
- `DEV_MODE=local` and the `./dev exec` command are not in any requirement (exec is needed for the plan's deploy command, which has since changed).
- `./dev` reports a missing local tool (`die "<tool> not found"`) in local mode (not in REQ-ENV-008, which covers engines only).
- runner downloads the pilot kernel zip from a GitHub release URL and extracts it into `third_party/pilot/<tag>` (cache; REQ-CHK-001/011 do not state the source or cache), compiles tools/Check.java on first use, and the download timeout is 300 s.
- `check` and `corpus` read the pin file in the current working directory (`Path.cwd()`) unless `root` is given.
- Corpus: blank lines in the list are skipped; relative names resolve against the cwd, not the list's folder.
- Message output format (`  ERROR line 3 column 20: text`) is only specified by the tests.

### Requirements not fully satisfied (even with green tests)
- REQ-CHK-004/005 spirit (F-1): `check` with no file argument exits 0 and prints nothing. A script calling `check "$f"` with an empty variable gets "accepted". Exit 0 should mean accepted.
- REQ-CHK-004 (F-2): `python -m snakeoil.refcheck` with no or unknown arguments crashes with a ValueError/IndexError traceback and exit 1 (Python's traceback code), which is the code reserved for "rejected". Same for `corpus` without a list (IndexError) and for a missing list file (FileNotFoundError traceback, exit 1). Only unknown commands return 2. An unreadable file (PermissionError in `shutil.copy`) is also uncaught and gives exit 1.
- REQ-CHK-005: a directory argument is reported as "file not found" (inexact message, exit 2 correct).
- REQ-CHK-008 (F-3): "leave existing files unchanged": a download failure is handled, but a corrupt or truncated archive (`tarfile.ReadError`, `OutsideDestinationError` from the `data` filter) is not caught: traceback, exit 1, and extraction directly into the target may leave a partly overwritten tree. Download goes to a scratch folder first, extraction does not. A tarball with an unsafe member name aborts with a traceback (safe, since filter="data" rejects it).
- Pilot cache (F-6): `_ensure_pilot` treats `third_party/pilot/<tag>/sysml` existing as complete; an interrupted unzip leaves a partial cache that is then used forever (jar missing gives "no jar found", but a partial library does not). Low.
- REQ-ENV-002 / REQ-CHK-007/011 (F-8): pins fix versions, but there are no checksums for the downloaded kernel zip or release tarball, nor hashes in requirements-dev.lock (0 `--hash` lines). Not required by the text; supply-chain note for a person to decide.

### Interfaces/architecture
See section 7.

## 6. Static and security review by reading
- `dev`: arguments are quoted everywhere (`"$@"`, `"$ROOT"`); dry-run prints with `printf %q`. No eval. Failure paths: engine missing -> exit 2 with message (REQ-ENV-008 met); image build failure -> exit 2; tool missing in local mode -> exit 2. Weaknesses: `ROOT` computed from `${BASH_SOURCE[0]%/*}` (works when called by path; `cd` of a bare name relies on the fallback of `pwd`); a project path containing `:` or `,` would break the `-v` option; `./dev exec` without a command returns 0 silently in local mode; `exec` mounts and relabels the whole project folder read-write. No path or injection problem found.
- runner.py: `subprocess.run` with a list, no `shell=True`, `check=False`, output captured. Engine chosen with `shutil.which`. The file name is passed as one argument (`/input/<name>`), so no shell injection even with odd names; a name containing a newline or `:` is only passed to java. No timeout on `subprocess.run`: a hanging pilot hangs the check (F-7, low; REQ-CHK-004's "failed to run" has no time-out case). Container command failure without stdout maps to `PilotUnavailable` (exit 2), good. The user's file is copied into a fresh `tempfile.TemporaryDirectory` and mounted read-only with `:ro,Z`; the temp folder is removed afterwards, which matches the intended design of A-02. The project folder is mounted read-write (needed to compile Check.java into third_party/pilot/.../classes); the user's SysML never touches it.
- A symlink given as the file is followed by `shutil.copy` (reads the target); acceptable for a developer tool.
- fetch.py: `tarfile.extract(..., filter="data")` blocks absolute paths, `..` traversal, special files and links leaving the target; top-folder stripping is done by renaming `member.name`; `linkname` is not adjusted (a link into the top folder would point to a path that no longer exists, harmless). `Path(*parts)` for a name like `x/../../y` is passed to the filter, which rejects it (traceback, see F-3). `urllib` follows redirects on https only for the listed github URLs; no host allow-list and no checksum. `zipfile.extractall` in runner.py (Python sanitizes `..` and absolute names, but no size limit).
- tools/Check.java: reads argument paths, no network, always `System.exit(0)`; the Python side treats output without a verdict as failure, so an exception in Java still gives exit 2 (or a traceback text in stdout, then also "no verdict"). OK.
- ruff/mypy strict are clean; no secrets or credentials in the diff (read).

## 7. Architecture (specs/snakeoil/architecture.sysml) against code
- Parts `ReferenceCheck` (N-5) and `DevEnvironment` (N-6) exist, with `satisfy` links for every REQ-CHK/REQ-ENV node requirement. Code: `src/snakeoil/refcheck/` and `./dev`, `containers/`: names differ from the part names (module `refcheck`, not `ReferenceCheck`); acceptable, but the "one module per part" rule is by convention only.
- The model gives ReferenceCheck an `in port textIn : ~TextPort` (SysML text from the Writer). The code takes a file path (check, corpus) and has no entry for text from the Writer; Writer/Translator do not exist yet (slice 2), so no flow is violated. The model's `CheckReport` item has only `accepted : Boolean`, while the code produces a `Report` with messages (richer; harmless).
- No import from `refcheck` to other parts and none the other way. No mismatch on parts or flows for slice 1.
- plan.md "Deploy command" was changed (see F-4) so the architecture's DevEnvironment role (`./dev exec python -m snakeoil.refcheck ...`) no longer matches the documented deploy command (host Python starts the container itself).

## Findings
| ID | Severity | Finding | Route |
|---|---|---|---|
| F-1 | Medium | `check` with zero files returns 0 with no output (silent "accepted"); also `corpus` with an empty list returns 0 (spec silent) | Phase 3: fix with a test; Phase 2: add to REQ-CHK-004/005 |
| F-2 | Medium | Missing/unknown arguments, a missing corpus list file, an unreadable file and a corrupt archive end in a Python traceback with exit 1, which means "rejected" to scripts (REQ-CHK-004 reserves 2 for "cannot run"); no usage message | Phase 3 (regression tests first); amend REQ-CHK-004 or REQ-CHK-005 for the argument errors |
| F-3 | Low | fetch: only the download is made atomic; extraction writes directly into `third_party/omg-examples/<tag>` and exceptions from `tarfile` are not caught, so "existing files unchanged" holds only for download errors (REQ-CHK-008) | Phase 3 |
| F-4 | Low | plan.md (deploy command, line "Deploy command") was edited in the implementation commits without an A-nn amendment in the log. plan.md is not in the protected list, but it is a plan file; A-02 covers only tests and scenarios. Also test-spec.md and specification.sysml were edited (the latter is the generated mirror; the former for A-02, by the session as the log says) | Phase 2: record as an amendment or confirm by the owner |
| F-5 | Low | The real downloads (examples tarball URL, pilot zip URL) are not covered by any check; the log says the examples URL "has not been tried against the network yet" and "verify in T-06", and no smoke check does it (SMOKE-CHK-001 needs the Flashlight example fetched, but the pilot was cached from before). | Phase 2: add smoke check for `fetch`; or note for Phase 6 |
| F-6 | Low | Pilot cache validity test is the existence of `sysml/`; a partial extract is accepted forever. No timeout on the container run | Phase 3 |
| F-7 | Low | Unspecified behavior beyond the log (list in section 5), esp. automatic image build, `:Z` relabel of the whole project folder, stale image never rebuilt, `exec` without arguments exits 0 | Phase 2: state or remove |
| F-8 | Info | No checksums for downloaded pilot and examples; lock file has no hashes | decision for the owner |
| F-9 | Info | Provenance of the recorded transcripts (release, container run) is not written next to the files; TR-GEN-002 podman version not checked | note |
| F-10 | Info | Implementation-log row for the base image ("not pinned to a digest, `21-jdk` tag") is stale: the Containerfile uses `21-jdk-noble` (not a digest either) | log fix |
| F-11 | Info | SMOKE-CHK-003 uses a fixed file name in /tmp; no contract suite for the fake tools (TR-ENV-001) | note |

No blockers: protected files unchanged apart from the approved amendments, all 19 requirements have a passing test, all automated checks green. Items for people: confirm the amendment approvals, decide on F-1/F-2 (I recommend fixing before slice 2 builds on `check`), decide F-4 and F-8.

Not run/verified: CI stage log, fresh clone, `./dev test|lint|types` for real in a container, `./dev image` rebuild from scratch (the image was already present), the network download paths, a Java-side review beyond reading Check.java.
