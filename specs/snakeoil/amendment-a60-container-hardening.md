# Amendment A-60 (proposed 2026-12-21): the container of the reference check has no network and no extra rights (THR-006, THR-008)

Sign with: M-x requirement-sign

Status: Draft

Draft for maldun. This file changes nothing. After your decision I stage the package
(`staging/a60/`: the requirement, its test cases, the protected checks, one install script and
the change of `runner.py`) and a dry run on a copy of the repository, as for A-56 and A-59.

## Why
`threat-model.md`, THR-006 (a hostile example or a changed pilot runs in the container) and
THR-008 (a model leaves the machine). The reference check starts its container with
`podman run --rm -v ...` and nothing else: the container has network access, all default
capabilities and a writable root file system. The Java pilot needs none of that to read a file.
The files a check reads are mounted into it, so a flaw in the pilot or in an example file would
have the network and the user's mounted files at once.

## Measured 2026-12-21 (podman, the real pilot `2026-09.1`, the image `snakeoil-dev`)
| Question | Result |
|---|---|
| Does the container reach the network today? | **Yes**: a TCP connection to `1.1.1.1:53` from inside succeeds |
| Does it with `--network none`? | No: "Network is unreachable" |
| Does the check give the same verdict with the options below? | Yes: the same exit code 0 and the same warnings for `Systems Library/Ports.sysml`, with no option, with `--network none`, with `--cap-drop all --security-opt no-new-privileges` added, and with `--read-only --tmpfs /tmp` added |
| Does the compile step (`javac` of `tools/Check.java`) work with all the options? | Yes: `Check.class` is written to a mounted folder |

Only podman and one example file were tried; the real checks of the stage ladder (`accept-pilot`,
`integrate-pilot`, `smoke`) run against the changed code in the dry run before you decide.
Docker knows the same options; I have not run it.

## What I propose
One requirement for the reference check node (N-5), status Draft until you approve it in Emacs:

- **REQ-CHK-015 Container without network and extra rights.** The ReferenceCheck shall run every
  container command with no network, with all capabilities dropped, without a gain of privileges
  and with a read-only root file system and a writable `/tmp`, and shall mount the folder of the
  pilot read-write only to compile the checker.

  Parent REQ-REF-001, Priority Must, `Quality: security` (measure: container commands that can
  reach the network or hold a capability; target: none; context: the check of one file and of
  the corpus), `Frozen: G-MVP` is not set (this is a new requirement, not a change of a frozen one).

Code: `src/snakeoil/refcheck/runner.py` takes the options from a constant
`CONTAINER_OPTIONS` in `refcheck/constants.py`:
`--network none --cap-drop all --security-opt no-new-privileges --read-only --tmpfs /tmp`.
Nothing else in `src` changes. Test cases:

- **TC-CHK-015** (stage 1, no engine needed): a recording engine receives the command of the
  compile step and of a check; each has the five options before the image name, and the pilot
  folder is mounted read-write only in the compile step.
- **TC-CHK-016** (large, real engine): a container started the way the runner starts it cannot
  open a connection (the probe above) and can write to `/tmp` but not to `/`.
- **TR-A60-001**: the expectations come from the documents of the engine (the option names), not
  from a run, and the check fails on a command without `--network none` and on one that mounts
  the pilot read-write for a check.

Two new protected checks (`tests/acceptance/refcheck/test_container_a60.py`, one fast and one
large). The existing large checks are the guard for the behaviour: the verdicts must not change.

## Also in this amendment (documents only)
- `threat-model.md`: THR-006 and THR-008 name REQ-CHK-015 and TC-CHK-015/016 as mitigation; the
  residual risk of THR-006 goes from medium to low (the pilot is still run on files of strangers,
  but without network and rights).
- `quality.md`: the Security row names REQ-CHK-015.

## What this does not change
The translator itself (it has no container). The first run of a check still downloads the pilot
and the examples with the network, outside the container (checked by REQ-CHK-013 and 014). The
SELinux label `z` of the mounts stays. A user who runs docker as root keeps whatever rights the
docker daemon gives; the options reduce what the container may do, not what the engine may.

## Decisions
1. All five options (recommended, measured above), or only `--network none` (the smallest change;
   the capability and file system options are then a later step).
2. The large check with the real engine (TC-CHK-016, a few seconds, recommended), or only the
   fast check of the command line.
3. The documents (`threat-model.md`, `quality.md`) change in the same install (recommended), or
   in a separate step after you have walked them.

- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-21
