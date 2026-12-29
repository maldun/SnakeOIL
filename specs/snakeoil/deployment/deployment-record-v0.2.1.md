# Deployment record: SnakeOIL v0.2.1 → development machine

**Kind:** release
**Commit:** `23467d0ccbb26a999b667c57845714a3b0e2754d` (tag `v0.2.1`)   **Date/time:** 2026-12-29, from 19:52 (+01:00)   **Stages passed:** not run in this phase (see "Verification of this combination" in `../release-notes-v0.2.0.md`)   **Known gaps:** KI-01 to KI-04
**How to reach it:** a checkout of the tag, then the steps under "Installation".

**Goal:** G-REDEFINE (iteration)
**Date:** 2026-12-29   **Deployed by:** Claude Sonnet 5.6 (agent), on maldun's development machine
**Artifact:** none (decided for G-MVP; distribution is G-CONCEPT.DIST). A release is a checkout of the tag. No CI run: all checks here are local.
**Target:** the development machine; Fedora Linux 45, kernel 7.3.8-300.fc45.x86_64, SELinux enforcing, 24 cores, 62 GiB RAM. Network on (the clone comes from GitHub).
**Configuration:** `tools/pins.toml`, `requirements-dev.lock` and `containers/Containerfile` of the tag; nothing is changed for the target.

## Exact versions
| Part | Version |
|---|---|
| SnakeOIL | 0.2.1, commit `23467d0` |
| Python | 3.12.16 |
| Python packages (`requirements-dev.lock`, installed with hashes) | ast-serialize 0.13.1, complexipy 9.0.0, iniconfig 2.3.1, librt 0.17.0, mypy 2.4.1, mypy-extensions 1.2.0, nodeenv 1.12.0, packaging 26.4, pathspec 1.1.1, pluggy 1.7.0, pygments 2.21.0, pyright 1.1.414, pytest 9.2.0, ruff 0.17.5, ty 1.4.0, typing-extensions 4.16.0 |
| Container engine | podman 6.2.1 |
| Image `snakeoil-dev` | ID `9382841f6d572add8b4ce5672188dfc1f195480259ae5fa10cd7fbe760a5628e`, digest `sha256:df82521d0155016cf693d08209ad833f29bd2df5599065570e25548a487d10a6` |
| Base image of `snakeoil-dev` | `eclipse-temurin:21-jdk-noble@sha256:06c1f157dacf6b68198bd9a4186dd4c34ef24e65d7bbbe2a0cf8e62571ad38c9` |
| OMG pilot | tag `2026-09.1`, `jupyter-sysml-kernel-0.63.1.zip` |
| OMG release (examples) | tag `2026-09.1` |
| Backup image of the two archives | `ghcr.io/maldun/snakeoil-pilot@sha256:8ad6944d785e0db8ca6be3fed9b93a71593b16109b9f129bf7812ed2689ef261` (already on the machine) |
| bubblewrap | 0.13.1 |

## Preflight
Checked by hand: there is no `deploy/preflight.sh`.

| Check | Result |
|---|---|
| Python 3.12 with `venv` and `ensurepip` | pass (3.12.16; `python3` is 3.15.2, `./dev venv` calls `python3.12`) |
| Container engine | pass (podman 6.2.1; docker is also present, `./dev` takes podman) |
| Image `snakeoil-dev` | present before the installation |
| `bwrap` (overlay) | pass (0.13.1) |
| Disk space | pass (`/tmp` 31 GB free, `/home` 1.2 TB free) |
| Pilot and OMG files offline | pass (the pinned backup image is on the machine) |
| Licenses | none needed to run |

## Installation
In `/tmp/claude-1000/deploy-redefine/`, side by side with the working checkout. All steps exited with 0.

| # | Step | Note |
|---|---|---|
| 1 | `git clone --branch v0.2.1 https://github.com/maldun/SnakeOIL.git snakeoil-0.2.1` | git prints `refs/tags/v0.2.1 ... is not a commit!` (annotated tag); `HEAD` is `23467d0` |
| 2 | `./dev venv` | all 16 packages came from the local pip cache, none was downloaded |
| 3 | `./dev image` | every layer came from the cache: the image was not built from nothing, and its ID is the one from before |
| 4 | `tools/pilot_backup.sh restore` | from the local backup image; both archives match `tools/pins.toml` |
| 5 | `tools/link_examples.sh` | `third_party/omg-ports -> ../omg-examples` |

`third_party` of the main checkout was not linked. `git status` of the clone was clean after the checks.

Manual steps that no script of the release covers:
- the five steps above are typed one by one (there is no install script);
- `export PYTHONPATH=src` before `translate`, `refcheck` and the overlay;
- translating and checking all examples (a loop written for this run, `scripts/examples.sh` in the scratch folder, outside the clone);
- the overlay example: run on a copy of `examples/overlay_sensors/`, because the overlay writes beside its input;
- the README example: written by hand (see below).

## Smoke tests (in the clone, real pilot, network on)
| Test | Result |
|---|---|
| `tests/smoke/` (`.venv/bin/pytest -m large tests/smoke`) | 18 passed, 0 failed, 0 skipped (70 s) |
| Translate every `.pyoil` file under `examples/`, subfolders included | 21 of 21 exit 0 (warnings only) |
| Pilot on their results | 21 of 21 results ACCEPTED: 17 alone, and the two import pairs checked together (2 × 2 files) |
| Overlay example: overlay, translate, pilot | exit 0, ACCEPTED; the three sensors and their requirements are in the result |
| README "Declaring a member again", end to end | translate exit 0, pilot ACCEPTED; `attribute :>> power : Integer default = 100;` and `attribute :>> A::m, B::m : Real default = 3.0;` as the README shows |

- The README section has a table and no complete model. The model of this run has the two rows of the table: `Lamp` and `BrightLamp` (`power` 60, then 100), and `C(A, B)` declaring `m` again.
- `examples/overlay_sensors/sensors.pyoil` also translates without the overlay, with exit code 0 and warnings that the code is left out; that result has no sensor.

## Rollback
Previous version `v0.2.0` (commit `e9dc9a5ed4ca5eda745679ec2ef6b6f2dda1e180`). To switch back: clone or check out the tag and run the steps under "Installation". Rollback tested: **yes**, in a second clone (`snakeoil-0.2.0`): the five steps exit 0 and `tests/smoke/` gives 18 passed (70 s). The examples were not translated there.
In `src`, `tests`, `tools`, `containers` and `requirements-dev.lock`, `v0.2.0` and `v0.2.1` differ only in one line of `tools/make_sbom.py` (the version). The rollback to `v0.1.0`, which the release notes name, was not tested.

## Findings
- The image tag `snakeoil-dev` has no version: every checkout on the machine shares it, and `./dev image` of one moves it for all. The side by side installation covers the source and the `.venv`, not the image. No effect here (same Containerfile and lock file).
- The installation was not tried on a machine without the pip cache, the image layers and the backup image.
- The installation lies under `/tmp` (tmpfs) and is gone after a restart. For Validate, repeat the steps in a lasting folder, or check out the tag.

## Known issues
Details: `../known-issues.md`.
- **KI-01 (major):** two different classes of the same name, from two files, below one class that renamed the member of one: a mark below gets the plain name. The pilot rejects the text, or, if the other member is a part, accepts it and redefines the wrong member. **Wrong output with exit code 0.** No `.pyoil` file of the repository has this shape.
- KI-02 (low): below a class that renamed one member, a declaration is written `:>> engine` instead of naming both; no test pins either form.
- KI-03 (low): two checks of A-99 are missing.
- KI-04 (low, records): nine requirements of G-REDEFINE have no place in the node tree.
- The further known gaps of the release: `../release-notes-v0.2.0.md`, "Known issues and open deferrals".

## Feedback items in this version
- FB-04 (→ Deployed)

## Open deferrals and shortcuts
- No deferred requirement (TD-nn) and no open deferral of this goal.

## Validation hand-over
Ready for validation: Yes. Validators: maldun. Exit criterion: OC-1 to OC-4 of `../goals/G-REDEFINE/goal.md`. Validation criteria: none named in the goal record; the user tests are written in Validate. Provisional requirements to settle: none. Version frozen during validation: `v0.2.1`.

`v0.2.1` also holds the Explore and Plan documents of G-BEHAVIOR.EFFECT (specs only, no code); they are not part of this deployment.

## Freeze and shareable release
Not a demonstrator: no freeze. `release_check.py` and a runbook were not part of this run.

## Sign-off
Decided by: Mal'Dun Finsterschreck
Date: 2026-12-29
