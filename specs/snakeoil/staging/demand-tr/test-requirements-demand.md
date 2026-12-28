
### TR-DEM-001 – Expected results of the demand forms come from the requirements
- Applies to: TC-SYN-043, TC-SYN-044, TC-SYN-045, TC-SYN-046, TC-SYN-047, TC-SYN-048, TC-SYN-049, TC-SYN-050, TC-SYN-061, TC-SYN-063, TC-RQT-006, TC-RQT-007, TC-IFC-009, TC-RQR-057
- Requirement: REQ-RQT-006
- Group: Demand checks
- Kind: unit
- Text: The expected blocks, attributes and model values shall be written by hand from the requirement texts and compared exactly, not taken from a run of the translator.
- Rationale: The code exists before these checks (prototype run 07), so a copied output would pass whatever it says.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-DEM-002 – Problems are checked by kind, line, name and effect
- Applies to: TC-SYN-062, TC-DGN-008, TC-DGN-009, TC-DGN-010, TC-DGN-011, TC-DGN-012, TC-DGN-017, TC-DGN-018, TC-DGN-019, TC-DGN-020, TC-DGN-021, TC-DGN-022, TC-DGN-023, TC-DGN-024, TC-RQR-055, TC-RQW-024
- Requirement: REQ-DGN-008
- Group: Demand checks
- Kind: unit
- Text: Each check shall assert the kind of the problem, its line counted in the source text of the check, the name it mentions, and that nothing is written after an error; a check of a problem shall have a counter-case that gives no problem.
- Rationale: A check that only asks for some error passes on the wrong one; a rule that is too wide passes without a counter-case.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-DEM-003 – The new checks can fail
- Applies to: TC-SYN-043, TC-SYN-044, TC-SYN-045, TC-SYN-046, TC-SYN-047, TC-SYN-048, TC-SYN-049, TC-SYN-050, TC-SYN-061, TC-SYN-062, TC-SYN-063, TC-RQT-006, TC-RQT-007, TC-RQT-008, TC-DGN-008, TC-DGN-009, TC-DGN-010, TC-DGN-011, TC-DGN-012, TC-DGN-017, TC-DGN-018, TC-DGN-019, TC-DGN-020, TC-DGN-021, TC-DGN-022, TC-DGN-023, TC-DGN-024, TC-IFC-009, TC-RQR-055, TC-RQR-057, TC-WRT-015, TC-RQW-024, TC-LIB-038, TC-LIB-039
- Requirement: REQ-SYN-043
- Group: Demand checks
- Kind: setup
- Text: Each check shall be shown to fail on the source of commit `b63f62e`, or, where it passes there, on a planted change that breaks its requirement.
- Rationale: A check that passes on its first run proves nothing until it has failed once.
- Credibility aspect: reference accuracy
- Verified by: known answer
- Status: Draft

### TR-DEM-004 – Pilot checks of the demand forms
- Applies to: TC-RQT-008, TC-WRT-015
- Requirement: REQ-WRT-015
- Group: Demand checks
- Kind: setup
- Text: The pilot checks shall run the pinned release of `tools/pins.toml` on the text the translator wrote, count only the verdict ACCEPTED without warnings, run at stage 3, and be shown to reject a version that overrides a value bound with `=`.
- Rationale: The pilot accepts some ambiguous models with a warning (run 07, F-1 and F-2); the rejected case is PRT-21.
- Credibility aspect: measurement conditions
- Verified by: known answer
- Status: Draft

### TR-DEM-005 – Checks of the language library with the usual tools
- Applies to: TC-LIB-038, TC-LIB-039
- Requirement: REQ-LIB-038
- Group: Demand checks
- Kind: setup
- Text: The checks shall run strict mypy and `ruff check` with the project's `ruff.toml` at the versions of `requirements-dev.lock` on a copy of the model named `.py`, with `src` as the only added path; the misspelt member shall be asserted by its name and both lines.
- Rationale: Other versions or settings give other findings; a failing tool call must not count as a finding.
- Credibility aspect: measurement conditions
- Verified by: known answer
- Status: Draft
