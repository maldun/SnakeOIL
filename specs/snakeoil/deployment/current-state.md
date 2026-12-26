# Current-state deployment: SnakeOIL (goal G-BEHAVIOR.DEMAND)

Kind: current state. Not a release: no tag, no artifact. Not validated.

- **Commit:** `4dce32a` on `goal/behavior` (2026-12-26). Not merged into `main`.
- **Checked on it** (2026-12-26, a fresh local clone, Python 3.12.16, `third_party/` and `.venv` linked from the main checkout; no CI): smoke tests against the real pilot 18 passed; all 19 `.pyoil` files under `examples/` translate. All stages passed for the merge, see `merge-request-g-behavior-demand.md`.
- **User documentation:** `docs/requirements.md` (demand forms and versions, mistakes, helpers and `unsafe`, limits, overlay). It was written after `4dce32a`. Its five Python examples translate, pass `mypy --strict` and are accepted by the pilot.
- **How to reach it:** check out the commit, then as below. There is no server and no install.
- **Rollback:** check out an earlier commit; `v0.1.0` is the last tagged state.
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

## Known gaps
- The overlay can lose a requirement with exit code 0 (V-32, V-33, two forms of T-73, V-35; accepted by maldun, moved to G-OVERLAY). Listed for users in `docs/requirements.md`.
- No secrets scan of the history (deferred to G-CONCEPT.DIST).
- No validation criterion yet (P-8).
- The other forms of the language (structure, actions, state machines) have no user guide; see `examples/` and `docs/deviations.md`.
