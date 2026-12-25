# Binding map: G-BEHAVIOR.DEMAND

Sign with: M-x requirement-sign

Fixed: the requirement must survive a rebuild and gets protected tests. Open: the agent may shape it while building; a change is a line in the change log, not an amendment. To change a row, edit its `Binding` cell (or say so) before signing.

Checked against prototype run 07 (validated 2026-12-23, all seven outcomes met). Probes are below.

Scope: the 70 requirements this goal adds (with those of A-74), and IF-006. Older requirements changed by A-67 to A-74 keep their protected tests and are not listed.

## Decide these (the short list)
| To decide | Proposal | Question |
|---|---|---|
| REQ-LIB-038 | open → **fixed** | The forms pass mypy and ruff. No top-level item says it, and your verdict on OC-5 rests on these checkers. |
| REQ-LIB-039 | open → **fixed** | mypy reports a misspelt member. This is what OC-5 observes. |
| REQ-RQR-055 | stays **fixed** | Without it there is still an error, only with a more general message. Make it open instead? |
| REQ-RQR-057 | stays **fixed** | Without it the pilot still accepts, but `60.0` is written as the Integer `60`. You saw `Real` in OC-3. |
| REQ-RQW-024 | stays **fixed** | Nothing you validated shows it (value name taken by the library). Its own test would be the only witness. |

## Probes (2026-12-23)
Each on an exported copy of the validated commit `2c8bbac`, with the `try/` models and the pilot.

| Removed | What noticed | Result |
|---|---|---|
| REQ-RQW-019 (parentheses around a conditional) | pilot rejects the result of `clock` | stays open: held by REQ-WRT-015 |
| REQ-RQR-057 (whole number read as float) | only the written text: `Integer default = 60` | stays fixed (short list) |
| REQ-RQR-055 (form check of requirement functions) | only the message of one mistake in `mistakes` | short list |

Reviewed by: Mal'Dun Finsterschreck
Date: 2026-12-23
Iteration: 0 (plan gate)
Share fixed: 34 of 71 (48%)

| Requirement | Title | Subject | Binding | Why |
|---|---|---|---|---|
| REQ-SYN-043 | Requirement as a function | SnakeOILSystem | fixed | what the model author writes |
| REQ-SYN-044 | Constraint method with self | SnakeOILSystem | fixed | what the model author writes |
| REQ-SYN-045 | Values of a requirement | SnakeOILSystem | fixed | what the model author writes |
| REQ-SYN-046 | Version of a requirement | SnakeOILSystem | fixed | what the model author writes |
| REQ-SYN-047 | Assert as a demand | SnakeOILSystem | fixed | what the model author writes |
| REQ-SYN-048 | Conditional expression | SnakeOILSystem | fixed | what the model author writes |
| REQ-SYN-049 | Named values in a constraint function | SnakeOILSystem | fixed | what the model author writes |
| REQ-SYN-050 | Always is understood | SnakeOILSystem | fixed | what the model author writes |
| REQ-SYN-061 | Name and prose of a requirement function | SnakeOILSystem | fixed | what the model author writes |
| REQ-SYN-062 | Unsafe mark | SnakeOILSystem | fixed | what the model author writes |
| REQ-SYN-063 | Constant expression as a value | SnakeOILSystem | fixed | what the model author writes |
| REQ-RQT-006 | One constraint for each assert | SnakeOILSystem | fixed | what comes out as SysML |
| REQ-RQT-007 | Conditional expression in SysML | SnakeOILSystem | fixed | what comes out as SysML |
| REQ-RQT-008 | Values and versions in SysML | SnakeOILSystem | fixed | what comes out as SysML |
| REQ-DGN-008 | Missing return True | SnakeOILSystem | fixed | what the author is told |
| REQ-DGN-009 | Other statement in a constraint function | SnakeOILSystem | fixed | what the author is told |
| REQ-DGN-010 | Constraint that demands nothing | SnakeOILSystem | fixed | what the author is told |
| REQ-DGN-011 | Two different subjects | SnakeOILSystem | fixed | what the author is told |
| REQ-DGN-012 | Unknown value of a requirement | SnakeOILSystem | fixed | what the author is told |
| REQ-DGN-017 | Requirement that can be False by its text | SnakeOILSystem | fixed | what the author is told |
| REQ-DGN-018 | Version without an id | SnakeOILSystem | fixed | what the author is told |
| REQ-DGN-019 | Version with a constraint of its own | SnakeOILSystem | fixed | what the author is told |
| REQ-DGN-020 | Function without a mark | SnakeOILSystem | fixed | what the author is told |
| REQ-DGN-021 | Assert with a message | SnakeOILSystem | fixed | what the author is told |
| REQ-DGN-022 | Value that is not constant | SnakeOILSystem | fixed | what the author is told |
| REQ-DGN-023 | Value named like the parameter | SnakeOILSystem | fixed | what the author is told |
| REQ-DGN-024 | Value of another type in a version | SnakeOILSystem | fixed | what the author is told |
| REQ-DGN-025 | Value given twice | SnakeOILSystem | fixed | what the author is told |
| REQ-DGN-026 | New value in a version | SnakeOILSystem | fixed | what the author is told |
| REQ-DGN-027 | Version with a further base | SnakeOILSystem | fixed | what the author is told |
| REQ-DGN-028 | Local name that is not used | SnakeOILSystem | fixed | what the author is told |
| REQ-DGN-029 | Constraint that is too large | SnakeOILSystem | fixed | what the author is told or can set |
| REQ-TRN-009 | Part limit | SnakeOILSystem | fixed | what the author is told or can set |
| REQ-TRN-010 | Recursion limit | SnakeOILSystem | fixed | what the author is told or can set |
| REQ-TRN-011 | Recursion limit reached | SnakeOILSystem | fixed | what the author is told or can set |
| REQ-TRN-012 | Limit of the parser | SnakeOILSystem | fixed | what the author is told or can set |
| REQ-TRN-013 | Bad limit | SnakeOILSystem | fixed | what the author is told or can set |
| REQ-SYN-064 | Limits in the file | SnakeOILSystem | fixed | what the author is told or can set |
| REQ-DGN-030 | Wrong call of limits | SnakeOILSystem | fixed | what the author is told or can set |
| REQ-DGN-041 | Requirement that the overlay cannot write | SnakeOILSystem | fixed | what the author is told |
| IF-006 | Requirement model interface | Reader | fixed | interface between reader and writer |
| REQ-RQR-055 | Form of a requirement function | RequirementReader | fixed | an error the author sees, with no top-level item |
| REQ-RQR-057 | Float values | RequirementReader | fixed | decides Real or Integer in the output, no top-level item |
| REQ-WRT-015 | Demand forms in SysML | Writer | fixed | the reference tooling accepts the output |
| REQ-RQW-024 | Value name of the library | RequirementWriter | fixed | an error the author sees, with no top-level item |
| REQ-LIB-036 | Requirement mark on functions | LanguageLib | open | covered by the fixed forms (REQ-SYN) |
| REQ-LIB-037 | Unsafe mark in the library | LanguageLib | open | covered by the fixed forms (REQ-SYN) |
| REQ-LIB-038 | Demand forms pass the checks | LanguageLib | fixed | what the model author notices; witness OC-5 |
| REQ-LIB-039 | Misspelt name found by the type check | LanguageLib | fixed | what the model author notices; witness OC-5 |
| REQ-LIB-040 | Limits in the library | LanguageLib | fixed | what the model author writes |
| REQ-RDR-017 | Demand forms in the model | Reader | open | restates a fixed top-level item |
| REQ-RDR-018 | Unmarked functions | Reader | open | restates a fixed top-level item |
| REQ-RQR-036 | Requirement function | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-037 | Subject after self | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-038 | Requirement values | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-039 | Version of a requirement | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-040 | Assert conditions | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-041 | Conditions under if | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-042 | Conditional expression | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-043 | Local names | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-044 | Value references | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-045 | Return True missing | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-046 | Other statement | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-047 | Nothing demanded | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-048 | Two subjects | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-049 | Unknown value | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-050 | Written False | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-051 | Version without id | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-052 | Version with constraint | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-053 | Assert with message | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-054 | Annotated constraint | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-056 | Value that is not constant | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-058 | Value named like the parameter | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-059 | Value of another type in a version | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-060 | Value given twice | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-061 | New value in a version | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-062 | Version with a further base | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-063 | Local name that is not used | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-RQR-064 | Constraint that is too large | RequirementReader | open | internal step; its effect is held by a fixed item |
| REQ-SRD-128 | Unsafe function | StructureReader | open | internal step; its effect is held by a fixed item |
| REQ-SRD-129 | Function without a mark | StructureReader | open | internal step; its effect is held by a fixed item |
| REQ-SRD-130 | Version class left to the requirement reader | StructureReader | open | internal step; its effect is held by a fixed item |
| REQ-RQW-016 | One block for each condition | RequirementWriter | open | internal step; its effect is held by a fixed item |
| REQ-RQW-017 | Always on a condition | RequirementWriter | open | internal step; its effect is held by a fixed item |
| REQ-RQW-018 | Conditional expression | RequirementWriter | open | internal step; its effect is held by a fixed item |
| REQ-RQW-019 | Conditional as an operand | RequirementWriter | open | internal step; its effect is held by a fixed item |
| REQ-RQW-020 | Values | RequirementWriter | open | internal step; its effect is held by a fixed item |
| REQ-RQW-021 | Version | RequirementWriter | open | internal step; its effect is held by a fixed item |
| REQ-RQW-022 | Values of a version | RequirementWriter | open | internal step; its effect is held by a fixed item |
| REQ-RQW-023 | Value reference | RequirementWriter | open | internal step; its effect is held by a fixed item |

## History
| Iteration | Date | Requirement | From → to | Evidence | Amendment | Decided by |
|---|---|---|---|---|---|---|
| 0 | 2026-12-25 | REQ-DGN-041 | new → fixed | verification V-31 | A-82 | maldun |
| 0 | 2026-12-25 | REQ-DGN-030 | relax | verification report 6 | A-81 | maldun |
| 0 | 2026-12-25 | REQ-DGN-026 | relax | verification report 6 | A-81 | maldun |
| 0 | 2026-12-25 | REQ-DGN-017 | relax | verification report 5 | A-80 | maldun |
| 0 | 2026-12-25 | REQ-DGN-030 | tighten | verification report 5 | A-80 | maldun |
| 0 | 2026-12-25 | REQ-TRN-009 | tighten | verification report 5 | A-80 | maldun |
| 0 | 2026-12-25 | REQ-TRN-010 | tighten | verification report 5 | A-80 | maldun |
| 0 | 2026-12-25 | REQ-TRN-011 | tighten | verification report 5 | A-80 | maldun |
| 0 | 2026-12-25 | REQ-TRN-012 | relax | verification report 5 | A-80 | maldun |
| 0 | 2026-12-25 | REQ-DGN-029 | new → fixed | verification V-18 | A-78 | maldun |
| 0 | 2026-12-25 | REQ-TRN-009 | new → fixed | verification V-18 | A-78 | maldun |
| 0 | 2026-12-25 | REQ-TRN-010 | new → fixed | verification V-18 | A-78 | maldun |
| 0 | 2026-12-25 | REQ-TRN-011 | new → fixed | verification V-18 | A-78 | maldun |
| 0 | 2026-12-25 | REQ-TRN-012 | new → fixed | verification V-18 | A-78 | maldun |
| 0 | 2026-12-25 | REQ-TRN-013 | new → fixed | verification V-18 | A-78 | maldun |
| 0 | 2026-12-25 | REQ-SYN-064 | new → fixed | verification V-18 | A-78 | maldun |
| 0 | 2026-12-25 | REQ-DGN-030 | new → fixed | verification V-18 | A-78 | maldun |
| 0 | 2026-12-25 | REQ-LIB-040 | new → fixed | verification V-18 | A-78 | maldun |
| 0 | 2026-12-25 | REQ-RQR-064 | new → open | verification V-18 | A-78 | maldun |
| 0 | 2026-12-24 | REQ-DGN-028 | new → fixed | verification V-15 | A-77 | maldun |
| 0 | 2026-12-24 | REQ-RQR-063 | new → open | verification V-15 | A-77 | maldun |
| 0 | 2026-12-24 | REQ-DGN-025 to 027 | new → fixed | verification V-7, V-9, V-11 | A-75 | maldun |
| 0 | 2026-12-24 | REQ-RQR-060 to 062 | new → open | verification V-7, V-9, V-11 | A-75 | maldun |
