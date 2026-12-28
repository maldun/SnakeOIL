# Reuse map: G-IMPORT.PAIR

Sign with: M-x requirement-sign

Mode: review as usual (maldun, 2026-12-27, chat)
Reviewed by: Mal'Dun Finsterschreck
Date: 2026-12-27
Prototype branch: prototype/import at `10a62c8` · Foundation: already in `goal/import.pair` through `goal/connect.value`; reviewed at `0620b31`
The decisions below are the agent's proposals until this map is signed. `reuse-map.md` is the signed map of G-BEHAVIOR.DEMAND and stays unchanged. Task numbers follow with `plan.md`.

Evidence for all modules at `0620b31`: 2080 fast tests pass; ruff, `mypy --strict` and complexity 8 pass. The 21 tests of round 04 are the agent's own; no protected test covers an import yet. The slow tests with the pilot were not run on this state.

| Module / file group | Requirement IDs | Decision | Task | Reason and evidence | Stand-in for |
|---|---|---|---|---|---|
| `model_set.py` (440 lines) | REQ-IMP-001, 002, 005, 007 to 016, 021 | keep+tests | open | finds, orders and reads the files; the messages were read one by one by maldun in round 04. To do: the words "not supported yet" (014) | – |
| `support/imports.py` (106 lines), with its use in `reader/structure.py`, `reader/requirements.py`, `reader/states.py` | REQ-IMP-018, 019, 020 | adapt | open | `FileImports.parts` holds every reachable part by its bare name. This causes FB-01 and the new finding below. To do: names a file may write apart from parts that are only reachable; `redefines` compares definitions through `support/inheritance.py`, which G-CONNECT built for this | – |
| `refcheck/together.py` (81 lines) | REQ-IMP-023, 024 | keep+tests | open | small, one purpose, the pilot runner is replaceable in tests | – |
| `translate.py`, writing of several results | REQ-IMP-005, 006, 016 | keep+tests | open | works. Known gap of round 04: if the disk is full in the middle, results already written stay | – |
| `module_names.py` (68 lines) | FR-23 | keep | – | belongs to G-OVERLAY.PLAIN; stays as it is, `import engine as e` goes on working | – |
| `examples/import_pair/`, `rounds/04/try/` | REQ-IMP-003, 004, 022 | keep | open | inputs of the acceptance tests; adopted by maldun in the carry-over | – |

## Finding of this review: a name that is not imported is accepted
`cars.pyoil` has `Engine` and `Car`. A file with only `from cars import Car` can use `Engine` as the subject of a requirement, as the parameter of a requirement function and as the subject of a state machine: exit code 0, no message. The result says `subject e : Engine;` without an import of `Engine`. Python and its checkers report an undefined name. As the type of a member, as a base class and in `redefines` it is refused correctly. Tried at `0620b31`, without the pilot. No requirement covers it; proposed: REQ-IMP-025.

## For the plan
`model_set.py` and `module_names.py` belong to no node in `decomposition.yaml` (protected). Proposal: N-0, next to `translate.py`.
