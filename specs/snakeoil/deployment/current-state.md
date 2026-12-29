# Current-state deployment: SnakeOIL (`main`)

Kind: current state. Not a release: no tag, no artifact. Not validated.

Release deployment: `v0.2.1`, see `deployment-record-v0.2.1.md`.

- **Commit:** `e6663dd` on `main` (2026-12-29), the merge of G-REDEFINE. It holds G-BEHAVIOR.DEMAND, G-CONNECT.VALUE, G-IMPORT.PAIR and G-REDEFINE. Its tree is that of `a44958f`, the branch tip.
- **Checked on it** (2026-12-29, local, no CI, a clean clone with `.venv` and `third_party` linked from the main checkout): the 16 `.pyoil` files directly under `examples/` translate; the pilot accepts `examples/irrigation.pyoil`, `examples/relations.pyoil` and a model with a member declared again; the 18 smoke tests pass with the real pilot (74 s).
- **Not run again on `e6663dd`:** the other stages of `stages.yaml`. All 15 steps passed on `ed94127` (only documents changed after it), and the merge gate passed on `a44958f`. The `.pyoil` files in the subfolders of `examples/` were not translated one by one.
- **User documentation:** `docs/requirements.md` (requirements, overlay), `docs/imports.md` (two files), and the README sections "Connecting values and ports", "Relations and formulas" and "Declaring a member again".
- **How to reach it:** check out the commit, then as below. There is no server and no install. After a fresh clone also `tools/link_examples.sh` (the OMG ports for the checks).
- **Rollback:** check out `1119f6c`, `main` before this merge; `v0.1.0` is the last tagged state.
- **Preflight:** there is no `deploy/preflight.sh`. Needed: Python 3.12; podman and the image `snakeoil-dev` for the pilot; Linux and `bwrap` for the overlay.

## Try it
```bash
./dev venv                 # once: Python 3.12 virtual environment in .venv
./dev image                # once: build the development image (JDK 21, Python 3.12)
export PYTHONPATH=src
.venv/bin/python -m snakeoil translate examples/thermostat.pyoil -o /tmp/out.sysml
.venv/bin/python -m snakeoil.refcheck check /tmp/out.sysml        # the OMG pilot says ACCEPTED or REJECTED
```
Exit codes of `translate`: 0 no error, 1 the model has an error (nothing written), 2 the translator failed.

## G-REDEFINE (2026-12-29)
- **Commit:** `e6663dd` on `main`, as above. Not a release, not validated.
- **Real run:** `Sport(Car)` declaring `power: attribute[int] = 100` again translates to `attribute :>> power : Integer default = 100;`, and `Car` has `default = 60`; the pilot accepts it.
- **Changed output:** every plain value is now written `default =`. A model accepted before may need a new name for a member.
- **Known gaps:** KI-01 to KI-04 (`../known-issues.md`). KI-01 gives wrong output with exit code 0.

## G-BEHAVIOR.DEMAND (2026-12-26)
Its own record: commit `4dce32a` on `goal/behavior`; 18 smoke tests with the real pilot passed, all `.pyoil` files under `examples/` translated, and the five Python examples of `docs/requirements.md` translate, pass `mypy --strict` and are accepted by the pilot.

### Known gaps (G-BEHAVIOR.DEMAND, 2026-12-26)
- The overlay can lose a requirement with exit code 0 (V-32, V-33, two forms of T-73, V-35; accepted by maldun, moved to G-OVERLAY). Listed for users in `docs/requirements.md`.
- No secrets scan of the history (deferred to G-CONCEPT.DIST).
- No validation criterion yet (P-8).
- The other forms of the language (structure, actions, state machines) have no user guide; see `examples/` and `docs/deviations.md`.

## G-CONNECT.VALUE (2026-12-28)
- **Commit:** `1059987` on `main` (now part of `e6663dd`). Not validated: VAL-005 is postponed by maldun (2026-12-26).
- **Checked:** `examples/irrigation.pyoil` (bind, declared values, own ports, `connect`) and `examples/relations.pyoil` (`assert_constraint`, `Expression`) translate without a message on `1059987`, and the pilot accepts both results.
- **Known gaps:** deeper paths (`a.b.c`) are no end of `bind` or `connect`; units are not checked in relations; F-35 to F-38 were fixed after the fifth verification report without an independent check. No user guide of its own: the README sections named above.
- **User tests:** `../goals/G-CONNECT.VALUE/validation-tests.md`.

### Earlier (its own record, before the merge)
- Real run on 2026-12-25 (G-CONNECT.VALUE, T-65): the drive of TC-CON-001 translates to `bind motor.speed = gearbox.input_speed;` without a message (pilot not run). Ends of `bind` are `member.name` only; own ports and `Class.name` follow in T-67 and T-68.
- Real run on 2026-12-25 (G-CONNECT.VALUE, T-66): the model of TC-CON-002 translates to `attribute shown_speed : Real = motor.speed;` without a message; the pilot accepts it (TC-CON-012, stage 4). A declared value is `member.name` of one value only; a formula is an error.
- Real run on 2026-12-25 (G-CONNECT.VALUE, T-67): the model of TC-CON-008 translates to an `interface check connect ...` that ends at `verifier.reader`, without a message (pilot not run). `Class.name` works as an end of `bind`, of a declared value and of `connect`.
- Real run on 2026-12-25 (G-CONNECT.VALUE, T-68): the box of TC-CON-005 translates to `bind reader = inner.pipe;` without a message; the pilot accepts the bindings of TC-CON-011 (stage 4). An own port is an end of `bind` by its plain name; `connect` still needs `part.port`.
- Real run on 2026-12-26 (G-CONNECT.VALUE, T-69): `bind(motor.speed, motor.speed)` with `motor: Motor` stops with exit code 1 and shows `motor: Motor = Motor()`.
- Real run on 2026-12-26 (G-CONNECT.VALUE, T-70): a `bind` of a `str` with a `float` and a `bind` of `Conjugate[P]` with `P` stop with exit code 1 and name both types or both ports (checks TC-CON-018 to 020, stage 1; pilot not run on them).
- Real run on 2026-12-26 (G-CONNECT.VALUE, T-71): `examples/irrigation.pyoil` translates and the real pilot accepts the result. All stages of `stages.yaml` pass locally.

## G-IMPORT.PAIR (2026-12-28)
- **Commit:** `53a4566` on `goal/import.pair`; its code is that of `6b1ec35`, merged into `goal/connect.value`. Not a release, not validated; merged into `main` since (part of `e6663dd`).
- **Checked:** all 15 stage steps on `6b1ec35`, among them 18 smoke tests with the real pilot (local, no CI). On `53a4566`, in a clean clone: the two files of the guide translate with its commands, and the pilot accepts both results together.
- **Rollback:** check out `12e37c9`, the parent before the merge.
- **User tests:** `../goals/G-IMPORT.PAIR/validation-tests.md`.

### Earlier (its own record, before the merge)
- Real run on 2026-12-27 (T-87, on `b757b45` plus the guide): the two files of `docs/imports.md` translate with the commands shown there, and the pilot accepts `car.sysml` and `engine.sysml` together. Guide for users: `docs/imports.md`.
- Try it: `mkdir -p /tmp/pair && PYTHONPATH=src <venv>/bin/python -m snakeoil translate examples/import_pair/singly/car.pyoil -o /tmp/pair/car.sysml`
- Known gap: if the disk is full in the middle of writing, results already written stay.
