# Verification report: slice 2 of G-MVP.CORE (structure translation)

Verifier: independent agent, fresh session, branch `goal/mvp.core` at 8b60132, baseline tag `plan-baseline-slice2` (990935c).
Scope: N-1, N-4, N-2/N-2.1, N-3/N-3.1, translate command (REQ-TRN-001..003). Slice 1 not re-verified.

## Verdict proposal: Verified with findings
All checks in scope are green and no protected material changed. The adversarial review found no code execution and no defect against a stated requirement that a test pins. It did find gaps: data loss with `-o` equal to the input, tracebacks with exit code 1 for non-UTF-8 and over-deep input, silently ignored constructs, and output the pilot rejects for valid-looking input. They are mostly specification gaps (amendment) and two implementation robustness defects (Phase 3). No blocker.

## 1. Protected material
- `git diff plan-baseline-slice2..HEAD -- tests/acceptance tests/helpers tests/smoke specs/snakeoil/test-requirements.md stages.yaml specs/snakeoil/plausibility.yaml specs/snakeoil/decomposition.yaml` is empty (verified, no output). `git log plan-baseline-slice2..HEAD` has only the 5 feat commits plus 1d12e43 (vocabulary), none touching tests.
- The tag is 990935c; its parent 2399687 holds "slice 2 test requirements approved". `git diff 2399687 990935c` adds only new files (tests, golden, mocks, smoke, plan.md +1, specification.sysml, test-requirements.md); no test line of an earlier commit was deleted. The "group-table/ruff fix" is inside the tagged baseline, so there is no change after the tag. Nothing unapproved found; no A-nn is needed for slice 2.
- skip/xfail: none in tests/acceptance or helpers. The only `skipif` is the "no container engine" condition of the smoke modules (test_real_pilot.py, test_slice2.py); on this machine they ran (6 passed).

## 2. Re-run
- `./.venv/bin/pytest -q`: 91 passed, 6 deselected (large).
- `./.venv/bin/ruff check src tests`: All checks passed.
- `./.venv/bin/mypy src`: Success, 20 files.
- `./.venv/bin/pytest -q tests/smoke -m large`: 6 passed in 28 s (podman, pilot from cache).
- Golden file directly through the pilot: `refcheck check tests/helpers/golden/thermostat_structure.sysml` gives ACCEPTED.
- Not a fresh checkout/CI: run in the existing .venv of the working tree (git status clean afterwards). Lock-file environment rebuild not done.

## 3. Verification matrix
Every requirement below has a test carrying `@pytest.mark.req("<ID>")`; check ID = TC-<same suffix> (TC-IFC-002, TC-IFC-004 for the interfaces); all ran in the 91 passed (REQ-WRT-003 also in the smoke run, REQ-REF-005 smoke SMOKE-TRN-001).

| Requirements | Check | Test file | Result |
|---|---|---|---|
| REQ-LIB-001..008 | TC-LIB-001..008 | tests/acceptance/vocabulary/test_vocabulary.py | pass |
| REQ-DIA-001..007 | TC-DIA-001..007 | tests/acceptance/diagnostics/test_diagnostics.py | pass |
| REQ-RDR-001..006 | TC-RDR-001..006 | tests/acceptance/reader/test_read_model.py | pass |
| REQ-SRD-001..012 | TC-SRD-001..012 | tests/acceptance/reader/test_read_source.py | pass |
| REQ-WRT-001, 002 | TC-WRT-001, 002 | tests/acceptance/writer/test_write_structure.py | pass |
| REQ-WRT-003 | TC-WRT-003 | tests/smoke/test_slice2.py (real pilot) | pass (-m large) |
| REQ-SWR-001..012 | TC-SWR-001..012 | tests/acceptance/writer/test_write_structure.py | pass |
| REQ-TRN-001..003 | TC-TRN-001..003 | tests/acceptance/translate/test_translate.py | pass |
| IF-002 | TC-IFC-002 (stand-in and reader) | tests/acceptance/contract/test_if_002_structure_model.py | pass |
| IF-004 | TC-IFC-004 (fake and real) | tests/acceptance/contract/test_if_004_problem_record.py | pass |

Requirements without a running test: none.
Tests weaker than their scenario:
- TC-SWR-006 and the defaults rule: only the four spec literals are tested; the edge forms (inf, nan, -0.0, 1e-05, newline and non-ASCII str, bool-vs-int) are not (they are not in the scenario either, see F-5, F-9).
- TC-SRD-009: the scenario text says "column of the syntax error" and the requirement rationale says "line 4 column 18", the test asserts column 14, which is what Python gives for `class A(Part)`. The requirement example is wrong (plan text defect, F-12). Test is correct.
- TC-SRD-001/TC-RDR-001 do exercise execution (marker file, raise), but TC-SRD-001 asserts no trace of a call, only absence of an exception. Adequate with TC-RDR-001.
- TC-TRN-002 "unreadable file" is a directory, not a permission-denied or non-UTF-8 file, so the non-UTF-8 path in F-2 is untested.
- TC-IFC-002 and the stand-in/real pair do run the same invariants (TR-SL2-006 met).
Other tests mirror their scenarios step by step with Given/When/Then comments.

## 4. Test requirements
| TR | Result |
|---|---|
| TR-SL2-001 isolation | met: stage-1 tests use no network or engine; tmp_path used where files are written (smoke excepted by design). Inspection. |
| TR-SL2-002 hand-counted lines | met: sources are small literal strings with hand-written line numbers (test_read_source.py). |
| TR-SL2-003 exact strings | met: exact equality / line membership in writer tests; format test exact. |
| TR-SL2-004 golden accepted by pilot | met: golden file ACCEPTED directly (verifier run) and via TC-WRT-003/SMOKE-TRN-001 (writer output equals golden by TC-SWR-011/TC-TRN-001). |
| TR-SL2-005 strict mypy | met: tests run `mypy --strict` (lock version) on the committed vocabulary and a copy of the example. Plus `mypy src` clean. |
| TR-SL2-006 contracts | met: both suites parametrized over stand-in and real provider. |
| TR-SL2-007 smoke conditions | met on this machine (podman, network/cache, pins). Owner's reference machine assumed; I cannot confirm it is the reference machine. |
| TR-SL2-008 marker file, "verified by mutation" | test uses a marker file. No mutation result was recorded in the log. I ran one: in a scratch copy under the scratchpad directory I inserted `exec(compile(source, file, "exec"), {})` into read_source; 6 reader tests failed, including TC-SRD-001. Met. |
| TR-GEN-001/003, TR-CHK-*, TR-ENV-* | slice 1, not re-verified; GEN-001 (venv, no network) consistent with the run. |

## 5. Findings (code vs specification, both directions)
Severity: M = medium, L = low. Inputs were run through `python -m snakeoil translate` or `main()`; scratch files only under the scratchpad directory.

### Behavior or defects against stated requirements
- **F-1 (M, Phase 3 + amendment) `-o` equal to the input overwrites the model.** `translate same.pyoil -o same.pyoil` exit 0, and same.pyoil now starts with `package Same {`. The log lists "overwritten without asking" but not this. Data loss; decide in REQ-TRN-001 and refuse (exit 2).
- **F-2 (M, Phase 3) Non-UTF-8 input and too complex input escape as tracebacks with exit code 1.** Files `\xff\xfe\x00` and one with a Latin-1 byte in a string: `UnicodeDecodeError` traceback (read_text, translate.py catches only OSError). A model with 200000 `+` terms or 200000 `.b` attribute chain: `RecursionError`; a line with 100000 `-` signs: `MemoryError: Parser stack overflowed`. Python's exit code for an uncaught exception is 1, which REQ-TRN-002 reserves for "the model has an error"; scripts cannot tell a broken translator from a bad model. Violates REQ-TRN-002 (2 = translator failed) and REQ-RDR-003 (not valid source should be a reported problem). Null byte is handled (error at 0:0).
- **F-3 (L, Phase 3) UTF-8 BOM rejected.** `\xef\xbb\xbf` + valid model: `bom.pyoil:1:1: error: invalid non-printable character U+FEFF [syntax]`. A BOM file is valid Python 3.12 (REQ-SYN-001, REQ-RDR-003); read_text uses the locale encoding, not utf-8-sig. Also the encoding of reading and writing depends on the locale (write_text without encoding).
- **F-4 (M, Phase 2/3) Reader silently drops constructs, although REQ-RDR-006/REQ-SRD-012 say unsupported constructs shall be reported.** Observed (exit 0, nothing on stderr, nothing in the output): `class B(A)` where A is a part (log lists it); `class B(snakeoil.Part)`; `class C(bytes)`; a body statement in a unit-type class (`class C(float): x = 1`); classes in a function; for signature ports `*args`, keyword-only parameters and defaults, and the first parameter regardless of its name (`def f(a: int)` loses `a`); `class A[T](Part)`, decorated part classes. A model with a subclass in it produces valid-looking SysML with a part missing. `class D(C)` with C a unit type gives the misleading `undefined type 'D'`.
- **F-5 (M, amendment) Writer accepts reader output the pilot rejects.** Each written with translate and checked with `python -m snakeoil.refcheck check` (REJECTED):
  - member names that are SysML keywords: `part`, `in`, `out`, `def`, `attribute` (`attribute part : Integer;` -> no viable alternative); a part named `part`;
  - non-ASCII identifiers: `class Ä(Part)` with `größe` -> no viable alternative at 'Ä', 'ö', 'ß' (valid Python identifiers);
  - package name from the file stem: `my-model.pyoil` -> `package My-model`, `1model.pyoil` -> `package 1model`, `my model.pyoil` -> `package My model`, `a.b.pyoil` -> `package A.b` (all rejected); `thermostat_structure.txt` -> accepted;
  - float default `1e999` -> `= inf` (`Couldn't resolve reference to Element 'inf'`), `-1e999` -> `-inf`;
  - names that reduce to nothing: member `_` gives `attribute  : Integer;` (empty name).
  No diagnostic is given for any of them; the reader only checks names for `start`/`self`. REQ-WRT-003 only demands acceptance for "a valid structure model", so a requirement for valid SysML names (error or escaping `'...'`) is missing in the plan.
- **F-6 (M, amendment) Name collisions are not detected.** After camel-casing and stripping underscores: `max_safe` and `maxSafe` give two `maxSafe`; `_x`, `__y`, `x_`, `x` all give `x`; ports `p_q` and `pQ` give two `port def APQPort` and two usages; a signature parameter named `result` and the output both `result`; duplicate parts, duplicate members (`x: int` then `x: float`) and a unit type and a part with the same name are written as they are. The pilot accepts these with "Duplicate of other owned member name" warnings (so no rejection), but the semantics are wrong. Also a port and an attribute of the same name `p`.
- **F-7 (L) Defaults are not checked against the attribute type.** `x: attribute[int] = 'a'` gives `attribute x : Integer = "a";` (pilot: ACCEPTED with warning "Bound features should have conforming types"). `-True` is rejected as unsupported (ok), `True` on an int attribute is written `true`. Large int literals are written unchanged. `-0.0` is written `-0.0` (accepted), `1e-05` written `1e-05` (accepted, verified with a correctly named file), `1e20` -> `1e+20` accepted.
- **F-8 (L) Reserved-name warnings are narrower than REQ-DIA-006/REQ-SWR-012 suggest.** The check is on the source member name, not the written name: member `self_` is written `self` (the pilot warns "Duplicate of inherited member name 'self'") but the translator is silent. Parameters of signature ports (`in start`), part names and unit type names are not checked. The warning position is the fabricated `<module>.pyoil:<line>:1` (not the real path, column always 1); errors use the real path. Reserved-name warnings are lost whenever the model has an error (writer not run; logged). Message text and column 1 are logged by the implementer.
- **F-9 (L) Columns are UTF-8 byte offsets for lines with non-ASCII text before the position** (`    é = 1; x = 2`: x reported at column 13, character column 12). Tabs count one character. CR LF line ends give correct line numbers.
- **F-10 (L) Reader complexity is quadratic.** 50000 small parts (100003 lines) took 15 s (`node in parts` list membership). Not a requirement problem for the MVP.
- **F-11 (L) `-o` details.** `-o` pointing to a directory or a non-existent folder: message, exit 2 (good). An error model leaves an existing output file untouched (good, "nothing is written"). `-o -` creates a file named `-`. Output written with `write_text` converts LF on Windows (REQ-SWR-011 across machines): not checked here. Output is not written atomically.
- **F-12 (L, plan text) REQ-SRD-009 rationale says column 18; Python reports 14 for the test source.** The test is right; the requirement example needs a fix.

### Specification behavior with no requirement (additional to the log's list)
Imports are not checked: any class named `Part`-derived by name, any `port` decorator, `attribute[...]` by name (log). Type-name shadowing (`class int(float)`, a part named `Integer`) is accepted and writes a clash with the scalar types. A port function with a missing return type or `-> None` has no output. The member `result` is reserved by the signature port convention (log). Reader recognizes `x: (y)` forms like `(x): attribute[int]` (parenthesized target is accepted as plain name). `Port[In, T]` direction requires bare `In`/`Out` names. Parts are read only from the top level of the module.

### What did NOT happen (good)
- No execution of a model: top-level `__import__('os').system('touch ...')`, `os.system(...)` calls, decorators writing files, default-argument and annotation calls: none of the files `/tmp/PWNED_*` appeared; the marker mutation test shows the check has power.
- src/snakeoil/reader, writer, translate.py, diagnostics.py, model.py: `grep` for eval, exec, compile, importlib, `__import__`, subprocess, os., shutil finds nothing except a docstring in reader/structure.py. The only parser is `ast.parse`.
- Deeply nested parentheses (200) read fine; 5000 give a syntax error (not a crash). Null byte is a reported error.
- Empty file, comment-only file, only unit types, a self-referencing part: exit 0 with a valid package (pilot ACCEPTED for empty, only-unit and self reference).
- Missing file, directory as model, unreadable file (permission), usage errors: exit 2 with message. Relative paths work. Model with an error: exit 1, empty stdout.
- Intermittent: a first batch of ~25 pilot runs reported "pilot failed to run" for several files that were ACCEPTED when re-run singly (slice 1 code, runner behavior; not reproduced). Not attributed to slice 2.

## 6. Architecture check
Parts: LanguageLib -> vocabulary.py, Diagnostics -> diagnostics.py, Reader/StructureReader -> reader/structure.py, Writer/StructureWriter -> writer/structure.py, Translator -> translate.py/__main__.py. Data of IF-002 in model.py (the architecture models it as items, no part; acceptable). Imports: reader and writer import only diagnostics and model; the writer does not import the reader; the Translator composes them (matches flow reader -> writer through the Translator and the two flows to Diagnostics). vocabulary.py imports only the standard library. The flow writer.textOut -> referenceCheck is not implemented by the translate command (translation does not call the pilot; planned for a later slice, consistent with the requirements). No code dependency without a flow. RequirementReader/Writer and Behavior parts are absent (out of slice).

## 7. Static and security review
Path handling: `-o` is used with `Path.write_text`, no sanitizing, same-path check missing (F-1), no symlink handling, no atomic write. Exceptions: OSError caught; ValueError from `report()` cannot occur for fixed kinds; UnicodeDecodeError, RecursionError, MemoryError, ValueError (null byte is handled by `ast.parse` as SyntaxError in 3.12) escape (F-2). The user controls the model file only; no shell, no subprocess in slice 2 code. ruff and mypy clean; bandit/vulture/dependency audit not run (not installed in .venv as far as seen); no new dependencies. License file headers present.

## 8. Not checked
- Fresh-checkout/CI run and stage log (`run_stages.py`, `merge_gate.py`); lock-file rebuild of the environment.
- trace_check.py, goal_check.py, req_lint.py, decomp_check.py, test_doc_check.py, req_plausibility.py (not run).
- Reference hardware of TR-SL2-007; quality.md characteristic evidence; Windows line ends.
- Human review of specification mismatches (batched review): left to the team.

## 9. Routing
| Finding | Destination |
|---|---|
| F-1, F-2, F-3 | Phase 3: reopen translate/reader, regression test first |
| F-4 | Phase 2 (requirement for part inheritance and reporting of ignored constructs) then Phase 3 |
| F-5, F-6, F-7, F-8 | Phase 2 amendment (valid-name rules, collisions, default type check, warning scope), then Phase 3 |
| F-9, F-10, F-11 | backlog |
| F-12 | Phase 2 text fix |
| Notes for Phase 7 | users may expect a part subclass to work, and expect umlaut names |
