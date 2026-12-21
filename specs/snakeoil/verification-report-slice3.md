# Verification report: slice 3 of G-MVP.CORE (requirements translation)

Verifier: independent agent, fresh session, branch `goal/mvp.core` at bfc2961, baseline tag `plan-baseline-slice3`.
Scope: T-14 to T-18 (the plan lists T-14 to T-17 as the slice's tasks; T-18 is the translate step and is also in the slice): N-1 (REQ-LIB-009..012), N-2/N-2.2 (REQ-RQR-001..016, REQ-RDR-007..009, IF-006), N-3/N-3.2 (REQ-RQW-001..013, REQ-WRT-004, 005), REQ-RQT-001..005, REQ-SYN-004, 005, 008, 011. Slices 1 and 2 not re-verified.

## Verdict proposal: Verified with findings
All checks in scope are green and no protected material changed. No code execution of a model was found. The review found no defect against a stated requirement that a test pins. It found specification gaps where valid-looking input gives output that is silently wrong or ambiguous (duplicate requirement ids and names, empty id, requirement without a constraint, an unrecognized `constraint` form is ignored). None is a blocker.

## 1. Protected material
- `git diff plan-baseline-slice3..HEAD -- tests/acceptance tests/helpers tests/smoke specs/snakeoil/test-requirements.md stages.yaml specs/snakeoil/plausibility.yaml specs/snakeoil/deferred.md specs/snakeoil/decomposition.yaml .claude` is empty (verified, no output).
- `git log plan-baseline-slice3..HEAD` shows 5 commits (f9b7725 lib, e5ae807 reader, d16214c writer, e65edb7 translate, bfc2961 handover). The diff touches only src/, specs/snakeoil/{deployment/current-state.md, handover.md, implementation-log.md, prototype/status.md}. No A-nn amendment is needed or logged for slice 3.
- skip/xfail in tests/acceptance and tests/helpers: none found (grep empty).
- Handover claim "slice 3 not verified yet" matches.

## 2. Re-run
Environment: the existing .venv of the working tree (not a fresh checkout), `PYTHONPATH=src`.
- `./.venv/bin/pytest -q`: 322 passed, 8 deselected.
- `./.venv/bin/pytest -q -m large` (podman, pilot from cache): 8 passed in 49 s.
- `./.venv/bin/ruff check src tests`: All checks passed.
- `./.venv/bin/mypy src`: Success, 24 source files.
- `git status` clean after all runs (I wrote scratch files only under the scratchpad).
- Real pilot on the verifier's own outputs: example-like models with `not`, chains, nested implies, odd prose, non-ASCII names, a keyword class name `state` and parameter `part`, were ACCEPTED (see section 5).

## 3. Verification matrix
Every requirement below has at least one test carrying `@pytest.mark.req(...)` (grep of all markers in tests/); all ran in the 322 passed.

| Requirements | Check | Test location | Result |
|---|---|---|---|
| REQ-LIB-009..012 | TC-LIB-009..012 | tests/acceptance/vocabulary | pass |
| REQ-RQR-001..016 | TC-RQR-001..016 | tests/acceptance/reader/test_read_requirements.py | pass |
| REQ-RDR-007..009 | TC-RDR-007..009 | tests/acceptance/reader | pass |
| IF-006 | TC-IFC-006 | tests/acceptance/contract/test_if_006_requirement_model.py | pass |
| REQ-RQW-001..013 | TC-RQW-001..013 | tests/acceptance/writer | pass |
| REQ-WRT-004, 005 | TC-WRT-004, 005 | tests/acceptance/writer | pass |
| REQ-RQT-001..005, REQ-SYN-004, 005, 008, 011 | TC-RQT-001..005, TC-SYN-* | tests/acceptance/translate | pass |
| SMOKE-RQT-001 | stage 3 | tests/smoke (real pilot) | pass (-m large) |

Requirements without a running test: none. Not run: trace_check.py, goal_check.py, req_lint.py (see section 8). Tests mirroring their scenario step by step was sampled, not read exhaustively.

Notes on test strength (not defects):
- The tests cover the stated expression forms; the pilot-acceptance of precedence edge cases rests on the golden file and the example plus my own spot checks below.
- No test or requirement covers duplicates or an empty id (F-1, F-3).

## 4. Test requirements
Slice 3 uses the same TR-SL2/TR-GEN items as slice 2; the smoke check ran on the real pilot via podman as TR demands. I did not re-derive each TR individually for slice 3 beyond: stage-1 tests need neither network nor engine (inspection of imports: reader and writer import only diagnostics, model, names), exact string comparisons against the golden file. Reference hardware cannot be confirmed.

## 5. Findings (code vs specification, both directions)
Severity: M medium, L low. All inputs were run through `python -m snakeoil translate`; scratch under the scratchpad directory.

- **F-1 (M, Phase 2 amendment, then Phase 3) Duplicate requirement ids and requirement names are accepted.** Two requirements with id `R1` and two classes named `A` give exit 0 and two `requirement def <'R1'>` and two `A`. The pilot only warns ("Duplicate of other owned member name"). A requirement class named like a part (`class T` with part `T`) also gives exit 0 (pilot ACCEPTED with duplicate warning). Slice 2 made name collisions of the structure errors (A-03); requirements were not included. The id is the traceability key, so a duplicate silently breaks it.
- **F-2 (M, Phase 2) A requirement without a recognized constraint is written without one, with no message.** No `constraint`, an `async def constraint`, or a second `constraint` (the first wins silently) give exit 0 and a requirement def with only the subject. REQ-RQR-004/005 define what is read but no requirement says what happens otherwise; the implementer did not log this in "Unspecified behavior". A model author who misspells `constraint` gets an empty requirement. Consider a warning.
- **F-3 (L, Phase 2) Empty id is accepted.** `@requirement(id="")` writes `requirement def <''> A`; pilot ACCEPTED. REQ-RQR-016 only covers a missing id. Also, a non-literal id (`id=ID`) is reported as "has no id", which is acceptable but the message could say "not a string literal".
- **F-4 (L, Phase 2) Silent ignoring as in slice 2 F-4.** A `@requirement` class not at top level, `subject: T = ...` or `subject = "T"` (the latter reports "no subject", fine), and a class in a function are ignored or reported with a weaker message. Positional `@requirement("X")` is reported as "no id" (fine). The staticmethod decorator is not checked (REQ-RQR-004 says "static method"; a plain function with one parameter is accepted).
- **F-5 (L, Phase 3, wording) Message details.** The port-in-path error carries the kind `Attribute` as problem name (`[Attribute]`) although the member is a port (the message text is right); problem names for unsupported items are AST class names, not source names. The warning for prose is placed at the fabricated file name `<module>.pyoil:<line>:1` (known from slice 2, F-8, logged). Reader warnings and errors are combined only when there is no error (logged).
- **F-6 (L, Phase 3) Complexity.** `translate.main` now has C901 complexity 11 (limit 10). ruff's default selection does not flag it; only `--select C901` does. Not a check of the project today.
- **F-7 (L, Phase 2) Doc text.** The prose is written on one line and `/*` inside the prose is kept (the KerML comment does not nest; the pilot ACCEPTED it). The log lists the `*/` rule and the one-line rule as proposals for REQ-RQW-012; the amendment is still to be made.
- **F-8 (L) Unspecified behavior implemented but not in the requirements** (add to the log or the requirements): the default parameter name `t` when a requirement has no constraint (reader returns `"t"`); a negative numeric literal under unary minus is folded into one constant (`- -2` gives `-(-2)`, accepted by the pilot); `-True` is read as negation of a bool.

### Checked and fine
- Precedence: spot checks `not (t.a == t.b) or not (flag and (a < b and b < 3)) and -(t.a + 1) < -(-2)` and nested `implies` (`(a implies a) implies (a implies b or c)`) are written with minimal parentheses and ACCEPTED by the pilot. Chain `a < b < c` becomes `a < b and b < c`.
- Identifier hardening: class named `state`, parameter named `part` are quoted (`'state'`, `'part'`); non-ASCII class name and id (`'Größe'`, `<'Ä-1'>`) are quoted and ACCEPTED. An id containing `'`, `\` and `*/` is escaped and ACCEPTED.
- Error handling: unknown member, port path, part usage as path end, `always` inside an expression or nested, conditional expression, `%`, `**`, `//`, 1e400 literal, extra lambda parameters, local variable, wrong parameter annotation, undefined subject, missing id/subject: each gives a located error and exit 1; several errors are reported in one run, other requirements are still read.
- Large input: 3000 chained `+` gives "the model is too large or too deeply nested", exit 2 (not a traceback). 150 nested parentheses are read fine. A UTF-8 BOM is now accepted (utf-8-sig), so slice 2 F-2, F-3 are closed in translate.
- No execution of a model: grep for eval, exec, compile, importlib, `__import__`, subprocess, os., shutil in reader, writer, translate, vocabulary finds only `re` use. The only parser is `ast.parse`. Slice 2's marker-file tests cover execution; the requirement reader adds no new execution path (it walks the same tree).
- Vocabulary: `requirement` sets an attribute on the class at import time (only when someone imports a model as Python, not done by the translator); `implies` and `always` are plain functions; strict mypy accepts the example (tests run mypy --strict).

## 6. Architecture check
Parts: RequirementReader -> reader/requirements.py, RequirementWriter -> writer/requirements.py, Translator -> translate.py. Flows in architecture.sysml: reader.requirementOut -> writer.requirementIn, reader.problemOut and writer.problemOut -> diagnostics. Code: requirements reader imports diagnostics and model only; writer/requirements.py imports diagnostics, model and writer.names; writer/structure.py imports writer/requirements.py (the structure writer calls the requirement writer, while the architecture lists them as two parts both fed by the Translator; the call goes writer -> writer, inside the Writer, so no cross-part dependency without a flow). The reader does not import the writer. Translate composes reader and writer. The flow writer.textOut -> referenceCheck is not implemented by `translate` (as in slice 2; consistent with the requirements). RequirementModel (IF-006) in model.py. No dependency without a flow found. (Contract file location: `specs/snakeoil/contracts` does not exist; the model docstring refers to `contracts/` — the handover says contracts are in the spec folder; I did not locate IF-006's file and could not diff it against model.py field by field. TC-IFC-006 passes with stand-in and real reader.)

## 7. Static and security review
- ruff and mypy clean; `ruff --select C901` flags `translate.main` (F-6). bandit, vulture and pip-audit are not installed in .venv; not run.
- No dependency or lock change since the baseline (`git diff --stat` for requirements-dev.lock, tools/, pyproject.toml is empty).
- File handling unchanged from slice 2 except `read_text(encoding="utf-8-sig")`; slice 2 F-1 (-o equals input) and F-11 not re-tested here.
- Output injection: ids, names, prose and string literals are escaped/quoted for the SysML text; verified with the pilot (section 5).

## 8. Not checked
- Fresh checkout/CI, lock-file rebuild, `run_stages.py`/`merge_gate.py`.
- `trace_check.py`, `goal_check.py`, `req_lint.py`, `decomp_check.py`, `test_doc_check.py`, `req_plausibility.py` (not run; plausibility of slices 2 and 3 is owner's, still due).
- IF-006 contract file against the data classes; per-test read of every scenario step; Windows line ends; reference hardware.
- Human batched review of specification mismatches.

## 9. Routing
| Finding | Destination |
|---|---|
| F-1 | Phase 2 amendment (duplicate ids and names are errors), then Phase 3 |
| F-2, F-3, F-4 | Phase 2 amendment (say what a requirement without constraint, empty id, ignored forms do), then Phase 3 |
| F-5, F-6 | backlog / Phase 3 |
| F-7, F-8 | Phase 2 wording amendment (as listed in the log) |
| Notes for Phase 7 | authors may expect a requirement with a misspelled `constraint` to be reported; ids are the traceability key |
