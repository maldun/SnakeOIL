# Amendment A-83: only the feature of an end may be inherited (approved)

Status: approved. Raised by the review of T-66 and the session of T-65 (G-CONNECT.VALUE, 2026-12-25). Kind: relax.

## Why
REQ-SRD-133 says an end resolves against the members declared before it, "including inherited and imported ones". Its parent REQ-SYN-067 limits the end to a member "declared earlier in the same part class". With `motor` declared in `Base`, `class D(Base)` cannot write `bind(motor.speed, ...)` or `= motor.speed`: Python raises `NameError`, because a class body does not see inherited names. A model accepted by the translator could then not run (REQ-SYN-073).

## Change of REQ-SRD-133
- Old: "The StructureReader shall resolve an end against the members declared before it, including inherited and imported ones, and give the member name."
- New: "The StructureReader shall resolve an end against the members declared before it in the same part class and give the member name; the feature named after the dot may be inherited or imported."

The row of REQ-SRD-133 in `binding-map.md` changes with it. It stays `Binding: fixed`.

## Effect
No code change: the translator already does this. No protected check changes: TC-CON-003 uses an inherited `speed`, which stays valid. T-67 uses the same rule for `connect`.

## Install
After signing, from the root of the worktree: `bash specs/snakeoil/staging/a83/install.sh`

Approved by: Mal'Dun Finsterschreck
Date: 2026-12-25
