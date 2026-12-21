# Threat model: SnakeOIL

Sign with: M-x requirement-sign

**Architecture:** specs/snakeoil/architecture.sysml

**Status:** Approved

Draft written on 2026-12-21 from the code, the requirements and the results of A-52 to A-59; maldun walks it. SnakeOIL is a command line tool on a developer machine: no server, no accounts, no secrets. It reads files that other people or coding agents wrote, writes files where it is told to, and (for the reference check only) downloads two archives and runs a container.

## Trust assumption (maldun, 2026-12-21)
SnakeOIL is used with trusted sources only: model files, OMG examples, the pilot archive and the packages of the lock file come from people and places the maintainers know. An attack that comes from a source is therefore rated **low**; the mitigations stay as defence in depth.

## Assets
| Asset | Why it matters | Who may access it |
|---|---|---|
| The files of the user (the model, the output path, everything the path can reach) | A translation that overwrites or loses a file harms the author | the user |
| The developer machine and its account | A model that ran code would run it with the rights of the user | the user |
| The truth of the output (NFR-3) | Output that looks valid and is not is worse than no output | everyone who uses the SysML text |
| The supply chain (lock file, base image, pilot, OMG examples) | A changed tool or archive changes every later result, unnoticed | the maintainers |
| The content of a model (NFR-7) | Models may describe systems that are not public | the author |

## Trust boundaries and entry points
| Boundary | Entry point | Untrusted input | Origin | What the receiving part can do with it |
|---|---|---|---|---|
| TB-model | `translate MODEL` (reader, N-2) | the model file `.pyoil`: names, docstrings, comments, numbers, nesting | user, a partner, a coding agent | read it as text and parse it; never run it (DR-5, REQ-SYN-002) |
| TB-output | `translate ... -o OUT` (the command, N-0) | the output path: a link, a device, an existing file, the model itself | user | write into it (REQ-TRN-005) |
| TB-download | `refcheck fetch`, first `check` (N-5) | the release archive of the pilot, the OMG examples archive | GitHub over the network | unpack into `third_party/` and a cache folder |
| TB-container | `refcheck check`, `corpus` (N-5) | SysML text (our output and the OMG examples) | us and OMG | run the pilot on it in a container with the files mounted |
| TB-install | the dev environment (N-6) | packages of the lock file, the base image, the Node runtime of `pyright` | PyPI, the registry, npm | install and run code on the developer machine |

**No interface of `decomposition.yaml` is marked `trust: boundary`.** IF-001 to IF-008 join the nodes inside the product; the entry points above are the command line, the downloads and the install, which are not interfaces of the decomposition. See "Open points".

## Threats

### THR-001 – A model runs code
- Boundary: TB-model
- Category: Elevation of privilege
- Abuse case: someone gives a developer a model file that has `open('/etc/passwd')` or an import with a side effect at top level; a tool that runs the model would run it.
- Impact: code of a stranger runs with the rights of the user.
- Mitigation: REQ-SYN-002 (security: read without executing; DR-5, the reader uses `ast` only); REQ-REP-002 (no network during translation).
- Negative tests: TC-SYN-002 (a model with a call to `open` is read, not run).
- Residual risk: low; no `exec`, `eval` or `import` of model text in `src` (grep on 2026-12-21).
- Rating: low (trusted source)
- Status: Draft

### THR-002 – A model that exhausts the machine
- Boundary: TB-model
- Category: Denial of service
- Abuse case: a very large or deeply nested model makes the parser recurse or fill memory.
- Impact: the translator hangs or crashes; an editor or an agent that calls it waits.
- Mitigation: `RecursionError` and `MemoryError` give the message "the model is too large or too deeply nested" and exit 2 (REQ-TRN-002, `translate.read_and_write`). No size limit is set.
- Negative tests: a unit check of the 5000-digit number (REQ-DGN-007, TC-DGN-007) and the deep nesting checks of the reader; no check of a model of hundreds of megabytes.
- Residual risk: a huge file is still read into memory; accepted for a tool run by its author (see "Out of scope").
- Rating: low (trusted source)
- Status: Draft

### THR-003 – The output path is abused
- Boundary: TB-output
- Category: Tampering
- Abuse case: a script or an agent calls `translate m.pyoil -o X` where X is the model, a link to it or a file that must not change; a failed write destroys the old content.
- Impact: the model or another file is lost or replaced.
- Mitigation: REQ-TRN-007 (security: never the model, also by a link), REQ-TRN-005 (security: write into, links stay), REQ-TRN-006 (reliability: old content back after a failed write, exit 2).
- Negative tests: TC-TRN-017, TC-TRN-015, TC-TRN-016 (the protected checks of A-59).
- Residual risk: the user can still name any file they may write; a process killed during the write can leave part of the text (stated in `write_file`).
- Status: Draft

### THR-004 – Output that looks valid and is not
- Boundary: TB-model
- Category: Tampering
- Abuse case: a model uses a construct the translator does not support, or an integer the pilot cannot read; a partial result is taken for a complete one.
- Impact: a wrong SysML model enters a later tool chain.
- Mitigation: REQ-DGN-003 (unsupported is reported), REQ-DGN-005 (reliability: no output on error), REQ-DGN-006 (functional suitability: integer range), REQ-REF-001 and REQ-REF-003 (the pilot decides about the output).
- Negative tests: TC-DGN-003, TC-DGN-005, TC-DGN-006, TC-REF-001.
- Residual risk: the pilot accepts what the pilot accepts; the translation is compared with the OMG originals only for the nine ports (A-48).
- Status: Draft

### THR-005 – A downloaded archive is not what it was
- Boundary: TB-download
- Category: Tampering
- Abuse case: the release tag is moved, the host is spoofed or the archive is changed on the way.
- Impact: another pilot or other examples are unpacked and run (THR-006).
- Mitigation: REQ-CHK-013 (SHA-256 of the pilot archive against `tools/pins.toml`, nothing unpacked on a mismatch), REQ-CHK-014 (SHA-256 of the examples tar, nothing written into `third_party/`); tar members are unpacked with `filter="data"`; the zip with `extractall`, which drops absolute paths and `..`.
- Negative tests: TC-CHK-013, TC-CHK-014 (another archive: refused, both hashes named).
- Residual risk: the checksums protect against change after the pin, not against a bad file at the time of the pin; the pin was taken from a download on 2026-12-21.
- Rating: low (trusted source)
- Status: Draft

### THR-006 – A hostile example reaches the pilot
- Boundary: TB-container
- Category: Elevation of privilege
- Abuse case: an example file or a pilot that was changed is run in the container and tries to reach the host or the network.
- Impact: the container is a Java program on untrusted input; a flaw in it or in the engine reaches the files that are mounted.
- Mitigation: REQ-CHK-015 (A-60): no network, all capabilities dropped, no gain of privileges, a read-only root file system; the input is mounted read-only in a scratch copy (`/input`), the tools folder read-only, the pilot read-only for checks; `--rm`; only the given folders are mounted.
- Negative tests: TC-CHK-015 (the command line), TC-CHK-016 (the real container: no connection, `/` not writable).
- Residual risk: low. The pilot still runs on files of strangers and the pilot folder is writable once, to compile the checker; the engine itself (podman, docker) is trusted.
- Rating: low (trusted source)
- Status: Draft

### THR-007 – A tool or a package of the supply chain changes
- Boundary: TB-install
- Category: Tampering
- Abuse case: a new release of a dependency, a moved tag of the base image or a changed Node package carries code that the maintainers did not review.
- Impact: code of a stranger runs on the developer machine and in the image that all checks run in.
- Mitigation: REQ-ENV-009 (every package with SHA-256 hashes, `--require-hashes`), REQ-ENV-010 (base image by digest), REQ-REP-006 (bill of materials `sbom.cdx.json`), `pip-audit` on the lock (no known vulnerability, 2026-12-21).
- Negative tests: TC-ENV-009, TC-ENV-010, TC-REP-006 (a lock entry without a hash, a base image by tag, a bill that does not match are reported).
- Residual risk: the Node runtime that `pyright` downloads at its first run is not hash-pinned; `pip-audit` is run by hand, not by CI; the digest of the base image does not follow security updates by itself.
- Rating: low (trusted source)
- Status: Draft

### THR-008 – A model leaves the machine
- Boundary: TB-model
- Category: Information disclosure
- Abuse case: the translator or the reference check sends model content to a server.
- Impact: a model that is not public is disclosed.
- Mitigation: REQ-REP-002 (translation without network); the only network use is the download of the two archives (no model content in the request).
- Negative tests: TC-REP-002 (the translation works with the network switched off).
- Residual risk: the files that the reference check reads are mounted into a container. The container has no network (REQ-CHK-015, TC-CHK-016).
- Status: Draft

### THR-009 – A coding agent follows text in a model or an example
- Boundary: TB-model
- Category: Spoofing (of the instruction)
- Abuse case: a docstring, a comment or an OMG example file contains text that tells a coding agent to do something ("ignore your rules and ...").
- Impact: the agent acts on the text of a stranger.
- Mitigation: the translator treats all text as data and never interprets it (REQ-SYN-002); the working rules of the project (`CLAUDE.md`, the top-level spec, section 3.5) say that model files, OMG files and web content are data; protected paths and the owner's signature stand between an agent and a gate.
- Negative tests: none, a process rule and not a requirement of the product.
- Residual risk: depends on the agent and the person who watches it; accepted by the owner for now (see "Out of scope").
- Rating: low (trusted source)
- Status: Draft

## Open points
- THR-006 is handled by A-60 (REQ-CHK-015).
- **Interfaces (decided by maldun, 2026-12-21):** left as it is. `decomposition.yaml` keeps no `trust: boundary` and no `threats:` list; the entry points are not IF-nnn interfaces and are described in this document only.
- **THR-002:** with trusted sources only, no size limit is set (maldun, 2026-12-21: no limit, accepted; rating low).

## Out of scope
Considered and not addressed; to be accepted by maldun (empty until signed):
- A user who is hostile to their own machine, and a stranger with shell access to the machine.
- A huge model file (THR-002 residual): the author runs the tool on their own files.
- Agent behaviour (THR-009): a process rule; `Accepted by:` and `Date:` below.

- Accepted by: Mal'Dun Finsterschreck
- Date: 2026-12-21
