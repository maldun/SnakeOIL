# Amendment A-59 (proposed 2026-12-21): behaviour that only the code states gets requirements (M-6, L-7)

Sign with: M-x requirement-sign

Status: Approved

Draft for maldun. This file changes nothing. After your decision I stage the package
(`staging/a59/`: the requirements, their test cases, the protected checks, one install script)
and a dry run on a copy of the repository, as for A-56.

## Why
`verification-report-g-mvp-4.md`, M-6 (and L-7): the translator does seven things that no
requirement states. They are in the code and in unprotected unit tests, so a later change can
drop them and no check that a person approved would notice (M42: behaviour without a requirement).
REQ-TRN has three requirements; REQ-DGN-003 is generic. The report offers two ways: write the
requirements, or remove the behaviour. Removing is wrong for most of them: a translator that
replaces a link by a file, loses the old output on a full disk or breaks on a BOM is worse.

## What the code does today (read from `translate.py`, `support/source.py`, the unit tests)
| # | Behaviour | Where | Unit checks today |
|---|---|---|---|
| 1 | Output is UTF-8 in every locale, on a file and on standard output; a file name with umlauts gives the same package name | `translate.emit`, `support/source.module_name` | `test_output_encoding.py` (2), `test_output_findings.py` (2) |
| 2 | An output file that exists is written into, not replaced: owner, mode and links stay; a device or a link to one is written into | `translate.write_file` | `test_output_findings.py` (5) |
| 3 | A failed write puts the old content back, leaves no new part-file, says so when the old content cannot be put back; exit 2 | `translate.write_file`, `_put_back` | `test_output_findings.py` (4), `test_output_encoding.py` (1) |
| 4 | An output path that is the model file is refused, nothing is written; exit 2 | `translate.usable` | `test_output_findings.py` (1) |
| 5 | The model is read as UTF-8 with or without a byte order mark; a file that is not UTF-8 gives a message and exit 2 | `translate.read_and_write` | none that names it |
| 6 | An integer outside -2147483647 to 2147483647 in an attribute default, a constraint, a guard or a trigger is an error (the pilot cannot read it); the limits themselves and large floats are read | reader | `test_number_limits.py` (3) |
| 7 | Source text that a message names is cut at 40 characters (`...` at the end); a number too long to print is named "a very long number" | `support/source.source_name` | `test_output_findings.py` (1, the number); the cut itself has none |

Closed standard output and a full disk (`/dev/full`) are already covered by REQ-TRN-002 (exit 2
when the translator fails to run); their unit checks (`test_output_findings.py`, 2) move with it.

## What I propose
Seven requirements, EARS form, status Draft until you approve them in Emacs:

- **REQ-TRN-004 Output encoding.** The SnakeOILSystem shall write the SysML text as UTF-8, to a file and to standard output, whatever the locale, and shall name the package after the file name in the same way in every locale.
- **REQ-TRN-005 Output written into.** When the output path names an existing file or a device, the SnakeOILSystem shall write into it and shall not replace it, so that its owner, mode and links stay.
- **REQ-TRN-006 Failed write.** If writing the output fails, then the SnakeOILSystem shall put the old content back, shall leave no new file, shall say so if the old content cannot be put back, and shall end with exit code 2.
- **REQ-TRN-007 Output is not the model.** If the output path is the model file, then the SnakeOILSystem shall write nothing, name the file in a message and end with exit code 2.
- **REQ-TRN-008 Model file encoding.** The SnakeOILSystem shall read the model file as UTF-8 with or without a byte order mark and, if it is not valid UTF-8, shall say so and end with exit code 2.
- **REQ-DGN-006 Integer range.** If an integer in an attribute default, a constraint, a guard or a trigger is outside -2147483647 to 2147483647, then the SnakeOILSystem shall report an error that names the place and the range, and shall read the limits themselves.
- **REQ-DGN-007 Long names in messages.** If a message names source text longer than 40 characters, then the SnakeOILSystem shall cut it to 37 characters and end it with `...`, and shall name an integer too long to print "a very long number".

Parents: FR-2 and FR-13 for REQ-TRN-004 to 008 (as REQ-TRN-001/002), NFR-3 for REQ-DGN-006 and
007 (as REQ-DGN-003). Priority Must for 004 to 008 and 006; Should for 007. Each carries
`Verification method: Test` and the test cases TC-TRN-004 to 008, TC-DGN-006 and 007.

**Evidence.** As in A-53 (REQ-REF-012): the unit checks above move into protected acceptance
checks (`tests/acceptance/translate/test_output_a59.py`, `test_input_a59.py`,
`tests/acceptance/diagnostics/test_numbers_a59.py`), tagged with the new requirement IDs; the
unit files are removed in the same install. Four checks are new: a BOM model (5), a model that is
not UTF-8 (5), the cut at 40 characters with the exact result (7), and an output equal to the
model by a link (4). TR-A59-001 asks that the cases at the limits be written from the documents
(the pilot range, UTF-8) and not read from a run. About 30 checks in all; the large ones stay few.

## What this does not change
No source file changes. The behaviour stays as it is; the requirements describe it and the checks
guard it. If a requirement text turns out to differ from what the code does, the code wins and I
change the text before you approve it.

## Decisions
1. Seven requirements as above (recommended), or fewer (for instance REQ-TRN-005 and 006 as one).
2. Evidence by moving the unit checks into protected acceptance checks (recommended, as A-53),
   or leave them where they are and mark the requirements `Verified by` the unit file (a
   protected path is not needed, but an agent can change that evidence).
3. The cut at 40 characters (REQ-DGN-007) is kept at Should; or removed from the amendment, and
   the limit stays an implementation detail.

- Decided by: Mal'Dun Finsterschreck
- Date: 2026-12-21

## Corrections found while staging (2026-12-21, after your signature; the decisions stand)
- The test cases of REQ-TRN-004 to 008 are **TC-TRN-014 to 018**: TC-TRN-004 to 013 already belong to other requirements. TC-DGN-006 and 007 are as written.
- The table above says one unit check exists for the output equal to the model (row 4) and none for the cut at 40 characters; in fact there is none for rows 4 and 5 and only the number of row 7. So the new checks are six: a BOM model, a model that is not UTF-8, the output equal to the model, a link to the model, the cut to 37 characters and `...`, and exactly 40 characters kept whole (about 30 checks in all, 1218 fast checks after the install, was 1212).
- The unit file `test_output_findings.py` also held one check of REQ-SRD-051 (`trigger` that is not None). It stays a unit check, in `tests/unit/test_trigger_not_none_a59.py`.
- The checks `test_closed_standard_output` and `test_a_full_standard_output...` keep their requirement ids (REQ-TRN-001, REQ-TRN-002).
