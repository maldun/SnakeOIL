# Amendment A-58 (proposed 2026-12-21): no derived names, except `_` for the subject reference of a state machine (A-57, decision 2)

Sign with: M-x requirement-sign

Status: Approved

Draft for maldun. It replaces decision 2 of A-57 (signed). It changes nothing by itself; the
staging of A-57 carries both amendments, and the install runs after both are signed.

## Why
A-57 decision 2 kept one conversion: a usage that the language derives from a class name is
written with a lower-case first letter (`Lamp` gives `lamp`, `SnakeGame` gives `snakeGame`).
Looking at where it applies (`writer/structure.py`, `derivations.py`, `actions.py`), four of the
five places are **untyped** usages, for which the name as written works: a nested part class
(`part Lamp { ... }`), a nested action class, a state (`state Idle;`) and a `@usage` context
(`part SafetyCase { ... }`). Python already forbids the same name twice in a scope, so `Lamp` and
`lamp` are two names and never collide. The rule was needed to reconstruct the OMG originals
(`part lamp`), and that belongs in the comparison, not in the translator.

The fifth place is the subject reference of a state machine, `ref SnakeGame : SnakeGame;`: the
only derived usage that is typed by a definition of the same name. The pilot rejects it (the name
hides its type; F-1 of slice 6, A-17). It needs a name of its own.

## Proposal
1. **The translator derives no name.** A nested part, a nested action, a state, a context and a
   derivation usage are written with the class name as written. The functions `usage_name` and
   `action_usage_name` are removed.
2. **The subject reference is `_` and the class name:** `ref _SnakeGame : SnakeGame;`. It never has
   the name of its type, so the error "the reference would have the same name as the part" (REQ-SWR-036,
   F-1) has nothing left to catch and is removed with its check.
3. **The comparison with the originals** (A-57 point 2, `tools/model_names.py`) restores the style of
   the originals: a name that is declared as a usage (`part`, `action`, `state`, `ref` without `def`)
   and starts with a capital gets a lower-case first letter, and so do the references to it (not after
   `:`, `:>` or `def`, which name types and definitions); one leading `_` is stripped (`_SnakeGame`
   gives `snakeGame`). The OMG originals have no name that starts with an underscore.
4. **Requirements.** The ones that A-57 marks "decision 2" (REQ-SWR-019, 022, 025, 030, 036,
   REQ-SRD-030, REQ-STR-041 context usages): "with a lower-case first letter" becomes "as written";
   REQ-SWR-036 names the reference `_` and the class name and loses its error case; REQ-SWR-029 and
   035 keep the check for equal names.
5. **Tests.** The expected strings of A-57 keep the class names (`part Lamp`); only the subject reference
   is `_SnakeGame`; the test of the error "same name as the part" (TC-SWR-040) becomes a test that the
   reference is `ref _gadget : gadget;`.

## Decisions (my recommendation first)
1. **Subject reference.** `_` and the class name (recommended, as you said), or the first-letter rule
   and the error check for this one place.
2. **The pilot's reading** of a name with a leading underscore is checked in the dry run (large check on
   the examples and the nine OMG ports). If it rejects the name, I stop and come back.

## What this does not settle
- The reverse translator, A-55: a usage written as the class name needs no rule there; the subject
  reference loses its prefix.

## Found in the staging (dry run, `staging/a57/`)
These came up while the A-57 package was built; they are part of what you sign with A-58.
1. **A second derived name.** A requirement without a constraint got the subject parameter
   `<subject, first letter lowered>_unconstrained` (REQ-RQR-020, `reader/requirements.py`). It is now
   `<subject as written>_unconstrained` (`T_unconstrained`); the comparison gives `tUnconstrained` as before
   for the examples. REQ-RQR-020 is in the edits.
2. **REQ-SWR-014 is withdrawn after the install (maldun, 2026-12-21).** The install package kept it as the
   positive rule "every name is written exactly as it is"; after your word it is Superseded by REQ-SWR-007,
   which now carries the rule, and TC-SWR-014 verifies REQ-SWR-007 (commit `3c5f9a9`). This is as A-57 listed it.
3. **The new comparison requirement is REQ-CHK-017** (TC-CHK-017, TR-A57-001), not "REQ-REF-nnn": N-5 uses
   REQ-CHK, and REQ-CHK-015 and 016 went to A-60.
4. **The table of library names (REQ-SWR-067) is re-derived.** The probe named each probe file after the library
   name it tests, so the package took that name; with names as written this changed the pilot's verdict. The probe
   now uses neutral file names. Two places change: `subject_type` 86 to 67 names, `type_action` 429 to 79. Measured one
   file at a time, the pilot accepts `actors` and `parts` and 10 more names that only the old table had, so the old
   table held names from the batch run (your decision 2026-12-21). `staging/a57/step2-pilot-finding.md`.
5. **Known issue, separate amendment later:** a module named like a library feature (`parts.pyoil`) gives
   `package parts`; Python has the same problem with module names (your decision 2026-12-21).
6. **Decision 2 above is settled:** the pilot accepts `ref _SnakeGame : SnakeGame;`. The large checks pass in the
   copy (accept-pilot, integrate-pilot, smoke, unit-pilot), among them the Snake model and the nine OMG ports.

## Decision
- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-21
