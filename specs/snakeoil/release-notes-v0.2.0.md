# SnakeOIL v0.2.0 (2026-12-29)

Drafted by the agent on 2026-12-29 from `main` at `e6663dd` (Commit of G-REDEFINE). It takes over
the earlier draft of 0.2.0 on the branch `docs/release-v0.2.0` (`87b92d3`, written before this goal)
and adds G-REDEFINE. Which version this becomes is maldun's decision; see "Version".

## Version
Minor: a member declared again is a new feature, and models that were accepted before may need a
new name. (Before 1.0.0, Semantic Versioning allows such a change in a minor version.)

| Option | What it means | For | Against |
|---|---|---|---|
| **A (recommended): one version, 0.2.0** | G-REDEFINE folds into the draft; the tag is on `main` after the version bump | 0.2.0 was never tagged or released, so nobody depends on it; G-REDEFINE is an iteration goal, which gives the workflow its reason for a version (the three other goals are subgoals of open goals); one set of notes | the release is larger; it holds the known issues of G-REDEFINE |
| B: 0.2.0 before G-REDEFINE, then 0.3.0 | tag `v0.2.0` on `1059987` (`main` before this goal, as the earlier draft describes it), then `v0.3.0` on the tip | a state without the changed output and without KI-01 gets a name | two releases and two version bumps; `1059987` needs a release commit on a side branch, since its files still say 0.1.0; a version for subgoals only |

Chosen by maldun on 2026-12-29 (chat): A, one version 0.2.0. The version is set in `pyproject.toml`, `CITATION.cff` (`date-released` 2026-12-29), `tools/make_sbom.py` and `sbom.cdx.json`, and `CHANGELOG.md` has the heading `[0.2.0] - 2026-12-29`.

Tag command for A, after the steps in "Before tagging":

```
! cd /home/maldun/prog/Skills/SnakeOIL && git tag -a v0.2.0 -m "SnakeOIL 0.2.0" && git push origin v0.2.0
```

## New
See `CHANGELOG.md` ("Unreleased" on `main`). In short:
- **Requirements in plain Python** (G-BEHAVIOR.DEMAND): a short form (a marked function) and a
  long form (a class with values of its own and stricter versions), several demands with cases,
  `always` and `implies`, warnings for unmarked top-level functions and the mark `@unsafe`.
  Guide: `docs/requirements.md`.
- **Values and ports connected** (G-CONNECT.VALUE): `bind`, values declared from a value of a part,
  an own port handed on to a part inside, `connect` to a port of a reused part,
  `assert_constraint` and `Expression` for relations and formulas, with checks of kinds and
  directions. Examples: `examples/irrigation.pyoil`, `examples/relations.pyoil`.
- **Two files, one model** (G-IMPORT.PAIR): a model file imports definitions from another file in
  the same folder; the pair translates and the pilot checks both results together; every wrong
  import is reported with file, line, reason and the chain of importing files. Guide:
  `docs/imports.md`.
- **A member declared again** (G-REDEFINE): an attribute, a part or a port that replaces an
  inherited one is written as a redefinition (`attribute :>> power : Integer default = 100;`).
  `redefines(Class.member)` may name a class that inherits the member. README section
  "Declaring a member again".
- **Prototype, not verified:** the overlay (`python -P -m snakeoil.overlay`), which runs a model
  that builds parts or requirements by code once, in a box (Linux, `bwrap`), and writes a plain
  model to translate. Its goals G-OVERLAY.* are proposed only.

## Changed
The output of existing models changes:
- Every plain value is written `default =`, so that a class below may state another one. A formula
  or a bound end stays `=`.

Models accepted by 0.1.0 can be refused now:
- A member declared again that cannot replace the inherited one (another kind, a type that does not
  fit, a port written `Port[...]` or `@port`, a new value for a formula or a bound end) is an error.
  A relation with the name of an inherited one gets a warning. Such a member may need a new name.
- A definition of another file has to be imported to be named (subject, requirement parameter,
  `Ref[...]`, `Many[...]`); reaching it only through an import of another file is no longer enough.
- A requirement named like an imported definition or module is an error (before, the pilot rejected
  the result).
- A top-level function without a mark gives a warning.
- `a: P = P()` on a port member is a value now (REQ-SYN-071); before it was an error.

## Fixed
- FB-01: `redefines(Class.member)` means the class of that file, not one of the same name in
  another file.
- FB-04: a member declared again no longer gives two members of one name.

## Resolved feedback
- FB-01: definitions of the same name in two files (G-IMPORT.PAIR, OC-5; REQ-IMP-*).
- FB-04: a member declared again is written as a redefinition (G-REDEFINE; REQ-STR-048 to 050,
  REQ-DGN-052 to 055, REQ-SRD-138, REQ-SWR-072; changed REQ-SWR-006, REQ-SWR-043, REQ-SRD-070).

## Goals
- **G-REDEFINE** (iteration goal): a subclass that declares a member of its general class again gets
  a result that says the new one replaces the old one, as Python does. Exit criterion: OC-1 to OC-4.
  Merged as `e6663dd`; verified with accepted deviations (six runs, decided by maldun 2026-12-29).
  Deploy and Validate are open. Out of scope: see `goals/G-REDEFINE/goal.md`.
- The next three are subgoals; their parents G-BEHAVIOR, G-CONNECT and G-IMPORT are still open.
- **G-BEHAVIOR.DEMAND**: a programmer states what a requirement demands in ordinary Python.
  Closed; verified with accepted deviations (reports 7 and 8, signed 2026-12-26). Validate closed
  without waiting for the user tests (`goals/G-BEHAVIOR.DEMAND/validation-tests.md`): not validated.
- **G-CONNECT.VALUE**: values are equal or related; a closed, reusable part hands its port on.
  Verified with accepted deviations (report 2 for variants 1, 2 and the ports; report 5 for
  variant 3, approved 2026-12-27). Deploy and Validate are open; VAL-005 is postponed by maldun
  (2026-12-26) without a date.
- **G-IMPORT.PAIR**: two files in one folder, an engine and a car. Closed (accepted by maldun
  2026-12-28); verified with accepted deviations (report 2). Not validated: VAL-006 is open
  (`goals/G-IMPORT.PAIR/validation-tests.md`).
- Provisional requirements in the scope of G-REDEFINE: none.

## Verification of this combination
- The tree of `e6663dd` is that of `a44958f`. All 15 steps of `stages.yaml` passed on `ed94127`
  (after it only documents changed), the pilot steps included: 1145 unit, 1130 acceptance, 21
  integration, 2 + 13 + 87 + 18 large checks. The merge gate passed on `a44958f` (approval by
  maldun). Local runs on the development machine, not CI.
- On `e6663dd`: 18 smoke tests with the real pilot passed
  (`deployment/current-state.md`).

## Feedback deliveries during the goals
- See the goal records and `implementation-log.md`; FB-01 was delivered by G-IMPORT.PAIR, FB-04 by
  G-REDEFINE (T-88 to T-95).

## Known issues and open deferrals
Details and proposed fixes: `known-issues.md`.
- **KI-01 (major):** two different classes of the same name, from two files, below one class that
  renamed the member of one: a mark below gets the plain name. The pilot rejects the text, or, if
  the other member is a part, accepts it and redefines the wrong member. Exit code 0. No `.pyoil`
  file of the repository has this shape.
- KI-02 (low): below a class that renamed one member, a declaration is written `:>> engine` instead
  of naming both; the pilot accepts both texts; no test pins either form.
- KI-03 (low): two checks of A-99 are missing.
- KI-04 (low, records): nine requirements of G-REDEFINE have no place in the node tree.
- Nested part classes and interfaces declared again are written without `:>>`.
- G-CONNECT.VALUE: F-35 to F-38 were fixed after its fifth verification report, without an
  independent check.
- Not validated by users: G-REDEFINE, VAL-005 (postponed), VAL-006, the user tests of
  G-BEHAVIOR.DEMAND.
- Imports: `import *`, `as`, dotted and relative imports of model files are refused as "not
  supported yet"; names through a module move to G-OVERLAY.PLAIN.
- Connections: deeper paths (`a.b.c`) are no end of `bind` or `connect` yet. Units are not checked
  in relations.
- The overlay is a prototype; what it still loses is listed in `docs/requirements.md`.
- No CI, no build artifact; the secrets scan and the security scanners (bandit, semgrep,
  pip-audit) are deferred to G-CONCEPT.DIST (maldun, 2026-12-24).
- No deferred requirements (TD-nn) are recorded.
- The known limits of 0.1.0 that are not named above still hold (`CHANGELOG.md`, 0.1.0).

## For deployment (Phase 6)
- Artifact: none (decided for G-MVP; distribution is G-CONCEPT.DIST). Users check out the tag.
- Target: the development machine; Linux with Python 3.12, podman or docker for the pilot, `bwrap`
  for the overlay.
- After a fresh clone: `./dev venv`, `./dev image`, `tools/link_examples.sh`; the pilot and the OMG
  release are fetched by tag, or restored with `tools/pilot_backup.sh restore`.
- Smoke tests: `tests/smoke/` (18 checks, `-m large`).
- Rollback: `v0.1.0`.

## Before tagging (for maldun)
1. Choose A or B.
2. Reconcile `docs/release-v0.2.0`: this file has the same path there, and this one holds its
   content, so keep this one. `CHANGELOG.md` differs too: take the text of `main` under the heading
   `[0.2.0]`.
3. Set `version` to 0.2.0 in `pyproject.toml`, `CITATION.cff` (with `date-released`) and
   `tools/make_sbom.py`, run `python3 tools/make_sbom.py`, replace "[Unreleased]" in
   `CHANGELOG.md` with "[0.2.0] - <date>", set the date here, and commit.
4. Tag (command above).

Approved by: Mal'Dun Finsterschreck
Date: 2026-12-29
