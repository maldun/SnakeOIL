### TR-CON-015 – Expected results of flows and links come from outside the code
- Applies to: TC-CON-041, TC-CON-042, TC-CON-043, TC-CON-044, TC-CON-045, TC-CON-046, TC-CON-047, TC-CON-048, TC-CON-049, TC-CON-055, TC-CON-056, TC-CON-057, TC-CON-058, TC-CON-059, TC-CON-060, TC-CON-061, TC-CON-062, TC-CON-063, TC-CON-064, TC-CON-065, TC-CON-066, TC-CON-067, TC-CON-068, TC-CON-069
- Requirement: REQ-SYN-082
- Group: Link checks
- Kind: unit
- Text: The expected names in messages and the lines shall be taken from the scenario and counted in the source text of the check, not from a run of the reader; each check shall be shown to fail on the code before the change.
- Rationale: An expected value copied from the reader passes whatever the reader does.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-CON-016 – Expected SysML of flows and links is written from the language
- Applies to: TC-CON-041, TC-CON-043, TC-CON-045, TC-CON-046, TC-CON-047, TC-CON-048, TC-CON-054
- Requirement: REQ-STR-052
- Group: Link checks
- Kind: unit
- Text: The expected `in attribute`, `out attribute`, `flow`, `connection`, `connection def`, `interface` and `interface def` lines shall be written from the `#|` lines of `ideas/attribute_connections_sketch.pyoil`, which the pilot accepted on 2026-12-24 and 2026-12-25, not copied from a run of the writer, and compared as whole lines in their order.
- Rationale: A golden text made by the writer proves only that the writer repeats itself; the order of ends and statements is part of the requirement.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-CON-017 – The real checkers read flows and links
- Applies to: TC-CON-051, TC-CON-052
- Requirement: REQ-SYN-090
- Group: Link checks
- Kind: setup
- Text: ruff, mypy `--strict`, pyright and ty shall run at the versions of `requirements-dev.lock` with the project's configuration on model files without `noqa` or `type: ignore`; the check shall be shown to fail on the model of TC-CON-043 written with `motor.torque >> gearbox.input_torque`.
- Rationale: A suppressed or unchecked file passes by definition. The arrow between values is the form that the decision of question 7 rejected because the type checkers report it (tried 2026-12-28).
- Credibility aspect: measurement conditions
- Verified by: known answer
- Status: Draft

### TR-CON-018 – Flows and links are run by a real interpreter
- Applies to: TC-CON-050
- Requirement: REQ-SYN-089
- Group: Link checks
- Kind: setup
- Text: Each model shall be run as a file by Python 3.12 in a process of its own with the library of the tree under test, and no stand-in for `flow`, `connect`, `Connection`, `Interface` or the part classes; a model that raises shall fail the check.
- Rationale: The arrow and the calls of a definition are evaluated in the class body; a stand-in would hide what the library has to provide.
- Credibility aspect: stand-in fidelity
- Verified by: known answer
- Status: Draft

### TR-CON-019 – The real pilot judges flows and links
- Applies to: TC-CON-053
- Requirement: REQ-STR-052
- Group: Link checks
- Kind: setup
- Text: The acceptance shall come from the pinned pilot release on the freshly translated text; an unavailable pilot shall fail the check and not skip it; the same check shall be shown to report the warning of the planted bind of TC-CON-011.
- Rationale: Only the pilot is an independent judge (HR-002); a run that cannot report a warning shows 0 warnings for anything.
- Credibility aspect: stand-in fidelity
- Verified by: known answer
- Status: Draft

### TR-CON-020 – Each fault of a flow or link is the only fault
- Applies to: TC-CON-055, TC-CON-056, TC-CON-057, TC-CON-058, TC-CON-059, TC-CON-060, TC-CON-061, TC-CON-062, TC-CON-063, TC-CON-064, TC-CON-065, TC-CON-066, TC-CON-068, TC-CON-069
- Requirement: REQ-DGN-056
- Group: Link checks
- Kind: unit
- Text: Each fault shall have a model of its own, whose corrected form translates without a message; the check shall require exactly one error at the counted line, exit code 1, and no output file.
- Rationale: With two faults in a model, or a second message, a wrong rule can still give the expected line; an output written beside an error is what NFR-3 forbids.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-CON-021 – A warning of a flow or definition is counted
- Applies to: TC-CON-044, TC-CON-067
- Requirement: REQ-DGN-057
- Group: Link checks
- Kind: unit
- Text: The check shall require exactly the warnings that its scenario names, at the counted line, with exit code 0 and the written statement.
- Rationale: A check that only looks for exit code 0 passes without the warning.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-CON-022 – Two forms give the same result
- Applies to: TC-CON-046, TC-CON-047, TC-CON-049, TC-CON-054
- Requirement: REQ-STR-056
- Group: Link checks
- Kind: unit
- Text: The two results shall be compared byte for byte after both runs ended with exit code 0, and the compared text shall be shown to hold the statement of the scenario.
- Rationale: Two empty or two failed results are also equal.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-CON-023 – The Flashlight interface comes from the fetched original
- Applies to: TC-CON-054
- Requirement: REQ-STR-056
- Group: Link checks
- Kind: unit
- Text: The order of the ends shall be read from the `userToFlashlight` line of the fetched original of the pinned release; a missing original or port shall fail the check and not skip it.
- Rationale: An order typed into the check could differ from the original, which HR-029 compares with.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-CON-024 – The type verdicts of links come from the requirement
- Applies to: TC-CON-061, TC-CON-062
- Requirement: REQ-DGN-063
- Group: Link checks
- Kind: unit
- Text: Each pair of types shall be checked in a model of its own, with the verdict taken from REQ-DGN-063 or REQ-DGN-064 and not from a run of mypy, of the pilot or of the reader.
- Rationale: They judge differently on purpose; mypy also reports a wrong end of a kind, but the translator has to stop by itself.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-CON-025 – Isolation of the link checks
- Applies to: TC-CON-041, TC-CON-042, TC-CON-043, TC-CON-044, TC-CON-045, TC-CON-046, TC-CON-047, TC-CON-048, TC-CON-049, TC-CON-050, TC-CON-051, TC-CON-052, TC-CON-053, TC-CON-054, TC-CON-055, TC-CON-056, TC-CON-057, TC-CON-058, TC-CON-059, TC-CON-060, TC-CON-061, TC-CON-062, TC-CON-063, TC-CON-064, TC-CON-065, TC-CON-066, TC-CON-067, TC-CON-068, TC-CON-069
- Requirement: REQ-SYN-082
- Group: Link checks
- Kind: setup
- Text: Each check shall write its models and results in a temporary folder of its own, use no network, and pass in any order and alone.
- Rationale: A result left by another check could be read in place of a missing one.
- Credibility aspect: measurement conditions
- Verified by: inspection
- Status: Draft
