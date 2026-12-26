# Goal G-CONCEPT.DIST – SnakeOIL has a defined way of being distributed

Sign with: M-x requirement-agree-goal (agree the goal, point on its heading), M-x requirement-sign (`Accepted by`, at the merge)

- Kind: subgoal
- Parent: G-CONCEPT
- Statement: How SnakeOIL gets to the people who use it is defined, built and checked: the distribution format is decided first (Explore), then one build artifact is produced from a tagged commit and a CI pipeline runs the stage ladder for every commit that is merged.
- Exit criterion: OC-1 to OC-3 hold; VAL-nnn to be set in Plan.
- Supervision: supervised
- Accepted by:
- Line of work: goal/concept.dist
- Subgoals: –
- Status: Proposed
- Note (maldun, 2026-12-22): G-MVP has no artifact and no CI on purpose (v0.1.0 is a checkout of the repository; CI deferred 2026-12-21, `deploy/build.sh` not planned). The format is decided only after the concept goals have advanced, because they decide what is shipped (the core as one package, or modules from G-CONCEPT.SPLIT). Place in the order: after G-CONCEPT.SPLIT (agent's reading of maldun's words; maldun to confirm).
- Deferred into this goal (maldun, 2026-12-22): the test of M-D in `manual-tests.md` on a real second machine. G-MVP accepted a container (Ubuntu 24.04, Python 3.12) as the second environment; OC-2 below is the real one.
- Deferred into this goal (maldun, 2026-12-24, chat): the secrets scan (gitleaks over the whole history; P-13 of the verification report of G-BEHAVIOR.DEMAND) and the security scanners outside the stage ladder (bandit, semgrep, pip-audit). Until then G-BEHAVIOR.DEMAND is merged and pushed without them. The ruff `S` rules stay in the `lint` stage.
- Open questions for Explore (not decisions): wheel and sdist, a single file, a container image or a folder; what the reference check needs on the target (podman, the pilot download, `third_party/`); the stages `constants` and `node-borders` call scripts of the skills folder, so a runner needs them (vendored or fetched); host of the CI (GitHub Actions or other); signing and a DOI (Zenodo) for a release.

## Outcome criteria
| ID | Expected outcome | Derived from |
|---|---|---|
| OC-1 | Given a tagged commit, when the build is run on a clean checkout, then it produces one build artifact whose name carries the version, with its SHA-256 and a bill of materials, and a second build of the same commit gives the same artifact content | NFR-12 |
| OC-2 | Given the artifact on a machine without the repository and without a network, when a person installs it and translates an example model, then the output equals the output of the checkout for the same model (the real second machine of M-D in `manual-tests.md`, with the 14 example hashes) | NFR-12 |
| OC-3 | Given a push or a merge request, when the CI pipeline runs, then it runs the stage ladder on exactly that commit, records every step with `ci: true`, and the merge gate accepts the record; a failing step blocks the merge | NFR-12 |

## Dependencies and bounds
| Item (DEP-n / HR-nnn) | Real or stand-in | Note |
|---|---|---|
| Stage ladder, `merge_gate.py`, lock file with hashes, bill of materials, `release_check` of G-MVP | real | The pipeline runs what exists; A-63 made the pilot steps reusable (stage 4) |
| G-CONCEPT.SPLIT (what is a module) | real, first | Decides whether one artifact or several are shipped |
| Container engine and pilot download on the CI host | to be decided | Needed by the large checks; Explore |

## Split check
| Suggestion | Decision (split / keep together) | Reason | Date |
|---|---|---|---|
| Build artifact and CI pipeline | keep together for now | One measurable target pair (maldun 2026-12-22); the pipeline builds and checks the artifact; split if the format work grows | 2026-12-22 |

## Scope
| Item | In/Out | Reason |
|---|---|---|
| FR-1 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-12 |
| FR-2 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-12 |
| FR-3 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-12 |
| FR-4 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-12 |
| FR-5 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-12 |
| FR-8 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-12 |
| FR-13 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-12 |
| NFR-1 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-12 |
| NFR-2 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-12 |
| NFR-3 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-12 |
| NFR-4 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-12 |
| NFR-5 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-12 |
| NFR-6 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-12 |
| NFR-7 | out | Mirrored by G-CONCEPT.TL; this goal adds only NFR-12 |
| NFR-10 | out | Mirrored by G-CONCEPT.SPLIT |
| NFR-11 | out | Mirrored by G-CONCEPT.PROOF |
| NFR-12 | in | Addendum draft: distribution (build artifact, CI pipeline) |
| FR-6 | out | Outside the core (proposal, maldun to confirm) |
| FR-7 | out | Outside the core (proposal, maldun to confirm) |
| FR-9 | out | Outside the core (proposal, maldun to confirm) |
| FR-10 | out | Outside the core (proposal, maldun to confirm) |
| FR-11 | out | Outside the core (proposal, maldun to confirm) |
| FR-12 | out | Outside the core (proposal, maldun to confirm) |

## Parts
| Part | Real or stand-in | Notes |
|---|---|---|
| Build script and artifact | stand-in | Does not exist yet; format decided in Explore |
| CI pipeline | stand-in | Does not exist yet; runs the stage ladder, records `ci: true` |

## Frozen requirements
| Requirement | Shared by | Reason |
|---|---|---|

## Agreement
| Subgoal | Agreed by | Date |
|---|---|---|

## Phases
| Phase | State | Record or reason |
|---|---|---|
| Explore | open | |
| Plan | open | |
| Implement | open | |
| Verify | open | |
| Commit | open | |
| Deploy | open | |
| Validate | open | |

## Joint amendments
| ID | Requirement | Agreed by | Date |
|---|---|---|---|
