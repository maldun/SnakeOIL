### TR-EFF-001 – Isolation of the effect checks
- Applies to: TC-EFF-001, TC-EFF-002, TC-EFF-003, TC-EFF-004, TC-EFF-005, TC-EFF-006, TC-EFF-007, TC-EFF-008, TC-EFF-009, TC-EFF-010, TC-EFF-011, TC-EFF-012, TC-EFF-013, TC-EFF-014, TC-EFF-015, TC-EFF-016, TC-EFF-017, TC-EFF-018, TC-EFF-019, TC-EFF-020, TC-EFF-021, TC-EFF-022, TC-EFF-023, TC-EFF-024, TC-EFF-025, TC-EFF-026, TC-EFF-027, TC-EFF-028, TC-EFF-029, TC-EFF-030, TC-EFF-031, TC-EFF-032, TC-EFF-033, TC-EFF-034, TC-EFF-035, TC-EFF-036, TC-EFF-037, TC-EFF-038, TC-EFF-039, TC-EFF-040, TC-EFF-041, TC-EFF-042, TC-EFF-043, TC-EFF-044, TC-EFF-045, TC-EFF-046, TC-EFF-048, TC-EFF-047
- Requirement: REQ-EFF-001
- Group: Effect checks
- Kind: setup
- Text: Each check shall write its models and results in a temporary folder of its own, use no network, and pass in any order and alone.
- Rationale: A model or a result left by another check could give a pass for a check that has not run its own translation.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft

### TR-EFF-002 – One fault in each faulty model
- Applies to: TC-EFF-014, TC-EFF-015, TC-EFF-020, TC-EFF-021, TC-EFF-028, TC-EFF-029, TC-EFF-031, TC-EFF-034, TC-EFF-036, TC-EFF-037, TC-EFF-038, TC-EFF-040, TC-EFF-043, TC-EFF-045, TC-EFF-048
- Requirement: REQ-EFF-014
- Group: Effect checks
- Kind: setup
- Text: Each faulty model shall differ from a model that translates without a message only by the one fault under test, shall be translated with `-o` to a path that does not exist before, and the check shall assert that the path still does not exist and that the message names the line of the fault as it stands in the model text.
- Rationale: A model with a second fault would pass for the wrong reason; "no file is written" can only be seen if the file was absent before.
- Credibility aspect: measurement conditions
- Verified by: known answer
- Status: Draft

### TR-EFF-003 – The pilot judges and resolves
- Applies to: TC-EFF-010, TC-EFF-018, TC-EFF-023, TC-EFF-024, TC-EFF-033, TC-EFF-047
- Requirement: REQ-EFF-023
- Group: Effect checks
- Kind: setup
- Text: The check shall run the pinned pilot release (2026-09.1) on the result, shall require 0 errors and no warning, and where the check names a reference (REQ-EFF-016, REQ-EFF-017, REQ-EFF-047) shall resolve it with the dump of the pilot.
- Rationale: The pilot accepts a wrong kind with a warning and accepts a plain argument name that means the wrong parameter (round 09); acceptance alone passes without the intended meaning.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-EFF-004 – Golden files of the pilot forms
- Applies to: TC-EFF-047
- Requirement: HR-035
- Group: Effect checks
- Kind: setup
- Text: The golden files shall be written by hand from text that the pilot has accepted and resolved, shall not be written by the translator under test, and no run shall rewrite them.
- Rationale: A golden file made by the translator agrees with it by construction.
- Credibility aspect: reference accuracy
- Verified by: inspection
- Status: Draft

### TR-EFF-005 – Order of the changes is seen
- Applies to: TC-EFF-005, TC-EFF-009, TC-EFF-010, TC-EFF-018
- Requirement: REQ-EFF-005
- Group: Effect checks
- Kind: setup
- Text: The check shall decide order by the line positions of the elements in the result, and for each order it checks it shall also translate the model with the source lines swapped and require a different result.
- Rationale: A check that holds for both orders is no check of the order.
- Credibility aspect: measurement conditions
- Verified by: known answer
- Status: Draft

### TR-EFF-006 – The models of the checks
- Applies to: TC-EFF-001, TC-EFF-002, TC-EFF-003, TC-EFF-004, TC-EFF-005, TC-EFF-006, TC-EFF-007, TC-EFF-008, TC-EFF-009, TC-EFF-010, TC-EFF-011, TC-EFF-012, TC-EFF-013, TC-EFF-014, TC-EFF-015, TC-EFF-016, TC-EFF-017, TC-EFF-018, TC-EFF-019, TC-EFF-020, TC-EFF-021, TC-EFF-022, TC-EFF-023, TC-EFF-024, TC-EFF-025, TC-EFF-026, TC-EFF-027, TC-EFF-028, TC-EFF-029, TC-EFF-030, TC-EFF-031, TC-EFF-032, TC-EFF-033, TC-EFF-034, TC-EFF-035, TC-EFF-036, TC-EFF-037, TC-EFF-038, TC-EFF-039, TC-EFF-040, TC-EFF-041, TC-EFF-042, TC-EFF-043, TC-EFF-044, TC-EFF-045, TC-EFF-046
- Requirement: REQ-EFF-001
- Group: Effect checks
- Kind: setup
- Text: The models shall be built from one helper in `tests/helpers` that holds the pomodoro model and the fixed choice, so that a check names only what differs from it.
- Rationale: One copy of the base model keeps the checks comparable; a copy that drifts changes what a check proves.
- Credibility aspect: stand-in fidelity
- Verified by: inspection
- Status: Draft

### TR-EFF-007 – Exact lines
- Applies to: TC-EFF-001, TC-EFF-002, TC-EFF-003, TC-EFF-004, TC-EFF-005, TC-EFF-006, TC-EFF-007, TC-EFF-008, TC-EFF-009, TC-EFF-010, TC-EFF-011, TC-EFF-012, TC-EFF-013, TC-EFF-014, TC-EFF-015, TC-EFF-016, TC-EFF-017, TC-EFF-018, TC-EFF-019, TC-EFF-020, TC-EFF-021, TC-EFF-022, TC-EFF-023, TC-EFF-024, TC-EFF-025, TC-EFF-026, TC-EFF-027, TC-EFF-028, TC-EFF-029, TC-EFF-030, TC-EFF-031, TC-EFF-032, TC-EFF-033, TC-EFF-034, TC-EFF-035, TC-EFF-036, TC-EFF-037, TC-EFF-038, TC-EFF-039, TC-EFF-040, TC-EFF-041, TC-EFF-042, TC-EFF-043, TC-EFF-044, TC-EFF-045, TC-EFF-046
- Requirement: REQ-EFF-001
- Group: Effect checks
- Kind: unit
- Text: An expected text of a result shall be compared as a whole line of the result, with its indentation stripped, and not as a part of a line.
- Rationale: A part of a line also matches `default =` inside `default :=` and a name inside a longer name.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft

### TR-EFF-008 – Open prototype tests are run once
- Applies to: TC-EFF-002, TC-EFF-010, TC-EFF-018
- Requirement: REQ-EFF-010
- Group: Effect checks
- Kind: setup
- Text: Before the task that implements the requirement, the form that the check expects shall be tried once with the pilot (two constraints in one `needs`, a call inside an `if`, an `action` usage with an `inout ref part` parameter in a `state def`), and the result shall be in the notes of the plan.
- Rationale: Round 09 did not try these forms; a red test for a form that the pilot refuses can never turn green.
- Credibility aspect: reference accuracy
- Verified by: demonstration
- Status: Draft

### TR-EFF-009 – Messages name the place
- Applies to: TC-EFF-014, TC-EFF-015, TC-EFF-020, TC-EFF-021, TC-EFF-028, TC-EFF-029, TC-EFF-031, TC-EFF-034, TC-EFF-036, TC-EFF-037, TC-EFF-038, TC-EFF-040, TC-EFF-043, TC-EFF-045, TC-EFF-048
- Requirement: REQ-EFF-014
- Group: Effect checks
- Kind: unit
- Text: A message of a fault shall hold the name of the file and the number of the line, in the form of the existing messages, and the name of the form or the member where the requirement says so.
- Rationale: OC-3: the author is told where; a message without a place is a different result.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft
