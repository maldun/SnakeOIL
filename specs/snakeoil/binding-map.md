# Binding map: G-BEHAVIOR.DEMAND

Sign with: M-x requirement-sign

**Draft, not to be signed yet** (maldun, 2026-12-23): a prototype comes first (run 07); the split is checked against what it shows.

Fixed: the requirement must survive a rebuild and gets protected tests. Open: the agent may shape it while building; a change is a line in the change log, not an amendment. To change a row, edit its `Binding` cell (or say so) before signing.

No prototype was built for this goal, so nothing was probed: the split rests on whether a model author or another tool can observe a change. The witnesses are the test scenarios still to be written.

Scope: the 67 requirements this goal adds, and IF-006. Older requirements changed by A-67 to A-73 keep their protected tests and are not listed.

Reviewed by:
Date:
Iteration: 0 (plan gate)
Share fixed: 30 of 67 (45%)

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
| IF-006 | Requirement model interface | Reader | fixed | interface between reader and writer |
| REQ-RQR-055 | Form of a requirement function | RequirementReader | fixed | an error the author sees, with no top-level item |
| REQ-RQR-057 | Float values | RequirementReader | fixed | decides Real or Integer in the output, no top-level item |
| REQ-WRT-015 | Demand forms in SysML | Writer | fixed | the reference tooling accepts the output |
| REQ-RQW-024 | Value name of the library | RequirementWriter | fixed | an error the author sees, with no top-level item |
| REQ-LIB-036 | Requirement mark on functions | LanguageLib | open | covered by the fixed forms (REQ-SYN) |
| REQ-LIB-037 | Unsafe mark in the library | LanguageLib | open | covered by the fixed forms (REQ-SYN) |
| REQ-LIB-038 | Demand forms pass the checks | LanguageLib | open | covered by the fixed forms (REQ-SYN) |
| REQ-LIB-039 | Misspelt name found by the type check | LanguageLib | open | covered by the fixed forms (REQ-SYN) |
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
