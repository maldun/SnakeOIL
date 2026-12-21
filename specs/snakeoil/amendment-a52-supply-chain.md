# Amendment A-52 (proposed 2026-12-21): hashes for the lock file, the downloads and the base image; a bill of materials (M-1, M-7)

Draft for maldun. This file changes nothing. After your decision I stage the package
(`staging/a52/`: requirements, test cases, protected checks, code, files) and a dry run, as for
A-48. Part of M-7 (CITATION.cff, the statement on the use of AI) is already committed
(`docs/ai-use.md`, `CITATION.cff`); the bill of materials needs the hashes of this amendment.

## Why
`verification-report-g-mvp-4.md`, M-1 (carried since L-6 of report 3) and M-7:
- `requirements-dev.lock` has three direct pins and no hashes; the packages they need are not pinned.
- The pilot zip (126 MB) and the OMG examples archive are downloaded by tag, with no checksum.
- The base image is `eclipse-temurin:21-jdk-noble` by tag.
- `release_check` has no bill of materials (S5).

## What I measured on 2026-12-21 (nothing installed in the repository yet)
| Item | Result |
|---|---|
| Lock file | a fresh Python 3.12 venv from the three direct pins needs 12 packages. Resolved with all file hashes of each release on PyPI (266 hashes, as `pip-compile --generate-hashes` writes them). `pip install --require-hashes -r` of that file gives the same 12 packages; with every hash of one package changed, pip refuses the install |
| Pilot zip | `jupyter-sysml-kernel-0.63.1.zip` from the release 2026-09.1: 126,141,158 bytes, SHA-256 `2ab938037b8d3a02a3518019b6e81b356a994f4a5214727bfedcfd64bad25415` (a release asset) |
| Examples | `SysML-v2-Release` tag 2026-09.1 has no release asset, only GitHub's tag archive (`.tar.gz`, 111,526,824 bytes, SHA-256 `00efd27e…d2a2`). The decompressed tar has SHA-256 `641a580c14ebaf4482dbfec63b19a765af727d01224697d44da80ced9a96a0ea` |
| Base image | the tag points today to `sha256:a14f6874…` (amd64 manifest `06f32727…`); the image on this machine, which all the checks ran against (created 2026-11-11), is `sha256:06c1f157dacf6b68198bd9a4186dd4c34ef24e65d7bbbe2a0cf8e62571ad38c9`; both digests are still served |

## Proposal
1. **Lock file with hashes (REQ-ENV-009).** `requirements-dev.lock` lists the 12 packages with their hashes; the container recipe installs with `pip install --require-hashes -r`. `./dev venv` is unchanged: pip switches to hash checking by itself when a hash is present.
2. **Base image by digest (REQ-ENV-010).** `FROM docker.io/library/eclipse-temurin:21-jdk-noble@sha256:06c1f157…` (the image of the checks).
3. **Downloads checked before use (REQ-CHK-013, REQ-CHK-014).** `tools/pins.toml` gets `kernel_sha256` (the zip) and `examples_sha256` (the decompressed tar). The runner refuses a zip with another SHA-256 and extracts nothing; the fetch refuses an examples archive with another SHA-256 and writes nothing into `third_party/`. Both say what differs and how to change the pin on purpose.
4. **Bill of materials (REQ-REP-006).** `sbom.cdx.json` (CycloneDX 1.5) is written by `tools/make_sbom.py` from the lock file, `pins.toml` and the Containerfile: 12 packages with licence and hashes, the two OMG downloads with their hashes, the base image. A check fails when the file is older than its sources (`--check`).
5. **Test cases and checks.** TC-ENV-009, TC-ENV-010, TC-CHK-013, TC-CHK-014, TC-REP-006 and TR-A52-001 (staged protected checks, run on the real committed files and with fake downloaders, as the fetch tests do). Changed protected checks: **TC-ENV-002** and **TC-REP-004** (`tests/acceptance/devenv/test_container_files.py`, `test_reproducibility_a23.py`) assert `every lock line is name==version`; with hashes a lock line is `name==version \` or `--hash=…`. The patch keeps their intent: each requirement line is `name==version`, hash lines are not counted as requirements. Nothing else of the protected checks changes.

## Decisions (my recommendation first; if you sign without a remark, the recommendations are taken)
1. **What the examples hash covers.** A (recommended): the decompressed tar. GitHub does not promise that the compressed archive of a tag stays byte-identical (the compression has changed before); the tar of the same tree is stable. B: the `.tar.gz` as downloaded (simpler; a change of GitHub's compression would stop every fresh clone until the pin is changed).
2. **Is the hash mandatory in the code?** A (recommended): the code checks a hash when the pin file has one; the committed `pins.toml` must have both (TC-CHK-013 and 014 check the file). The protected fetch tests (`test_fetch.py`, `test_reference_a23.py`) write pins without hashes and stay as they are. B: mandatory in the code; the same tests would need an amendment.
3. **Base image.** A (recommended): the digest of the image the checks ran with (`06c1f157…`). B: today's tag digest (`a14f6874…`), a newer image than any check saw.
4. **Lock scope.** The 12 packages are those pip chooses on Python 3.12 on Linux x86-64 and aarch64 alike (hashes of all files of each release). A package that another platform needs would be missing; the container, the only supported environment of the stages, is not affected.
5. **Bill of materials.** A (recommended): generated by `tools/make_sbom.py` and checked for being current. B: written once by hand and regenerated at each release.

## What this does not settle
- `pip-audit` will cover 12 packages instead of 3; I have not run it on the hashed file.
- The pilot zip is still extracted with `ZipFile.extractall` (it checks the paths itself); the hash decides what is trusted.
- The release version: `pyproject.toml` stays `0.0.0` until the release is cut; `CITATION.cff` and the bill say `0.1.0`.
- The other M-7 items: no `quality.md`, no `threat-model.md`, no CI, no `decomp-baseline` tag, no `deploy/build.sh`; they are Phase 5 and 6 and the CI decision is yours.
- S2 (336 files without the SPDX line, most of them tests) is a warning, not part of this.

## Cost (estimates)
An install script like A-48's (requirements and test-spec blocks in N-5, N-6 and the top level, six matrix rows, `architecture.sysml` links, one protected test patch, four new protected check files), code in `pins.py`, `runner.py`, `fetch.py` (about 40 lines) and `make_sbom.py`, a dry run in a copy that includes a container build and the stages 0 to 1 with the new checks. About the size of A-48 without the graph tool.

## Prepared (2026-12-21), after the signature
- Staged in `staging/a52/`: `install-a52.sh` (requirements and test cases, protected checks, the decomposition step, satisfy links, Frozen rows for REQ-CHK-013 and 014, the product files together), `tests-a52.patch` (TC-ENV-002, TC-REP-004: hash lines are not requirement lines), two new protected check files (5 tests), `tree/` with the files of the product, `test-requirements-a52.txt`, `headings-a52.patch` with its install script.
- Dry run in a copy of the repository: the script runs twice and the second run changes nothing. 1,209 fast checks pass (1,203 at the last stage run; 5 of the difference are the new checks, I did not account for the sixth), `ruff format`, `ruff check`, strict `mypy` clean; stages 0 and 1 and `node-borders` pass; `trace_check` 0 errors, `decomp_check` 0 errors, `goal_check` GL1, GL10 and GL11 only, `test_doc_check` 0 errors, `model_sync` clean; `release_check` 0 errors (S5 and S8 and S3 closed; S2 and S4 remain as warnings).
- Real files, not fakes: the pinned `examples_sha256` and `kernel_sha256` were verified by a real fetch of the examples and a real download of the pilot with the new code (both accepted; the first attempt at the pilot download ended in a network timeout, the second worked). The container image builds from the digest of the base image with `pip install --require-hashes` and then has ruff 0.17.5, mypy 2.4.1 and pytest 9.2.0.
- The tests were written first as red checks against the old files only in the sense that they name what is missing; I did not run them red on the old tree.
- Added to the plan because `release_check` asked (S6): the base image carries a licence in the bill (the JDK's, GPL-2.0-only with the classpath exception).
- Not done: a stage run of all 11 steps (large checks) after the install; `pip-audit` on the hashed lock; the heading of A-52 is still `proposed`.
- Needs maldun: the heading patch first, then the install (commands in the reply); then approval of REQ-ENV-009, REQ-ENV-010, REQ-CHK-013, REQ-CHK-014, REQ-REP-006 and their test cases (status Draft after the install).
