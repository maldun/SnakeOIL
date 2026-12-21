# Staging of slice 9 (RequirementDerivationExample)

Written 2026-12-01 by the agent for maldun. Nothing here is installed. Steps (from the repository root):

1. `bash specs/snakeoil/staging/slice9/install-slice9.sh` (red tests, the golden file; patches one line of `test_if_002_slice8.py`, see the script)
2. `bash specs/snakeoil/staging/slice9/patch-if-002-v8.sh` (contract IF-002 v8)
3. `bash specs/snakeoil/staging/slice9/patch-test-requirements-slice9.sh` (TR-SL9-001..005 into the protected `test-requirements.md`)
4. paste `specs/snakeoil/prototype/proposed-prototype-test-prt18.yaml` into `prototype-tests.yaml`
5. `git add -A && git commit`, then `git tag plan-baseline-slice9`.

Expected after the install: the new checks are red (26 in `tests/` plus `test_if_002_slice8.py::test_if_002_v6_changed_and_new_types_have_the_documented_fields`, which fails until T-44 adds the model types); everything else passes. `model-v8.patch` holds the dataclasses of IF-002 v8 that T-44 applies to `src/snakeoil/model.py`.
