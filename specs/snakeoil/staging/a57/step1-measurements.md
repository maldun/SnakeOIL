# A-57 staging, step 1: measurements (2026-12-21)

Read-only. Done in a copy of the repository in the scratchpad (not in the repository). The
change tried is `staging/a57/experiment.diff`: `camel`, `lower_camel` and `upper_camel` return the
name unchanged, and the generated port definition is `<owner>_<port>_Port`. Nothing else was
changed (the first-letter rule of the derived names was left as it is).

## 1. Expected outputs of the checks
Fast checks (`tests/unit`, `tests/acceptance`, `tests/integration`, the stage-1 selection):
1212 pass before the change; with it **96 fail, 1116 pass** (70 large checks not run).

| Where | Failing checks | Files | Protected |
|---|---|---|---|
| `tests/acceptance` | 77 | 26 | yes (staged patch) |
| `tests/integration` | 5 | 3 | yes (staged patch) |
| `tests/unit` | 14 | 6 | no (I fix them) |
| `tests/helpers/lamp_model.py` | breaks 2 of the checks above through its port definition name | 1 | yes |

What the failures are (read from the assertion messages): the package name (`package Thermostat`
against `package thermostat`) in most of the golden outputs of the examples; member names
(`maxSafe`, `powerOn`); the generated port definitions (`HeaterStatusPort`, `HeaterCoilPowerOnPort`);
and names in expressions and transitions (`snakeGame.keyIn`). Nothing failed with an exception
of the product: no check found a case where the names as written break the writer.
The 70 large checks (pilot, podman) were not run; they include the comparison with the OMG
originals, which need the conversion step of A-57 point 2 first.

## 2. `writer/hiding.py`
It has no naming rule of its own: the writer hands it the spelling functions (`Spelling` in
`writer/structure.py`, `member=lower_camel`), so it follows the change. Its checks (hidden names,
`test_library_features`, the A-35 findings) pass unchanged. One effect to know: the library
sets are in SysML spelling (`timeOfLastUpdate`), and a model name in snake case is no longer
converted into a library name, so some models that were refused or flagged before pass now; the
reverse (a new clash) cannot happen with names as written. To check in the dry run with the pilot.

## 3. Consequence for the plan
- The staged patch touches 29 protected check files and one helper, not 8 as the amendment text
  said (8 files mention camel case by name; the golden outputs are in many more).
- Goldens of the 14 examples: regenerate, then review the diff by hand against the old outputs
  (names only).
