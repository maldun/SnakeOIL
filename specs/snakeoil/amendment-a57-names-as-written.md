# Amendment A-57 (proposed 2026-12-21): names are written as they are in the model, no snake-to-camel conversion (FR-8, REQ-STR-007)

Sign with: M-x requirement-sign

Status: Approved

Draft for maldun. This file changes nothing. After your decision I stage the package
(`staging/a57/`: requirement texts, protected test patches, the comparison step, code) and a dry
run, as for A-52. A-55 (what a reverse translation needs) depends on this amendment: it removes
the biggest of the two real losses that A-55 step 1 found.

## Why
- Today the writer turns Python names into SysML style: `max_safe` gives `maxSafe`, `a__b` gives
  `aB` (REQ-STR-007, REQ-SWR-007, REQ-SWR-014, deviation D-2 in `docs/deviations.md`). It was chosen
  so that the output could be compared with the OMG originals, and so that models keep PEP 8 while
  the output keeps SysML style.
- The price is a many-to-one mapping: `max_safe`, `maxSafe` and `max_Safe`-like spellings meet in one
  SysML name. A reverse translation cannot know which spelling was written (A-55, step 1,
  `staging/a55/step1-result.md`, losses N1 to N3), and the digit exception of A-22 shows how fragile the
  rule is (`r1_1` against `r11`).
- The coding standard is not a reason to keep it: `ruff.toml` selects no naming rules, and a standard
  can be changed. The comparison with the originals can be done where it belongs, in the comparison.

## What changes (proposal)
1. **Names stay exactly as written.** Member names, port names, parameters, flows, ends of a
   derivation, attribute paths and the package name (the module name: `thermostat_structure` gives
   `package thermostat_structure`) are written as they are in the model. Names that the SysML text
   cannot hold are still quoted (`'abstract'`, REQ-SWR-013); type names were never converted.
2. **The conversion moves into the comparison with the originals.** The step that compares a
   translation with an OMG original converts the names of the translation from snake to camel case
   before it compares (the rules of today's `camel`, `lower_camel` and `upper_camel`, with the digit
   exception), so that `flashlight.pyoil` still checks against the OMG `Flashlight.sysml`. The
   functions leave `src/snakeoil/support/names.py` and live in `tools/` with the comparison
   (`model_compare.py`); the product no longer renames anything. The OMG ports in `third_party/`
   and the examples stay in PEP 8 form (snake case), as you decided.
3. **Tests.** The protected checks that pin camel-cased output (8 acceptance files that mention
   camel case, `tests/helpers/references/rules.md`) are patched to pin the names as written; the
   checks that compare with the originals apply the conversion of point 2. The expected outputs of
   the 14 examples change (snake case stays snake case); the examples themselves do not.
4. **Requirements.** See the table.
5. **Collision errors.** The errors "get the same name after camel-casing" (REQ-SWR-029, REQ-SWR-035)
   stay for the derived names of decision 2 and say "the same name" instead; for ordinary names
   Python already refuses a repeated name in one scope.

### Requirements touched
| ID | Today | Proposed |
|---|---|---|
| REQ-STR-007 | member names in lower camel case, type names unchanged | names are written as they are in the model |
| REQ-SWR-001 | package named after the module in upper camel case | package named after the module as it is |
| REQ-SWR-007 | member names in lower camel case | member names as they are |
| REQ-SWR-008 | generated port definition `HeaterPowerOnPort`, port name in upper camel case | decision 3 |
| REQ-SWR-014 | the camel case rule (with the A-22 digit exception) | withdrawn (Superseded by A-57); its rule is the rule of the comparison step |
| REQ-SWR-019, 022, 025 | nested part, action definition and action usage in camel case with a lower-case first letter | decision 2 |
| REQ-SWR-029, 035 | collisions "after camel-casing" | collisions of the same name (see 5) |
| REQ-SWR-030, 036 | subject reference named after the camel-cased class name | decision 2 |
| REQ-SWR-037, 042, 043 | member, subsetted and redefined names in camel case | as they are |
| REQ-RQW-011 | attribute path with member names in lower camel case | as they are |
| REQ-SRD-030 | rationale: usage name in lower camel case | decision 2 |
| new, node N-5 | – | **REQ-REF-nnn**: the comparison with an original converts the names of the translation from snake to camel case by the rule of the withdrawn REQ-SWR-014 (number when staged) |
| D-2 in `docs/deviations.md` | camel-case names (`onOffCmdPort`) against snake case | removed: the translation differs from the original in the names, the comparison accounts for them (needs your word, see decision 4) |

## The first-letter rule (what it is, and why it is the one hard case)
Names of usages that the language derives from a **class name** are written with a lower-case first
letter: a nested class `class Lamp(Part)` inside a part is `part lamp { ... }`; an action usage
`SendOnOffCmd` is `action sendOnOffCmd`; a state machine over `SnakeGame` has `ref snakeGame : SnakeGame;`.
Today the underscore rule runs first, then the first letter is lowered (`usage_name` in
`writer/derivations.py` and `writer/actions.py`). The reason for the lower-case first letter is not
style: in a state definition `ref SnakeGame : SnakeGame;` is rejected by the pilot (verification
finding F-1 of slice 6, A-17), and a usage with the name of its definition reads badly everywhere else.

## Decisions (my recommendation first; if you sign without a remark, the recommendations are taken)
1. **Names as written everywhere, except the derived names of decision 2** (recommended, as you
   said), or a stricter reading with no exception at all.
2. **Derived names.** A (recommended): only the first letter is lowered, nothing else is converted
   (`Lamp` gives `lamp`, `Send_On` gives `send_On`). This is one-to-one for a model written in PEP 8
   (class names start with a capital); the reverse translator writes a class name with a capital first
   letter. B: no exception; the nested class `Lamp` is `part Lamp`, and the subject reference of a state
   machine needs a new form in the language (a name for the subject, e.g. `subject_name = "game"`),
   because the pilot rejects `ref SnakeGame : SnakeGame;`. B changes the language more.
   *maldun, 2026-12-21: A. Python cannot hold two objects of one name, SysML keeps them apart by kind;
   this is a deviation we accept. A reverse translation of SysML in which a state machine (or another
   element) has the same name as another element of the Python scope reports an error: the model
   cannot be turned into SnakeOIL.* (To go into the requirements of G-REVERSE.)
3. **Generated port definitions** (`power_on: Port[In, bool]` in part `Heater`). A (recommended): owner,
   nested parts and port name are joined with underscores and end in `_Port`: `Heater_power_on_Port`,
   `Heater_Coil_power_on_Port`. B: keep today's look by converting only this name (a camel-case
   conversion stays in the writer, and the loss with it).
   *maldun, 2026-12-21: A. The code is generated anyway, and the name is stable when reversed (the
   reverse translator recognises the pair by the one feature, not by decoding the name).*
4. **Deviation D-2.** Removed (recommended): the names of the translation differ from the original in
   style, and the comparison step is what makes them equal. Or kept as a note on the comparison.
   *maldun, 2026-12-21: agreed.*
5. **Order of work.** Before the hardening of the core (recommended; this is a change of the core)
   and before A-55 steps 2 to 4. The reverse translator is not touched. *maldun, 2026-12-21: agreed.*

## What I measured
- 42 call sites of `camel`, `lower_camel`, `upper_camel`: `writer/structure.py` 18, `writer/actions.py` 7,
  `writer/derivations.py` 7, `writer/requirements.py` 2, `support/rendering.py` 1, `support/names.py` 2.
- 17 requirements touched, one new (table); 9 files in `tests/` mention camel case.
- The 14 examples use snake case in 26 member lines at least; their outputs change, nothing in the
  models.
- Staging measurement (`staging/a57/step1-measurements.md`, in a copy, repository untouched): with the
  conversion switched off 96 of 1212 fast checks fail, all on expected names or golden outputs (77 in
  `tests/acceptance`, 5 in `tests/integration`, 14 in `tests/unit`); nothing breaks in the writer.
  `writer/hiding.py` needs no change (the writer hands it the spelling functions). The protected patch
  touches 29 check files and one helper, more than the 8 files that name camel case.

## What this does not settle
- The `*/` loss of A-55 step 1 (an escape that changes the text) and the other spellings of that probe:
  A-55.
- A reverse translation itself (G-REVERSE stays "later").
- Whether a name that is a Python keyword or SysML keyword needs more than quoting (unchanged).

## Cost (estimates)
Code: remove 42 conversions, move three functions to `tools/` and add the conversion to the
comparison (about 60 lines). Requirements: 16 texts changed, one withdrawn, one new. Protected
checks: a staged patch of 29 check files and one helper (golden outputs and expected names), new expected outputs for 14 examples.
An install script as for A-52, a dry run in a copy with all stages, a pilot run of the 14 examples and
of the nine OMG ports (the comparison must still pass after the conversion).

## Decision
- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-21
