# Verification report: second round of fixes after the third verification of G-MVP

**Scope:** commit `b52a01d` against its parent, findings N-1 to N-7 of `verification-report-g-mvp-3-fixes.md`. Not the whole goal.
**Branch:** `goal/mvp` @ `b52a01d`
**Added to the branch during the verification, not by the verifier and not verified:** `a109586` (the brief and `manual-tests.md`, no code).
**Date:** 2026-12-13   **Reviewer:** AI reviewer (Claude Sonnet 5.5; signs as the verifier), a session that did not write the fix. The commit names the same model as implementer: a fresh context, not a different model.

## Verdict (proposal)
| Finding | Proposal | Remainder |
|---|---|---|
| N-1 file name and locale | **Closed** | W-7 |
| N-2 record for `stages.yaml` | **Open**: the record is there and matches the diff; number and approval are empty | maldun |
| N-3 output file and full standard output | **Closed** for the two reported failures, **with new findings** | W-1 to W-5 |
| N-4 very long number | **Closed** for constraint and guard; other forms still end with a traceback | W-6 |
| N-5 deviations and changelog | **Closed** for the documents; the behaviour is still in no requirement (the log says so) | – |
| N-6 `trigger=False` | **Closed** | – |
| N-7 complexity of `StateReader.trigger` | **Closed** (13 to 8, behaviour unchanged) | – |

**Overall: Verified with findings** (no blocker, no high; three medium, all regressions or side effects of the new way of writing). Model translation is unchanged. W-1 to W-3 should be decided before a release.

This says nothing new about G-MVP as a whole. The open points of the third report (B-1, B-2, H-3, H-4) were not reassessed.

Proposed by: Claude Sonnet 5.5, 2026-12-13.   Approved by: – (a person; not filled in by the agent)

## Findings

### Medium
| # | Finding | Destination |
|---|---|---|
| W-1 | **`-o` with a closed standard output now crashes (regression).** `translate m.pyoil -o out.sysml >&-` writes the file, then ends with a traceback (`'NoneType' object has no attribute 'flush'`, `__main__.py`) and exit code **1**, which means "the model has an error". Before: exit 0. The same applies wherever `sys.stdout` is `None` (daemons; by Python's rules also `pythonw`, not tried). | Phase 3, test first |
| W-2 | **Replacing the file drops owner, group, ACL and extended attributes.** Observed: `maldun:wheel 660` becomes `maldun:maldun 660`, so the group loses access; a `setfacl` entry for another user and a `user.` attribute are gone; a file of another user (mode 666) changes owner to the writer; as root in a user namespace a user's file becomes root's. All end with exit 0. The old code kept all of these. The docstring, log and changelog name only mode, link, hard link and the directory permission. | Phase 3, or decided and documented (maldun) |
| W-3 | **`-o /dev/stdout` (also `/dev/fd/N`) with a redirection to a file replaces that file.** The shell keeps writing to the deleted one. `{ translate -o /dev/stdout; echo AFTER; } >> log`: `AFTER` is lost, exit 0. `{ echo BEFORE; translate -o /dev/stdout; echo AFTER; } > f`: only the SysML text is left. The old code also truncated or overwrote the earlier text, but later output was not lost in the `>>` case. If the redirected file was deleted, a new file named `gone (deleted)` is created. A pipe or terminal works as before. | Phase 3, test first |

### Low
| # | Finding | Destination |
|---|---|---|
| W-4 | **A symlink loop as output** (regression). Python 3.12.16: `RuntimeError` traceback from `resolve()`, exit **1** (before: message, exit 2; REQ-TRN-002). Python 3.15.2: exit 0, and one link of the loop is **replaced by a regular file**, against "a link stays a link". | Phase 3 |
| W-5 | **Other effects of write-then-rename.** (a) Writes that worked before now end with exit 2 and the old file kept: a single file mounted over another (`EBUSY`, the usual container volume of one file; tried in a user namespace), and another user's writable file in a sticky directory (`EPERM`). The read-only directory case is documented; these two are not. (b) The message names the temporary file (`.snakeoil-<64 hex>.tmp`) instead of, or beside, the output, also for a missing directory, which was clear before. (c) SIGTERM or SIGKILL before the rename leaves the temporary file; after SIGKILL it had mode 644 for a target of mode 600. The new text is readable under the umask until the `chmod`. (d) No `fsync`: "one step" was not checked against power loss. | (a) document; (b), (c) Phase 3 |
| W-6 | **N-4 other forms.** A very long hexadecimal number in an extra argument of `@requirement(...)` or in the body of an entry or exit action still ends with `ValueError` and a traceback, exit 1. Both did before this commit. | Phase 3 or backlog |
| W-7 | **File names and paths, older than this commit.** A name that is not UTF-8 in a UTF-8 or C locale ends with 2 and `cannot write the output: ... surrogates not allowed`, although the name is the cause. In `ja_JP.eucjp` and `ko_KR.euckr` some UTF-8 names give `model file not found` (Python's own argument decoding). An output path that cannot be examined (tried: a protected symlink in a sticky directory) ends with a traceback and exit 1 from `output.exists()` in `main`. | backlog |
| W-8 | **Test gaps** (mutants that survive `tests/unit`, `tests/acceptance` and `tests/integration`): a new output file with mode 600 or 777; no `O_EXCL`; the temporary file in the working directory instead of beside the target (fails only across file systems); no `except` in `module_name`; the plain stem on the syntax-error path; every unprintable node called "a very long number". | Phase 3, the mode and the non-UTF-8 name first |
| W-9 | `test_an_output_that_is_no_regular_file_is_written_into` uses the real `/dev/null`. If the guarded branch is broken and the test runs as root (common in CI containers), it replaces the device. A FIFO in `tmp_path` shows the same without that risk. | Phase 3 |

## Per finding

- **N-1:** the same package name and bytes as in `C.utf8` for Latin, Greek and Chinese names, to standard output and with `-o`, in ISO-8859-1, ISO-8859-15, gb18030, gbk, big5, big5hkscs, koi8r, tis620, kk_KZ, tcvn, koi8t and C; eucjp and euckr work for the Latin names (W-7). Two locales (`hy_AM.armscii8`, `ka_GE`) stop Python itself at start. A Latin-1 byte name in a Latin-1 locale stays `Grün`, as claimed. No other place derives a name from the file name.
- **N-3:** a half-way failed write keeps the old file; full standard output, broken pipe and `/dev/full` end with 2 and a message (before: 120 for the first two). Works as claimed or as before: relative paths, dangling link, directory as output, missing directory (see W-5b), FIFO, `/dev/null`-like devices, a pipe on `/dev/stdout`, a 255-character name, mode 600 kept, output equal to the model. `>&-` without `-o` crashed before and still does.
- **N-4:** constraint (also negated and in a sum), guard and the warning for a top-level statement name it. See W-6.
- **N-5:** both rows are in `docs/deviations.md`; the changelog lines are true, with the limits of W-2 and W-5a. The section's introduction still speaks of A-24 to A-27 only.
- **N-6:** reading any falsy constant, `False` or `...` as "no trigger" now fails the checks.
- **N-7:** the four rules keep their order and messages; 6 of 6 mutants of `_trigger_fault` are killed. `StateReader.machine` and `.state` stay at 14 in `complexipy`, as before.
- **N-2:** `2e311a5` adds the two steps and removes nothing. "maldun ran the script" agrees with the commit message and `handover.md`; it cannot be checked further.

## Checks run (local clean clone, Python 3.12.16, new venv from `requirements-dev.lock`, `third_party/` copied in)
| Check | Result |
|---|---|
| Stage ladder (`run_stages.py --keep-going`) | 10 of 10 pass (unit: 347 passed, 1 deselected). Not a CI run: no evidence for the merge gate |
| All tests in one run | 1095 passed, 0 failed, 0 skipped |
| Log claim "5 cases red before" | reproduced: the new test file on the parent gives 5 failed, 8 passed |
| 13 examples and 10 OMG ports, parent against fix | 23 files, output, messages and exit code identical |
| Protected material in the commit | acceptance, integration, smoke, helpers, `stages.yaml`, requirements and architecture unchanged; one new file in `tests/unit` |
| Traceability, model, mirror | `trace_check` 0 errors, 32 warnings; `sysml_check` 0 errors; `model_sync --check` no findings |
| `test_doc_check` | 10 errors as before, none in the new file |
| Static | ruff and strict mypy pass (in the stages); `bandit -ll` and `vulture` the same before and after |
| Mutants of the new lines | 26: 19 killed, 7 survive (W-8) |

## What I could not check
- CI (there is none). A secrets scan (gitleaks is not installed); `semgrep`, `pip-audit`, `pyright`, `ty`, duplication (the lock file is unchanged).
- Windows and macOS (`os.fsencode`, replacing an open file, `pythonw`), network and FAT file systems (where `chmod` may fail), a really full disk, power loss.
- A second real user account (ownership was tried with `podman unshare`), SELinux labels after replacement.
- Python 3.13 and 3.14; the unit checks under 3.15.
- `decomp_check`, `goal_check`, the verification matrix, quality evidence, human review: not repeated.

## Notes for Phase 7
Where do users write the output: shared group folders, container volumes, `/dev/stdout`?

Probes and mutants: `/tmp/claude-1000/s/060246469262/scratchpad/v2/` (not durable).
