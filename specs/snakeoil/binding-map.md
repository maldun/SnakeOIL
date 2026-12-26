# Binding map: G-CONNECT.VALUE

Sign with: M-x requirement-sign

Fixed: the requirement must survive a rebuild and has protected tests. Open: the agent may shape it while building; a change is a line in the change log, not an amendment. To change a row, edit its `Binding` cell (or say so) before signing.

No prototype was built for this goal, so there are no probes (step 2). The witnesses are the scenarios TC-CON-001 to 029; nothing is validated yet.

Scope: the 34 requirements this goal adds (REQ-DGN-042 by A-84, REQ-DGN-043 and 044 by A-86), variants 1, 2 and the ports. Variant 3 gets its rows when it is planned. IF-002 v11 is fixed as an interface between nodes. REQ-SRD-020 (changed by A-79) stays fixed by its existing tests.

## Map
| Requirement | Subject | Traces to | Pre-sort | Evidence | Witness | Binding | Decided by |
|---|---|---|---|---|---|---|---|
| REQ-SYN-065 | SnakeOILSystem | FR-1, FR-3 | set at drafting | scenario is the witness | TC-CON-001 | fixed | |
| REQ-SYN-066 | SnakeOILSystem | FR-1, FR-3 | set at drafting | scenario is the witness | TC-CON-002 | fixed | |
| REQ-SYN-067 | SnakeOILSystem | FR-3 | set at drafting | scenario is the witness | TC-CON-003 | fixed | |
| REQ-SYN-068 | SnakeOILSystem | FR-3 | set at drafting | scenario is the witness | TC-CON-004 | fixed | |
| REQ-SYN-069 | SnakeOILSystem | FR-3 | set at drafting | scenario is the witness | TC-CON-005 | fixed | |
| REQ-SYN-070 | SnakeOILSystem | FR-1 | set at drafting | scenario is the witness | TC-CON-006 | fixed | |
| REQ-SYN-071 | SnakeOILSystem | FR-1 | set at drafting | scenario is the witness | TC-CON-007 | fixed | |
| REQ-SYN-072 | SnakeOILSystem | FR-3 | set at drafting | scenario is the witness | TC-CON-008 | fixed | |
| REQ-SYN-073 | SnakeOILSystem | FR-1, FR-24 | set at drafting | scenario is the witness | TC-CON-009 | fixed | |
| REQ-SYN-074 | SnakeOILSystem | FR-1, FR-24 | set at drafting | scenario is the witness | TC-CON-010 | fixed | |
| REQ-STR-044 | SnakeOILSystem | FR-1, FR-3, FR-2 | set at drafting | scenario is the witness | TC-CON-011 | fixed | |
| REQ-STR-045 | SnakeOILSystem | FR-1, FR-3, FR-2 | set at drafting | scenario is the witness | TC-CON-012 | fixed | |
| REQ-STR-046 | SnakeOILSystem | FR-3, FR-2 | set at drafting | scenario is the witness | TC-CON-013 | fixed | |
| REQ-DGN-031 | SnakeOILSystem | FR-13, NFR-3 | set at drafting | scenario is the witness | TC-CON-014 | fixed | |
| REQ-DGN-032 | SnakeOILSystem | FR-13, NFR-3 | set at drafting | scenario is the witness | TC-CON-015 | fixed | |
| REQ-DGN-033 | SnakeOILSystem | FR-1, FR-13, NFR-3 | set at drafting | scenario is the witness | TC-CON-016 | fixed | |
| REQ-DGN-034 | SnakeOILSystem | FR-1, FR-13, NFR-3 | set at drafting | scenario is the witness | TC-CON-017 | fixed | |
| REQ-DGN-035 | SnakeOILSystem | FR-13, NFR-3 | set at drafting | scenario is the witness | TC-CON-018 | fixed | |
| REQ-DGN-036 | SnakeOILSystem | FR-13, NFR-3 | set at drafting | scenario is the witness | TC-CON-019, TC-CON-027 | fixed | |
| REQ-DGN-037 | SnakeOILSystem | FR-13, NFR-3 | set at drafting | scenario is the witness | TC-CON-020 | fixed | |
| REQ-DGN-038 | SnakeOILSystem | FR-13, NFR-3 | set at drafting | scenario is the witness | TC-CON-021 | fixed | |
| REQ-DGN-039 | SnakeOILSystem | FR-13, NFR-3 | set at drafting | scenario is the witness | TC-CON-022 | fixed | |
| REQ-DGN-040 | SnakeOILSystem | FR-1, FR-13, NFR-3 | set at drafting | scenario is the witness | TC-CON-023 | fixed | |
| REQ-DGN-042 | SnakeOILSystem | FR-13, NFR-3 | set by A-84 | scenario is the witness | TC-CON-026 | fixed | |
| REQ-DGN-043 | SnakeOILSystem | FR-13, NFR-3 | set by A-86 | scenario is the witness | TC-CON-028 | fixed | |
| REQ-DGN-044 | SnakeOILSystem | FR-13, NFR-3 | set by A-86 | scenario is the witness | TC-CON-025, TC-CON-029 | fixed | |
| REQ-LIB-041 | LanguageLib | FR-1, FR-3 | candidate fixed | held by REQ-SYN-065; nothing observes the return value | TC-CON-001 | open | |
| REQ-LIB-042 | LanguageLib | FR-1, FR-24 | candidate fixed | TC-CON-009 reads `.instance` and `.name` | TC-CON-009 | fixed | |
| REQ-SRD-131 | StructureReader | FR-1, FR-3 | candidate fixed | held by REQ-STR-044 (TC-CON-011) | TC-CON-011 | open | |
| REQ-SRD-132 | StructureReader | FR-1, FR-3 | candidate fixed | held by REQ-STR-045 (TC-CON-012) | TC-CON-012 | open | |
| REQ-SRD-133 | StructureReader | FR-3 | open | TC-CON-003 (inherited member); imported members: no check | TC-CON-003 | fixed | |
| REQ-SRD-134 | StructureReader | FR-1, FR-3 | candidate fixed | TC-CON-024; no other requirement asks for the warning | TC-CON-024 | fixed | |
| REQ-SWR-068 | StructureWriter | FR-1, FR-3, FR-2 | candidate fixed | the line is held by REQ-STR-044; quoting of an end gets a unit test | TC-CON-011 | open | |
| REQ-SWR-069 | StructureWriter | FR-1, FR-3, FR-2 | candidate fixed | held by REQ-STR-045 (TC-CON-012) | TC-CON-012 | open | |

## Decide these (the short list)
| To decide | Proposal | Question |
|---|---|---|
| REQ-LIB-042 | open → **fixed** | The red test asks the placeholder of `motor.speed` for `.instance` and `.name`, names I chose. Keep them fixed, or shall the test ask only that the model runs and an unknown name raises? |
| REQ-SRD-133 | open → **fixed** | The feature of an end may be inherited; the part member itself is declared earlier in the same part class (REQ-SYN-067; A-83). Imported features have a unit test (T-65). |
| REQ-SRD-134 | candidate fixed → **fixed** | Only this requirement asks for the warning on `bind(a, a)`. |

Share fixed: 3 of the 8 low-level requirements of this goal (38 %, above the 30 % warning: they sit where a person sees them). The 26 requirements of the root node are all fixed.

## History
| Iteration | Date | Requirement | From → to | Evidence | Amendment | Decided by |
|---|---|---|---|---|---|---|
| 1 | 2026-12-26 | REQ-DGN-042 | new → fixed | Verify of G-CONNECT.VALUE, F-3 and F-6 | A-84 | maldun, signature of the amendment |
| 1 | 2026-12-26 | REQ-DGN-043 | new → fixed | first Verify of G-CONNECT.VALUE (notes) and try-outs | A-86 | maldun, signature of the amendment |
| 1 | 2026-12-26 | REQ-DGN-044 | new → fixed | first Verify of G-CONNECT.VALUE (notes) and try-outs | A-86 | maldun, signature of the amendment |

Reviewed by: Mal'Dun Finsterschreck
Date: 2026-12-25
Iteration: 0 (plan gate)
