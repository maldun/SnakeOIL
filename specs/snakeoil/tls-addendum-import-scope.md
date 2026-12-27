# Top-Level Specification, addendum: which goal builds the import forms

Sign with: M-x requirement-sign

**Status:** Approved
**Owner:** maldun   **Date:** 2026-12-27
**Project / deliverable:** SnakeOIL. Addendum to `top-level-spec.md`. It brings the goal table and three open questions in line with what maldun decided on 2026-12-27 (chat, Plan of G-IMPORT.PAIR). No FR or NFR changes. Drafted by the agent.

Approved by: owner

## Changes
| Place in `top-level-spec.md` | Today | New |
|---|---|---|
| Section 2, row G-IMPORT, items | FR-14 to FR-19, FR-23, NFR-8, NFR-9, STAB-1 | FR-14 to FR-19, NFR-8, NFR-9, STAB-1 |
| Section 6, OQ-7 (`import *` and a renamed import) | Plan; default: only named imports in G-IMPORT.PAIR | RESOLVED 2026-12-27 by maldun: wanted, but not in the first goal; both come with G-IMPORT.HIDING. Until then an error says "not supported yet" |
| Section 6, OQ-16 (who builds FR-23) | RESOLVED 2026-12-22: G-IMPORT.PAIR | RESOLVED 2026-12-27 by maldun: G-OVERLAY.PLAIN (replaces the decision of 2026-12-22) |
| Section 6, OQ-17 (`from m import Engine as E`) | Not part of FR-23; stays with OQ-7 | RESOLVED 2026-12-27 by maldun: with G-IMPORT.HIDING, as OQ-7 |
| Section 8, end | – | A note that names this addendum and its date |

Dotted and relative imports (`parts.engine`, `.engine`) belong to G-IMPORT.PACKAGES; FR-16 says so already for folders, so nothing changes there.

## After approval
The agent merges the rows into `top-level-spec.md` and leaves this file as the record.
