# Amendment A-11 (approved): behavior of slice 4 that only the code defined

Status: **approved by maldun, 2026-11-25** and applied: the wording is in the requirement files of N-2.1 and N-3.1, the scenarios in `test-spec.md`, the satisfy links in `architecture.sysml`, the D-6 row in `docs/deviations.md`, the mirrors regenerated. Open for the owner: the protected `test-requirements.md` change (`dev-staging/a11-test-requirements.patch`). The requirements stay `Draft` (a status is set by people).
Kind: wording amendment (specification follows implemented behavior; two behaviors were decided by the owner on 2026-11-24).
Source: slice 4 verification, finding F-6 (`verification-report-slice4.md`), rows "Slice 4 (F-6)" in the "Unspecified behavior" table of `implementation-log.md`.
Drafted: 2026-11-25. Requirements stay `Draft` until the owner approves them.

## Overview

| # | Behavior | Decision | Requirement | Check |
|---|---|---|---|---|
| 1 | an interface end names a nested part that comes **before** the `connect` line | keep (recommended, approve) | REQ-SRD-020 changed | TC-SRD-023 |
| 2 | only a **direct** nested part and one of its ports is an end; `A.B.p` is an error | keep (approve) | REQ-SRD-020 changed | TC-SRD-023 |
| 3 | a nested class is a part usage only if `Part` is its **only** base and the header has **no keywords** | keep (approve) | REQ-SRD-018 changed | TC-SRD-024 |
| 4 | a nested part's usage name always starts with a lower-case letter; the port definition written for a port of a nested part is named after the **owner path** | keep (approve) | REQ-SWR-019, REQ-SWR-008 changed | TC-SWR-023 |
| 5 | both ends of one interface are the same port | **decided**: accepted with a warning | REQ-SRD-025 new | TC-SRD-026 |
| 6 | `connect(...)` outside a part class; other top-level statements | **decided** (level 2): error for `connect`, warning for the rest | REQ-SRD-026, REQ-SRD-027 new | TC-SRD-027, TC-SRD-028 |

Also recorded (found by verification, already fixed and covered by free unit tests, no new wording needed beyond the items above): F-7a `a, b = connect(...)` is an error, F-7b `snakeoil.connect(...)` is an error with a hint, F-7e a default on a port definition feature is an error, F-7d a nested `@requirement` class gets one error, not two. They fall under the existing problem requirement REQ-RDR-006; the new wording is REQ-SRD-024 (F-7a, F-7b) and REQ-SRD-028 (F-7e); F-7d needs none.

## Changed requirements

### REQ-SRD-018 – Nested part usages (changed)
- Text: The StructureReader shall read each class nested in a part class, whose only base is Part and which has no keyword in its class header, as a part usage with its own members in source order.
- Rationale: Nesting may be several levels deep. Example: `User` inside `Context`. A nested class with another or a second base, or with a header keyword such as `metaclass=`, is not a part usage and is an error naming the class (REQ-SRD-023). A nested requirement class is reported only by the requirement reader (REQ-RQR-022).
- History: slice 4 draft, 2026-11-19; A-11 proposed 2026-11-25

### REQ-SRD-020 – Unknown interface end (changed)
- Text: If an end of connect is not a port of a nested part that is a direct member of the same part class and comes before the connect assignment, then the StructureReader shall report an error naming the end and its line.
- Rationale: Example: `connect(User.nothing, Flashlight.on_off_cmd_port)`. A connect that stands before the nested classes it names is an error (the ends are not defined yet, as in Python itself). A path through a second nested part, `Outer.Inner.port`, is not a valid end. Deeper paths are not supported in this slice (documented as a limit in `docs/deviations.md`, D-6).
- History: slice 4 draft, 2026-11-19; A-11 proposed 2026-11-25

### REQ-SWR-019 – Nested part usages (changed)
- Text: The StructureWriter shall write a nested part as `part name { ... }` with its members inside, one indentation step deeper, and its name with a lower-case first letter in camel case.
- Rationale: Example: `ReflectingSource` gives `part reflectingSource {`. The first letter is lower-cased even if the class name has no underscore.
- History: slice 4 draft, 2026-11-19; A-11 proposed 2026-11-25

### REQ-SWR-008 – Declarative port definitions (changed)
- Text: The StructureWriter shall write a declarative port as a port definition named after its owner and the port, with one directed feature, and a port usage typed by it.
- Rationale: REQ-STR-008. The owner is the part, followed by the names of the nested parts around the port; the port name is written in upper camel case. Example: port power_on of Heater gives `port def HeaterPowerOnPort { in powerOn : Boolean; }`; the same port in the nested part Coil of Heater gives `port def HeaterCoilPowerOnPort`. The same rule holds for signature ports (REQ-SWR-009).
- History: –; A-11 proposed 2026-11-25

## New requirements

### REQ-SRD-023 – Nested class that is no part usage
- Level: low   Subject: StructureReader   Group: Problems   Parent: REQ-RDR-006
- Text: If a class nested in a part class has a base other than Part alone, or a keyword in its class header, then the StructureReader shall report an error naming the class and its line.
- Rationale: Example: `class E(Part, metaclass=type)`. No such class is read as a part usage.
- Priority: Must   Verification method: Test   Verified by: TC-SRD-024   Status: Draft

### REQ-SRD-024 – Malformed interface statement
- Level: low   Subject: StructureReader   Group: Problems   Parent: REQ-RDR-006
- Text: If a connect assignment in a part class has no single name as its target, is not written as `connect(...)` with the imported name, or does not have exactly two ports as positional arguments, then the StructureReader shall report an error naming the statement and its line.
- Rationale: Examples: `a, b = connect(A.p, B.q)`, `snakeoil.connect(A.p, B.q)`, `connect(A.p)`. No such statement is dropped silently.
- Priority: Must   Verification method: Test   Verified by: TC-SRD-025   Status: Draft

### REQ-SRD-025 – Interface from a port to itself
- Level: low   Subject: StructureReader   Group: Problems   Parent: REQ-RDR-006
- Text: If both ends of a connect are the same port, then the StructureReader shall read the interface and report a warning naming the interface and its line.
- Rationale: Owner decision 2026-11-24. The SysML pilot (2026-09.1) accepts such an interface and the standard has no rule against it that we found, so the translation goes on. Repeated interfaces over the same two ports are accepted without a message; two interfaces of the same name are an error (REQ-SWR-015). Example: `echo = connect(A.p, A.p)`.
- Priority: Must   Verification method: Test   Verified by: TC-SRD-026   Status: Draft

### REQ-SRD-026 – Connect outside a part class
- Level: low   Subject: StructureReader   Group: Problems   Parent: REQ-RDR-006
- Text: If a connect assignment stands at the top level of a file, then the StructureReader shall report an error naming the assigned name and its line.
- Rationale: Owner decision 2026-11-24 (level 2). An interface belongs inside the part class that holds the ports. Example: `x = connect(Room.A.p, Room.A.p)` at the top level.
- Priority: Must   Verification method: Test   Verified by: TC-SRD-027   Status: Draft

### REQ-SRD-027 – Ignored top-level statements
- Level: low   Subject: StructureReader   Group: Problems   Parent: REQ-RDR-006
- Text: If a statement at the top level of a file is no import, no docstring, no class and no function definition, then the StructureReader shall report a warning that the statement is not part of the model and is ignored, naming it and its line.
- Rationale: Owner decision 2026-11-24 (level 2). Function definitions stay silent, because a function may hold a class that the requirement reader reports itself (TC-RQR-022). Example: `y = 5` and `print("hi")`. Nothing is executed (REQ-SRD-001).
- Priority: Must   Verification method: Test   Verified by: TC-SRD-028   Status: Draft

### REQ-SRD-028 – Default on a port definition feature
- Level: low   Subject: StructureReader   Group: Problems   Parent: REQ-RDR-006
- Text: If a feature of a port definition has a default value, then the StructureReader shall report an error naming the feature and its line.
- Rationale: A port feature has no default in this slice. Example: `a: Port[Out, float] = 1.0`.
- Priority: Must   Verification method: Test   Verified by: TC-SRD-029   Status: Draft

## Scenarios to add to `test-spec.md`

All scenarios exist as free unit tests today (`tests/unit/test_f6_decisions_slice4.py` and `tests/unit/test_verification_findings_slice4.py`). For the requirements they are the checks; promoting them to protected acceptance tests is the owner's choice (they would be staged for installation as for A-09).

| Test ID | Verifies | Given | Then | Unit test today |
|---|---|---|---|---|
| TC-SRD-023 | REQ-SRD-020 | a part with a connect before its nested part, and one with the end path `Outer.Inner.p` | one error per end naming it at the statement line; no interface | `test_f6_a_connect_before_its_nested_parts_is_an_error`, `test_f6_an_end_deeper_than_one_nested_part_is_an_error` |
| TC-SRD-024 | REQ-SRD-023, REQ-SRD-018 | `class E(Part, metaclass=type)` nested in a part | one error naming E at its line | `test_f7c_class_keywords_of_a_nested_part_are_an_error` |
| TC-SRD-025 | REQ-SRD-024 | `a, b = connect(...)` and `snakeoil.connect(...)` in a part | one error each, the second naming connect | `test_f7a_...`, `test_f7b_...` |
| TC-SRD-026 | REQ-SRD-025 | `echo = connect(A.p, A.p)` | warning at the line; the text has `interface echo connect a.p to a.p;` | `test_f6_a_port_connected_to_itself_is_accepted_with_a_warning` |
| TC-SRD-027 | REQ-SRD-026 | `x = connect(...)` at the top level | one error naming x | `test_f6_a_connect_outside_a_part_class_is_an_error` |
| TC-SRD-028 | REQ-SRD-027 | `y = 5`, `print("hi")` and a function at the top level | warnings for the first two, none for imports, docstring, function | `test_f6_other_top_level_statements_give_a_warning` |
| TC-SRD-029 | REQ-SRD-028 | `a: Port[Out, float] = 1.0` in a port definition | one error naming a | `test_f7e_...` |
| TC-SWR-023 | REQ-SWR-008, REQ-SWR-019 | a nested part `Coil` of `Heater` with a declarative port, and a nested part whose class name has no underscore | `port def HeaterCoilPowerOnPort` is written and used; the usage is `part coil {` | `test_f1_ports_declared_in_a_nested_part_get_their_port_definitions` (names checked by the structure of the text, not by the exact name; the exact name is the new scenario) |

Note: TC-SWR-023 needs one extra assertion (the exact name `HeaterCoilPowerOnPort`); the unit test today checks only that every used port type is defined. I propose to add it when the test is promoted.

## Also needed for approval

- `docs/deviations.md`: new row D-6 "paths through nested parts as interface ends (`A.B.p`)" with "not yet expressible; planned if a corpus example needs it" (REQ-SRD-020).
- `trace_check` and `model_sync.py --write` after the requirement files are changed.
- The "Unspecified behavior" rows of slice 4 in `implementation-log.md` are then marked as specified (A-11).

## What I could not decide for you

- Items 1 to 4 are written as "keep the code's behavior". If you want another rule (for example connect before nested parts allowed), the wording and the code change together.
- Whether the new requirements are `Must` (as drafted) or `Should`.
- Whether the checks stay free unit tests or become protected acceptance tests.
