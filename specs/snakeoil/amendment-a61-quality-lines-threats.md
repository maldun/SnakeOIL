# Amendment A-61 (proposed 2026-12-21): Quality lines for the mitigations of the threat model

Sign with: M-x requirement-sign

Status: Approved

Draft for maldun. This file changes nothing. After your decision I stage the package
(`staging/a61/`: one install script) and a dry run on a copy of the repository, as for A-56.
No source file, no test and no protected file changes: only requirement texts (one line each),
`quality.md` and `threat-model.md`.

## Why
`threat-model.md` (approved 2026-12-21) names the requirements that mitigate its threats, and the
template asks that each mitigation carries a `Quality:` line. Six do not: REQ-SYN-002 (THR-001),
REQ-TRN-005, REQ-TRN-006, REQ-TRN-007 (THR-003), REQ-DGN-005 and REQ-DGN-006 (THR-004). A-56 gave
the lines only to the supply-chain and offline requirements.

## One line per requirement
The checker (`quality_check.py`) reads one `Quality:` line for each requirement, so a requirement
has one characteristic. REQ-DGN-005 already has `Quality: reliability` (A-56) and stays as it is.
That leaves five. The question is which characteristic of ISO/IEC 25010:2023 each belongs to:

| Requirement | What it protects | Characteristic I propose | Measure, target, context |
|---|---|---|---|
| REQ-SYN-002 | no code of a model runs | **security** (resistance, THR-001) | statements of a model that run during a translation; none; model files from anybody, a call to `open` at top level |
| REQ-TRN-007 | the model is never overwritten | **security** (integrity, THR-003) | translations that overwrite their own model; none; the output is the model or a link to it |
| REQ-TRN-005 | owner, mode and links of a file | **security** (integrity, THR-003) | output files that lose owner, mode or link when written; none; an existing file, a link, a device |
| REQ-TRN-006 | the old output survives a failed write | **reliability** (recoverability) | failed writes that leave the old output lost or damaged without a message; none; a full disk, a read-only file, a text that cannot be encoded |
| REQ-DGN-006 | no output that the pilot rejects | **functional suitability** (correctness) | integers outside the range of the pilot that give exit 0; none; defaults, constraints, guards and triggers |

So **three** of the five are security lines (the row grows by three), one is reliability (with
REQ-DGN-005 the row has the two recovery and no-bad-output requirements) and one is functional
suitability. This is fewer than the six I named as open in `threat-model.md`: I do not want to
call a requirement "security" only because a threat names it, when the 2023 model places it
elsewhere. The threat model keeps naming all six as mitigations; the lines tell which
characteristic each one serves.

## What changes
1. `requirements.md` (REQ-SYN-002, REQ-DGN-006, REQ-TRN-005 to 007): one `Quality:` line each,
   the history says "A-61 Quality line added 2026-12-21". Status stays Approved; text, test and
   acceptance criterion do not change.
2. `quality.md`: Security row gets REQ-SYN-002, REQ-TRN-005, REQ-TRN-007; Reliability row gets
   REQ-TRN-006; Functional suitability row gets REQ-DGN-006. (`quality.md` is Approved; this is
   a change to approved text and is covered by your signature below.)
3. `threat-model.md`: THR-001, THR-003 and THR-004 say which characteristic each mitigation
   serves; the open point "Quality: security lines" is removed.

## Dry run
After your decision I run the script on a copy and report: `quality_check` (0 errors expected,
and 0 warnings of rule Q5), `trace_check`, `spec-form`, and that a second run changes nothing.

## What this does not change
The three other open points of the threat model: a size limit for model files, and `trust:
boundary` with `threats:` in `decomposition.yaml` (protected, a separate amendment). No
behaviour of the translator changes.

## Decisions
1. The characteristics as in the table (recommended), or all five as security lines (the
   template read literally; REQ-TRN-006 and REQ-DGN-006 would sit in the Security row).
2. REQ-DGN-005 stays reliability (recommended), or becomes security and loses its reliability
   line (it protects THR-004 only).
3. `quality.md` and `threat-model.md` change in the same install (recommended), or you edit them.

- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-21
