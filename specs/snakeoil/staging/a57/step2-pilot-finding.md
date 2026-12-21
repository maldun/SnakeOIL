# A-57 / A-58 dry run: the pilot probe of the library names (open finding)

Found in the dry run (`~/prog/Skills/SnakeOIL-dryrun-a57`), not yet decided.

## What happens
`tools/probe_library_features.py --check` (the large check `test_the_table_is_what_the_pilot_resolves`,
REQ-SWR-067) passes in the repository and fails in the dry run. Cause: the probe names each probe
file after the library name it tests, and the writer used to turn that module name into the package
`Actions`. With names as written the package is `actions`. A first fix (a neutral file name `P<n>`)
is in the dry run, but two places still differ from the committed table:

| place | names in the committed table | names the new probe finds |
|---|---|---|
| `subject_type` | 86 | 67 |
| `type_action` | 429 | 79 |

The other nine places are identical.

## What I checked
- A single probe file (`attribute def actors; action def Act { action p|P { out r : actors; } }`,
  package `X` or `P0`) is accepted by the pilot in all four combinations. So the old table's 429 names
  in `type_action` do not come from the nested name `p` / `P`, nor from the package name alone.
  The committed table most likely carries effects of the batch run (many probe files in one pilot run).
- Re-deriving the table with the changed probe (`--write` in the dry run) makes two unit checks fail,
  `test_the_table_has_the_names_the_pilot_resolved[type_action-actors-True]` and
  `[subject_type-parts-True]`. They record names that the pilot reported in A-34 / A-35.

## Not decided (needs maldun)
1. Is the committed table right (then the new probe must reproduce it, and I look for the batch effect),
   or is the probe's old result an artifact (then the table shrinks and the two recorded names are
   re-measured one file at a time)?
2. Related risk of A-57: a module named like a library feature (`parts.pyoil`) now gives `package parts`.
   The probe shows that a package name can change the pilot's verdict. Needs its own probe and a rule.

Until this is settled the large checks `unit-pilot` cannot pass for A-57.

## Re-measured one file at a time (maldun's decision)
`actors` (type_action) and `parts` (subject_type): ACCEPTED by the pilot, with the old writer in the
repository and with the new writer. A sample of 10 more names that only the old table lists
(`actorParameter`, `crossFeature`, `framedConcern`, `isReference`, `nestedMetadata`; `actions`,
`calculations`, `flows`, `links`, `parts`) are all ACCEPTED one file at a time. So the extra names of
the old table came from the batch run, not from the pilot's reading of the name.

Consequence in the dry run: the table is re-derived with the probe (neutral file names `P<n>`):
`subject_type` 86 -> 67, `type_action` 429 -> 79; the two unit rows become `False`.

## Decision (maldun): module names
The risk of a module named like a library feature (`parts.pyoil` gives `package parts`) is not part of
A-57 or A-58. It becomes a separate follow-up amendment, with the proposal to accept it as a known
issue: Python has the same problem with module names (a module `parts` shadows names in the same way).
The follow-up decides between "known issue, documented" and "a probe and a rule".
