# Prototype status: G-MVP (living prototype)

Single source for what the demonstrator can show. Updated with every task, plan amendment and merge.

Demonstrator deployed at: specs/snakeoil/deployment/current-state.md · Last updated: verification of slice 8 (T-41, A-19), 2026-11-30

| Part / feature | Requirement IDs | State (mock / real / not yet / retired) | Made real by task | Commit | Date | Notes |
|---|---|---|---|---|---|---|
| Syntax sketch of Snake | FR-1, FR-2, FR-3 | mock | – | – | 2026-11-16 | Two files, no tooling; round 01 |
| Thermostat original example pair | FR-1, FR-2, FR-3, FR-4, FR-5 | mock | – | – | 2026-11-16 | Round 02; two files, expected SysML now ACCEPTED by the pilot (round 03); type hints, unit type, signature ports |
| ./dev entry script (N-6) | REQ-ENV-003 to 008 | real | T-02 | see git log | 2026-11-16 | test, lint, types, venv, image, exec; dry run |
| Container recipe and pins (N-6) | REQ-ENV-001, REQ-ENV-002 | real | T-01 | see git log | 2026-11-16 | Containerfile, tools/pins.toml |
| Check one file (verdict, messages, exit codes) | REQ-CHK-001 to 005, 011 | real | T-03 | see git log | 2026-11-16 | runs against a fake runner; real pilot runner in T-06 |
| Fetch the OMG examples | REQ-CHK-006 to 008 | real | T-04 | see git log | 2026-11-16 | fake downloader in tests; real network download tried in T-06 |
| Corpus run | REQ-CHK-009, REQ-CHK-010 | real | T-05 | see git log | 2026-11-16 | fake runner in tests |
| Reference check (pilot in podman) | FR-10, NFR-5, REQ-CHK-001 | real | T-06 | see git log | 2026-11-16 | real pilot in the container; Flashlight accepted, broken file rejected |
| Vocabulary of the language (N-1) | REQ-LIB-001 to 008 | real | T-07 | see git log | 2026-11-16 | Part, attribute, Port, In, Out, port; the example model passes strict mypy |
| Diagnostics (N-4) | REQ-DIA-001 to 007, IF-004 | real | T-08 | see git log | 2026-11-16 | problem record, format, order, reserved names |
| Structure reader (N-2, N-2.1) | REQ-SRD-001 to 008, IF-002, REQ-RDR-001, 002 | real | T-09 | see git log | 2026-11-16 | reads the example into parts, ports, unit types; problems follow in T-10 |
| Reader problems (N-2, N-2.1) | REQ-SRD-009 to 012, REQ-RDR-003 to 006 | real | T-10 | see git log | 2026-11-16 | wrong models give messages with place and name |
| Structure writer (N-3, N-3.1) | REQ-SWR-001 to 012, REQ-WRT-001, 002 | real | T-11 | see git log | 2026-11-16 | writes SysML equal to the golden file from the stand-in model |
| Names in the SysML text (A-03) | REQ-SWR-013 to 015, REQ-SRD-013 | real | T-13 | see git log | 2026-11-16 | keywords, odd names and package names are quoted; collisions are errors |
| Requirement vocabulary and reader (N-1, N-2.2) | REQ-LIB-009 to 012, REQ-RQR-001 to 016, REQ-RDR-007 to 009, IF-006 | real | T-14, T-15, T-16 | see git log | 2026-11-17 | requirement classes and constraints read into expression trees; writer follows in T-17 |
| Requirement writer and translate with requirements (N-3.2) | REQ-RQW-001 to 013, REQ-WRT-004, 005, REQ-RQT-001 to 005, REQ-SYN-004, 005, 008, 011 | real | T-17, T-18 | see git log | 2026-11-17 | the example with requirements translates; the real pilot accepts it |
| Requirement ids and constraints checked (A-04) | REQ-RQR-017 to 019 | real | A-04 | see git log | 2026-11-19 | repeated or empty id, second constraint: error; no constraint: warning |
| Requirement class forms and messages (A-05, A-06) | REQ-RQW-012, 014, 015, REQ-RQR-020 to 024 | real | A-05, A-06 | see git log | 2026-11-19 | prose as block comment, unconstrained name, silent forms reported, source names in messages |
| Translate command (structure) | REQ-TRN-001 to 003, REQ-WRT-003, FR-2 | real | T-12 | see git log | 2026-11-16 | the example translates and the real pilot accepts it; requirements and behavior follow in slices 3 and 4 |
| Flashlight structure (N-1, N-2.1, N-3.1; slice 4) | REQ-LIB-013 to 017, REQ-SRD-014 to 022, REQ-SWR-016 to 021, REQ-WRT-006, REQ-STR-011 to 015, REQ-RDR-011, REQ-REF-004 (structure half) | real | T-19 to T-23 | see git log | 2026-11-24 | attribute and port definitions, typed and conjugated ports, nested parts, interfaces; the lamp example and the Flashlight structure port are accepted by the real pilot; actions follow in slice 5; deviations: docs/deviations.md |
| Flashlight actions (N-1, N-2.1, N-3.1; slice 5) | REQ-LIB-018 to 021, REQ-SRD-029 to 041, REQ-RDR-012, REQ-SWR-022 to 029, REQ-WRT-007, REQ-STR-016 to 020, REQ-REF-004 (full) | real | T-24 to T-28 | see git log | 2026-11-27 | action definitions, nested actions, parameters, succession flows, action usages, performs in parts and interfaces; the whole Flashlight port (structure and actions) translates and the real pilot accepts it; protected checks installed by the owner (98bcec7, tag `plan-baseline-slice5`); verified with findings, F-1 to F-5 fixed; deviations D-7 to D-9 |
| State machines and the Snake model (N-1, N-2.1, N-3.1; slice 6) | REQ-LIB-022 to 024, REQ-SRD-047 to 056, REQ-RDR-013, REQ-SWR-030 to 035, REQ-WRT-008, REQ-BEH-001 to 006, REQ-REF-006 | real | T-29 to T-33 | see git log | 2026-11-28 | `StateMachine`, `State`, `on_entry`, `on_exit`, `transition`; the state definition has a `ref` to the subject and guards read its features (A-16); `examples/snake.pyio` translates to the golden text and the real pilot accepts it; protected checks installed by the owner; verified with findings (`verification-report-slice6.md`, F-1 to F-3, F-5, F-7 fixed); deviation D-10 (`@staticmethod`) |
| Structure forms of the corpus (N-1, N-2.1, N-3.1; slice 7) | REQ-LIB-025 to 029, REQ-SRD-059 to 070, REQ-RDR-014, REQ-SWR-037 to 043, REQ-WRT-009, REQ-STR-021 to 027, REQ-REF-007 | real | T-34 to T-38 | see git log | 2026-11-29 | `Ref`, `Many`, `abstract`, `subsets`, `redefines`, bases as general types, attribute definition members; the four `examples/corpus_*.pyio` translate to the golden texts and the real pilot accepts them; verified with findings (`verification-report-slice7.md`); deviations D-11, D-12 |
| Package forms of the corpus (N-1, N-2.1, N-3.1; slice 8) | REQ-SYN-030 to 037, REQ-LIB-030 to 033, REQ-RDR-015, REQ-SRD-071 to 086, REQ-WRT-010, REQ-SWR-044 to 053, REQ-STR-028 to 034, REQ-REF-008 | real | T-39 to T-41 | 4869586 | 2026-11-29 | library imports (`from snakeoil.lib.isq import ...`, `from snakeoil.lib import isq`), `public_import`, aliases, `comment(...)`, docstrings as `doc` (A-18, nine goldens amended; A-19), `@private` / `@public`; `examples/corpus_packages`, `corpus_comments`, `corpus_documentation` translate to the goldens and the real pilot accepts them; verified with findings (`verification-report-slice8.md`; F-1: unknown library member passes translate, the pilot rejects); deviation D-13 proposed |
| Requirement formal part | FR-3 | not yet | – | – | – | |

States: `mock` = reviewable draft, no product guarantees; `real` = made by a normal task; `not yet` = nothing to show; `retired` = removed at the MVP.
