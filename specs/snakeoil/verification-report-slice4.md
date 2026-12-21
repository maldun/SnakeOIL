# Verification report: slice 4 of G-MVP (Flashlight structure, tasks T-19 to T-23)

Verifier: independent agent, fresh session, branch `goal/mvp` at 92f6ae5, baseline tag `plan-baseline-slice4` (85d91fa, the red acceptance tests). Range `4127820..HEAD` (7 commits).
Scope: REQ-LIB-013..017, REQ-SYN-012/013, REQ-SRD-014..022, REQ-RDR-011, REQ-SWR-016..021, REQ-WRT-006, REQ-STR-011..015, REQ-REF-004 (structure half); TC-LIB-013..017, TC-SRD-014..022, TC-RDR-011, TC-SWR-017..022, TC-WRT-006, TC-TRN-004, SMOKE-TRN-002, TC-REF-004. Slices 1 to 3 not re-verified.

## Verdict proposal: Verified with findings (one defect to fix first)
All checks in scope are green in my own runs, protected material changed only by the approved amendment A-10, and the code follows the spec and the architecture. The adversarial probing found one real defect that makes the pilot reject valid models (F-1: declarative or signature ports inside nested parts) and one violation of an existing requirement (F-2: feature collisions in declared port definitions). Both are outside what the 22 acceptance checks pin, so they stayed green. I propose: fix F-1 and F-2 in Phase 3 (regression test first), accept F-3 to F-8 as listed. No blocker for the Flashlight acceptance itself (REQ-REF-004 passes with the real pilot).

## 1. Protected material (check 2)
- `git diff plan-baseline-slice4..HEAD -- tests/acceptance tests/helpers tests/smoke stages.yaml specs/snakeoil/test-requirements.md specs/snakeoil/decomposition.yaml specs/snakeoil/plausibility.yaml`: exactly one change, `tests/acceptance/writer/test_write_structure_slice4.py` (2 lines: docstring example and the expected line `out 'state' : String;`). The matching `specs/snakeoil/test-spec.md` change (TC-SWR-018, 1 line) is the same edit. `test-requirements.md`, `stages.yaml`, `decomposition.yaml`, `tests/helpers`, `tests/smoke`: no change since the baseline. (Between 4127820 and the baseline, 85d91fa added the new tests and 35 lines of test requirements; that is the plan baseline itself.)
- The change matches amendment A-10 in `implementation-log.md` (owner decision, maldun, 2026-11-24; stop condition logged). `dev-staging/tc-swr-018-quote-state.patch` (untracked) is the same diff as the committed change, line for line. The pilot fact behind it is real: I confirmed `state` is in `tests/helpers/sysml_keywords.txt`, and REQ-SWR-013 requires quoting, so the amendment corrects a test that contradicted its own requirement. I cannot prove from git alone that the owner and not the agent applied it (one git author for all commits); the log names maldun as approver, so it is accepted on that record.
- No `skip`/`xfail` in acceptance tests. The only skips are the "no container engine" and "port not fetched" conditions; in my run no check was skipped (see section 2).
- Process notes: A-10 was committed inside the T-22 feature commit f132822 (not separately); the mirror `specs/snakeoil/specification.sysml` was not regenerated after A-10 (F-5).

## 2. Re-run (check 1), in `.venv`, `PYTHONPATH=src`
| Command | Result |
|---|---|
| `ruff format --check src tests` | 88 files already formatted |
| `ruff check src tests` | All checks passed |
| `mypy src` | no issues in 25 source files |
| `pytest -q` | 379 passed, 10 deselected |
| `pytest -q -m large` (real pilot, run alone) | 10 passed, 0 skipped, 52 s; includes SMOKE-TRN-002 (lamp example ACCEPTED) and TC-REF-004 (`third_party/omg-ports/flashlight_structure.pyoil` ACCEPTED, port was present so the check did not skip) |
| `mypy --strict examples/lamp_structure.pyoil` | clean (TC-LIB-017 / OC-2) |
| `trace_check.py` | no gap for slice 4 requirements or checks except WARN no `@pytest.mark.req` marker for REQ-SYN-012..016 (system-level requirements verified through node checks; same as the earlier SYN items). The 39 errors are older system-level TC ids that are in no test-spec table (REQ-BEH, DGN, REP, STR-001..010, ...); not slice 4. |
| `goal_check.py` | GL4 (G-MVP.CORPUS agreement pending, owner step, known) and GL11 warning; nothing new |
| `model_sync.py --check` | drift: one line (TC-SWR-018 'Then') differs, see F-5 |

Test requirements (a): TR-SL3-001/TR-SL3-002 style items extended by the slice 4 checks (`test-requirements.md` lines 127 and 149 list TC-LIB-013..TC-SWR-022, TC-WRT-006, TC-TRN-004). The large checks ran as demanded: pinned pilot 2026-09.1 via podman, verdict ACCEPTED, no overlapping pilot runs, the fast checks use stand-ins for the pilot (exact stage 1). TC-REF-004 ran on the real port (not skipped), as TR-SL4-002 requires.

## 3. Verification matrix
| Requirement | Code | Test (method: test) | Result |
|---|---|---|---|
| REQ-LIB-013 Attribute | `vocabulary.py` `Attribute` | TC-LIB-013 | pass |
| REQ-LIB-014 PortDef | `vocabulary.py` `PortDef` | TC-LIB-014 | pass |
| REQ-LIB-015 Conjugate[P] | `vocabulary.py` (`type Conjugate[P] = P`) | TC-LIB-015 | pass |
| REQ-LIB-016 connect | `vocabulary.py` `connect`, `Interface` | TC-LIB-016 | pass |
| REQ-LIB-017 type check of the forms | `examples/lamp_structure.pyoil` | TC-LIB-017; my own `mypy --strict` | pass |
| REQ-SYN-012/013 | as LIB-013/014 | via TC-LIB-013/014 | pass |
| REQ-SRD-014 attribute def | `reader/structure.py` `classify`, `check_attribute_body` | TC-SRD-014 | pass |
| REQ-SRD-015 port def features | `port_definition` | TC-SRD-015 | pass; duplicate feature names unchecked (F-2) |
| REQ-SRD-016 typed port | `annotated` (`port_defs`) | TC-SRD-016 | pass |
| REQ-SRD-017 conjugated port | `conjugated` | TC-SRD-017 | pass |
| REQ-SRD-018 nested parts | `members`, `nested_part` (recursive) | TC-SRD-018 | pass; depth limited only by Python's own 100 indent levels (clean syntax error, probe) |
| REQ-SRD-019 interface | `interface`, `interface_end` | TC-SRD-019 | pass |
| REQ-SRD-020 unknown end | `interface_end` | TC-SRD-020 | pass; my probes: unknown port, non-port, arity 1 and 3, keyword arg, three-level path, number, call expression all give an error naming the end |
| REQ-SRD-021 Conjugate of non-port | `conjugated` | TC-SRD-021 | pass |
| REQ-SRD-022 unsupported member | `unsupported_member` | TC-SRD-022 | pass |
| REQ-RDR-011 / IF-002 v2 | `model.py`, `contracts/IF-002` | TC-RDR-011, contract suite | pass |
| REQ-SWR-016 | `attribute_definition` | TC-SWR-017 | pass |
| REQ-SWR-017 | `declared_port_definition` | TC-SWR-018 (amended, A-10) | pass |
| REQ-SWR-018 | `member_lines` (PortUsage) | TC-SWR-019 | pass |
| REQ-SWR-019 | `member_lines` (NestedPart) | TC-SWR-020 | pass; ports declared in a nested part broken (F-1) |
| REQ-SWR-020 | `member_lines` (Interface) | TC-SWR-021 | pass |
| REQ-SWR-021 | `write_structure` block order | TC-SWR-022 | pass |
| REQ-WRT-006, REQ-STR-011..015 | writer plus translate | TC-WRT-006, TC-TRN-004 (golden `lamp_structure.sysml`), SMOKE-TRN-002 | pass (real pilot ACCEPTED) |
| REQ-REF-004 (structure half) | no code, `docs/deviations.md` | TC-REF-004 | pass (real pilot ACCEPTED); actions half is slice 5 |

## 4. Code against architecture and specification
- Architecture: no new SysML part was needed; the changes sit in the existing modules (`vocabulary` = LanguageLib, `reader/structure.py`, `writer/structure.py`, `model.py` = IF-002). No new import between modules (reader and writer import only `snakeoil.model` and `diagnostics`). IF-002 v2 in `contracts/IF-002-structure-model.md` matches `model.py` and only adds fields with defaults, so v1 models stay valid.
- Specification missing in code: none of REQ-SRD/SWR items are unimplemented. The design sheet promised a collision requirement "REQ-SWR-022" for names across nesting; it was never written, but REQ-SWR-015 ("two members of a part") covers nested members and the code does check them (probe c1/d2: `Con.A` vs `Con.a`, nested name vs interface name, duplicate nested class, duplicate interface name all give an error). The check for features of declared port definitions is required by REQ-SWR-015 but missing (F-2).
- Code with no specification (Phase 2 amendment, or remove): see F-6; the implementation log's "Unspecified behavior" table was not updated for slice 4.
- Security: the reader uses `ast` only; probes with `__import__("os").system(...)` as a connect argument and as a port default and a top-level `os.system` produced no execution (no file created) and clean errors. `ruff --select S`: only S101 (`assert` used for type narrowing, `reader/structure.py` 219 and 237, behind `_is_connect`/`len` guards, harmless under `-O` because the following code would fail a type check only) and the older S310/S603 in refcheck. bandit, vulture, semgrep, pip-audit, import-linter are not installed in `.venv`; not run (no dependency or lock-file change in the range: `git diff` of `pyproject.toml` and `requirements-dev.lock` is empty).
- Refactor/agent config: no `refactor:` commits and no `.claude` changes in the range.

## 5. Edge probes (throwaway files in a scratch folder outside the repository, run through `snakeoil translate`)
| Probe | Result |
|---|---|
| nested names equal across levels (`A` inside `A`) | accepted, written as `part a { part a {` (legal in SysML); `connect(A.A.p, ...)` is an error ("must be Part.port") |
| name collisions in one nesting level (`A`/`a`, `ab` twice, nested class `Ab` vs interface `ab`, port usage `lp` vs nested `Lp`) | error naming both, good (message `'C.ab' and 'C.ab'` for two interfaces is not telling, F-8) |
| deep nesting (5 levels with ports) | written correctly; 300 levels: Python's own "too many levels of indentation" as a `syntax` error, exit 1 |
| connect before its nested parts | error: both ends "no port of a nested part" (order rule is stricter than REQ-SRD-020 states, F-6) |
| connect arity 1, 3, keyword, tuple/other expression ends, `snakeoil.connect(...)` | error for all except two cases: `a, b = connect(...)` is dropped without a message, and `snakeoil.connect(..)` gives the misleading "member has no type annotation" (F-7) |
| connect of an end that is a non-port (`A.x` attribute) | error (covered by TC-SRD-020 form) |
| `connect(A.p, A.p)` (same port twice), two interfaces over the same ends | accepted; pilot ACCEPTED the second case (no spec statement, F-6) |
| nested class with bad bases (`class A(Base)`, `class B(Part, Base)`, no base) | error "must derive from Part only"; `class E(Part, metaclass=type)` accepted silently (keyword ignored, F-7) |
| a `@requirement` class nested in a part | two errors on the same line: the old "must be at the top level" and the new "nested class must derive from Part only" (F-7) |
| keyword names: nested part `In`, `Class`, interface `state` | quoted `'in'`, `'state'`; `class` written unquoted and the pilot ACCEPTED it (not in the keyword list) |
| duplicate port def / attribute def / part def names in the package | error naming both (once per pair) |
| duplicate or colliding features in a `PortDef` (`my_x` and `myX`, `a` twice with different direction) | **no error**; text has `out myX; out myX;` and the pilot warns "Duplicate of other owned member name" (F-2) |
| port def feature typed by another port def (`Port[Out, Pp]`) | "undefined type 'Pp'" (message misleading, acceptable) |
| `Conjugate` misuse: nested `Conjugate[Conjugate[P]]`, two arguments, bare `Conjugate`, undefined `Q`, `P \| None`, `Conjugate[float]`, `Conjugate[Room]` | each an error naming the type or member |
| non-port members in PortDef (`e: P2`, `def f`, nested class, bad direction, missing T) | an error each |
| nested part with declarative `Port[In, bool]` or `@port` signature port (probe a1) | exit 0 and text with `port r : CtxRPort;` / `port sig : CtxSigPort;`, but no such port def is written; the pilot REJECTS: "Couldn't resolve reference to Type 'CtxRPort'" (F-1) |
| reserved name (`start`) as a member of a nested part | no warning (F-3); top-level member warns |

## 6. Findings
Severity: Major = defect against a stated requirement or invalid output; Minor = gap, misleading message, no wrong output; Info.

**F-1 (Major, Phase 3 defect) Ports declared inside a nested part write a dangling port definition.**
Evidence: `class Ctx(Part): class A(Part): r: Port[In, bool]; @port def sig(self, x: int) -> int: ...` gives `port r : CtxRPort;` and `port sig : CtxSigPort;` inside `part a {`, but `write_structure` only emits generated port definitions for `part.members` of the top-level part (loop at the end of `writer/structure.py`); `member_lines` uses the outer part's name for the port def name. Pilot 2026-09.1: REJECTED ("Couldn't resolve reference to Type 'CtxRPort'", "A port must be typed by port definitions", scratch file `a1.sysml`). The reader accepts these members in nested parts without a hint, so the translator silently produces SysML the reference check rejects (REQ-WRT-006: "accepted by the pilot", REQ-SWR-008/009 for the ports). The Flashlight and lamp examples only use typed ports in nested parts, so no acceptance check shows it.
Proposed regression test (tests/unit, red first): translate a model with a nested part that has a declarative port and one with a `@port` signature port; assert that every `port x : T;` type in the text has a `port def T` in the text (and, large, ACCEPTED by the pilot). Fix options: emit the generated port definitions for nested members before the top-level part (name from the owning nested part), or make the reader report them as unsupported in a nested part (then record it as a deviation).

**F-2 (Major, Phase 3 defect against REQ-SWR-015) Feature collisions in a declared port definition are not reported.**
REQ-SWR-015 says: two features of a port definition with the same SysML name give an error naming both. `_Collisions.find()` checks only package names, members of a part and features of the signature ports of a part, not the features of `model.port_defs`. Evidence: `class Pp(PortDef): my_x: Port[Out, float]; myX: Port[Out, float]; a: Port[Out, float]; a: Port[In, float]` translates with exit 0 to a port def with duplicate features; the pilot reports warnings "Duplicate of other owned member name" and "Duplicate of inherited member name" for use sites (ACCEPTED with warnings for the file, but the model is wrong). No TC covers it.
Proposed regression test: writer unit test with a `PortDefinition` with two features `my_x` and `myX` (and one with `a` twice): an error naming `Pp.my_x` and `Pp.myX` and exit 1 for translate; also a reader-level check for the same Python name twice.

**F-3 (Minor, Phase 3, REQ-SWR-012) No reserved-name warning for members of nested parts.**
`write_structure` calls `check_name` for the members of the top-level part only. `class Con(Part): start: float; class Inner(Part): start: float` warns once (line 3), not for the nested `start`. Regression test: warning for the nested member at its line.

**F-4 (Minor, Phase 2: amendment) Requirement text names the wrong amendment.**
`nodes/N-2-reader/requirements.md` (REQ-RDR-011 rationale) says "IF-002 is extended by amendment A-10 (slice 4)", but A-10 in the log is the `state` quoting amendment; the IF-002 v2 change has no amendment record. Fix the reference or add the record.

**F-5 (Minor, process) Mirror out of date and A-10 not a commit of its own.**
`model_sync.py --check` shows `specification.sysml` still has the old TC-SWR-018 'Then' text. Regenerate with `model_sync.py --write` (the file is generated, not hand-edited). Also the protected change is inside the T-22 feature commit; for the audit trail a separate `test:` commit citing A-10 is cleaner. No regression test (mechanical check, run it in verify.sh).

**F-6 (Minor, Phase 2: specification gaps; behavior only in the code).** Add to requirements or remove:
- an interface end must name a nested part that comes before the `connect` line (a connect before its parts is an error; REQ-SRD-020 says only "not a port of a nested part of the same part class");
- only direct nested parts of the same part class can be ends (`A.A.p` is an error);
- a class counts as nested part only if `Part` is its sole base; other forms are errors; keyword arguments in the class header are ignored;
- a nested part's usage name is the class name in lower camel case, the first letter always lower-cased (`usage_name`);
- `connect(A.p, A.p)` and repeated interfaces over the same ports are accepted;
- `x = connect(...)` outside a part class is not a connect (not read);
- the slice 4 rows are missing in the log's "Unspecified behavior" table.
Proposed tests when specified: TC for a connect before the nested parts (error, naming the end), for `class E(Part, metaclass=type)`.

**F-7 (Minor, Phase 3) Silent or misleading reader results in rarely used forms.**
(a) `a, b = connect(...)` in a part is dropped without any message; (b) `snakeoil.connect(A.p, B.p)` gives "member has no type annotation" instead of a hint; (c) `class E(Part, metaclass=type)` is accepted as a plain nested part; (d) a `@requirement` class nested in a part gets two errors at the same line, the second one ("must derive from Part only") is misleading; (e) a default on a port-def feature (`a: Port[Out, float] = 1`) is ignored. Proposed tests: one unit test per case expecting one clear error (or a documented acceptance).

**F-8 (Info) Message quality.**
Two interfaces with the same name give "'C.ab' and 'C.ab' ... both become 'ab'"; the existing format `Part.member` cannot tell them apart; the line number is given but the message could say "interface twice". `Port[Out, SomePortDef]` says "undefined type" instead of "a port definition is no feature type". Also `S101` asserts in `reader/structure.py` (narrowing; replace by a guard if `-O` use is expected).

## 7. Other checks
- Fixed and open material: binding checks not applicable (no `binding.yaml` change; `binding_check.py` not run). Requirements remain `Draft`; status updates are for Phase 5.
- Deferred items: none opened or closed by slice 4.
- Documentation: `docs/deviations.md` lists D-1..D-5, matching the design sheet (D-1..D-3) plus D-4 (package name from the file name) and D-5 (connect form). The Flashlight port header says "D-1 D-2 D-3" only and omits D-4 and D-5 (trivial). `README.md` was not changed for the new forms; the handover and `deployment/current-state.md` are updated and say slice 4 is not yet verified.
- Quality evidence (M32): functional suitability by the 22 checks plus two pilot runs; reliability and security by the probes above (no code execution, no crashes: every probe ended with a message and exit 0 or 1, no traceback); maintainability: ruff C901 limit 10 and format clean, mypy strict clean; performance, compatibility, interaction: not now (no bound for this slice, same as slice 2).
- Usability (CLI): all bad inputs above end with a message naming the construct and line; the two silent cases are in F-7.
- Plausibility rating of slices 2 and 3: still owner-pending (handover), not part of this report.

## 8. Notes for the team (Phase 7 and owner)
- Flashlight structure passes the real pilot in both a look-alike and the real port; the port stays untracked in `third_party/` (EPL-2.0), so TC-REF-004 skips on any machine that has not run `refcheck fetch` and copied the port; stage 4 evidence depends on this machine.
- Whether nested parts that hold their own `Port[...]` declarations are wanted (F-1) is a decision for the owner: support or document as a deviation.
- Slice numbering 4/5/6 and the G-MVP.CORPUS agreement (GL4) are still open owner items.
