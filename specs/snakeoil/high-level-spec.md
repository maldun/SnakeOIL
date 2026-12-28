# High-Level Specification: SnakeOIL

**Status:** Approved (2026-11-16, Stefan Reiterer)
**Top-level spec:** specs/snakeoil/top-level-spec.md   **Owner:** Stefan Reiterer   **Date:** 2026-11-16

## 1. Big parts and technology
SnakeOIL is a translator from a Python-like model language (`.pyoil` files) to SysML v2 textual notation. Models import a small **language library** (classes, decorators and helper functions such as `Part`, `Port`, `Requirement`, `StateMachine`, `implies`, `always`), so ordinary Python tools see valid Python. The **translator** reads a model file with the standard library's syntax tree (it never executes the model), builds an internal model, and writes SysML v2 text. **Diagnostics** report problems with file, line and name. A separate **reference check** step runs the OMG pilot implementation on the output and on fetched OMG examples. Everything runs in a **development container** (Python 3.12, Java 21, Maven) so the toolchain is reproducible; a plain virtual environment works for the translator alone. Refined view: `architecture.sysml`.

| Part (node) | Purpose | Technology | New / existing | Decided in |
|---|---|---|---|---|
| language-lib | Classes, decorators and helpers a model imports; makes models valid, type-checkable Python | Python 3.12 library, type hints throughout | new | DR-1 |
| reader | Reads a model file into an internal model without executing it (checks types, conventions); has a preparse step, identity by default (DR-6) | Python standard library `ast` | new | DR-2 |
| writer | Writes the internal model as SysML v2 textual notation, deterministic | Python, plain text output | new | DR-1 |
| diagnostics | Messages with file, line and name; warnings for unverified prose | Python | new | DR-1 |
| reference-check | Fetches OMG examples (download script), runs the pilot implementation on outputs, reports acceptance | Shell/Python wrapper around the Java-based pilot implementation | new | DR-3 |
| dev-environment | Reproducible toolchain: Python 3.12 with test, style and type tools; Java 21 and Maven | Podman container image plus a virtual environment recipe | new | DR-4 |

### Key decisions and alternatives
| Decision | Alternatives considered | Rationale | Record |
|---|---|---|---|
| DR-1: Implement in Python 3.12 | Newer Python; 3.10 | Owner: pytest often lags the newest Python; 3.12 is installed and current enough | this file |
| DR-2: Read models with the standard library `ast` | LibCST | No dependency, exact line numbers; comments are lost, so the later reverse direction (FR-8) needs extra work: accepted | this file |
| DR-3: Check against the pilot implementation as a separate step; Java 21 and Maven are installed in the container | Own grammar check; pilot required on every translate; Maven on the host | Owner: add Java and Maven and check against the pilot. The container avoids changing the host; the translator itself keeps no Java dependency | this file |
| DR-4: Development container with podman, plus a virtual-environment recipe | Host-only environment | Owner: venv, or go further with a container. Podman 5.7 is installed rootless | this file |
| DR-6: Constraints use plain Python plus `implies(a, b)` and an explicit `expr(...)` wrapper for the method form; the reader keeps a replaceable **preparse step** (source text to source text, identity by default) as the escape hatch if the valid-Python design becomes too cumbersome, in the manner of the SageMath preparser | Operator overloading for logic; a preparser from the start | Owner decision 2026-11-16: wrapper is ok. A preparser would give non-Python syntax (e.g. `a --> b`; owner: `=>` is too ambiguous, a new symbol that Python does not use is allowed once a preparser is in use) but breaks IDE highlighting and style checks (FR-1) for those files, so it stays unused until a real need shows | this file |
| DR-5: Models are translated by reading the syntax tree, never executed | Import and run the model | Safe for untrusted models (NFR-7, security), same result everywhere (NFR-2) | this file |

## 2. Dependencies
| ID | Kind | What | Pin / version | Why we need it | If it fails or changes | Used by |
|---|---|---|---|---|---|---|
| DEP-1 | tool | Python | 3.12 (host has 3.12.15) | Implementation language, owner decision | Move the floor up: low effort | HR-001 |
| DEP-2 | library | pytest | version fixed in the lock file at setup (task T-01) | Tests | Another runner: low effort | HR-004 |
| DEP-3 | tool | ruff (style, PEP 8) | version fixed in the lock file at setup | FR-1 style checks | Another linter: low effort | HR-004 |
| DEP-4 | tool | mypy (type check) | version fixed in the lock file at setup | Type hints must pass a checker (ASM-7) | Another checker: low effort | HR-001, HR-004 |
| DEP-5 | tool | OMG SysML v2 pilot implementation (Java, Maven) | release tag fixed at setup (T-01) | Reference tooling that accepts or rejects SysML v2 text (FR-10, NFR-5) | Pin a different release; no replacement exists | HR-002 |
| DEP-6 | tool | Java 21 JDK (compiler for the checker) | Java 21 (container image `eclipse-temurin:21-jdk`; host has only a runtime) | Run the pilot's jar and compile the small checker; Maven is only needed to build the pilot from source (round 03) | Another JDK 21: low effort | HR-002 |
| DEP-7 | data | OMG example models (SysML-v2-Release repository, EPL-2.0) | release tag fixed at setup | Test corpus for FR-10; fetched, never committed | Pin a tag; license obliges the fetch script | HR-002 |
| DEP-8 | tool | podman | 5.7.1 (host) | Development container | Docker is also installed; the recipe is a plain Containerfile | HR-004 |
| DEP-9 | licence | MPL-2.0 for our code; EPL-2.0 for fetched examples | n/a (license text in LICENSE) | Owner decision (2026-12-15, before: LGPL-3.0-or-later) | Relicensing needs consent of all contributors (sole owner today) | HR-003 |

## 3. High-level requirements

### HR-001 – Implementation language and translation method
- Kind: technology
- Parent: FR-1, FR-2
- Text: The translator shall be implemented in Python 3.12 and shall read model files through the standard library syntax tree without executing them.
- Rationale: Owner decisions DR-1, DR-2, DR-5; no execution of model code keeps translation safe and deterministic.
- Depends on: DEP-1, DEP-4
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### HR-002 – Reference check against the pilot implementation
- Kind: dependency
- Parent: FR-10, NFR-5
- Text: The reference-check part shall run the OMG pilot implementation on translated models and on the fetched OMG examples and report acceptance per file.
- Rationale: The pilot implementation is the only independent judge of syntax correctness (FR-10); the owner asked for Java and Maven to be set up for it.
- Depends on: DEP-5, DEP-6, DEP-7
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### HR-003 – Public license
- Kind: constraint
- Parent: FR-1
- Text: All source files of the product shall carry the identifier MPL-2.0; fetched third-party examples shall not be stored in the repository.
- Rationale: Owner decision (changed to MPL-2.0 on 2026-12-15, see relicense-mpl2.md); EPL-2.0 of the examples (see research.md).
- Depends on: DEP-9
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### HR-004 – Reproducible development environment
- Kind: technology
- Parent: NFR-2, NFR-7
- Text: The project shall provide a container recipe and a virtual-environment recipe that install the pinned tools and run the test, style and type checks with one command each.
- Rationale: Owner request; translation results must be identical on different machines (NFR-2), and the environment works offline once built (NFR-7).
- Depends on: DEP-2, DEP-3, DEP-4, DEP-6, DEP-8
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-20

### HR-005 – Forms for equal and related values
- Kind: design
- Parent: FR-1, FR-3
- Text: The language shall state equal and related values with `bind(a, b)`, with a value at an attribute declaration, and with `assert_constraint(formula)`.
- Rationale: Decided by maldun (2026-12-24, 2026-12-25). `bind` takes two values or two ports. One formula per `assert_constraint`, written as a lambda or in the longer form of G-BEHAVIOR.DEMAND; it is planned after DEMAND is merged (maldun, 2026-12-25). An own port that is handed on to nothing is not reported (maldun, 2026-12-25).
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-25

### HR-006 – How an end is named
- Kind: rule
- Parent: FR-3
- Text: The translator shall accept as an end a member of a part (`motor.speed`), an own port by its name, or the class (`Motor.speed`) if exactly one member has that class.
- Rationale: Question 1 of G-CONNECT (2026-12-25). The same rule for `bind` and for `connect` to a port of a reused part.
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-25

### HR-007 – A member named in a connection has a value
- Kind: rule
- Parent: FR-1
- Text: The core shall require a value of its own class for every member or own port that a connecting form names by its member name.
- Rationale: Decided by maldun (2026-12-25, question 10 of G-CONNECT): `motor: Motor = Motor()`, likewise `reader: Conjugate[SnakeOILPort] = SnakeOILPort()`. Without it ruff, pyright and ty report the name as undefined (tried 2026-12-25; with it ruff, mypy --strict, pyright and ty report nothing). Run as ordinary Python, the language library must also give the object the named attribute. The class form needs no value. The overlay is to add a missing value by itself; that belongs to G-OVERLAY.
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-25

### HR-008 – Faults in connections stop the run
- Kind: rule
- Parent: FR-13, NFR-3
- Text: The translator shall stop, naming file, line and name, for an end that does not exist, ends whose types do not fit, an ambiguous class, a port handed on to the opposite direction, and a missing value.
- Rationale: Question 3 of G-CONNECT and OC-4 of G-CONNECT.VALUE. The pilot accepts several of these (tried 2026-12-24 and 2026-12-25), so the translator checks them.
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-25

### HR-009 – Measure: the result of the connecting forms
- Kind: measure
- Parent: FR-2, FR-3
- Text: Each connecting form of an example model shall appear in the result as the expected SysML v2 statement, accepted by the reference tooling.
- Rationale: Golden files say what the meaning is; the pilot says that it is valid SysML.
- Method: One example model per form (variant 1, variant 2, `bind` between ports, `connect` to a port of a reused part; variant 3 after DEMAND); translate, compare with the golden file, run the pilot.
- Metric: Every model equal to its golden file; pilot reports 0 errors and 0 warnings.
- Reference: Pinned pilot release 2026-09.1; examples in the repository.
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-25

### HR-010 – Measure: faults in connections
- Kind: measure
- Parent: FR-13, NFR-3
- Text: Each fault of HR-008 shall stop the run with a message that names its place.
- Rationale: One faulty model per fault makes the list checkable.
- Method: One faulty model per fault of HR-008, translated by the command.
- Metric: All of them: exit code not 0, the message names file, line and name, 0 output files.
- Reference: Python 3.12; fixtures in the tests.
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-25

### HR-011 – Measure: ordinary tools
- Kind: measure
- Parent: FR-1, FR-24
- Text: The example models with the connecting forms shall pass the ordinary tools and run as ordinary programs.
- Rationale: OC-5 of G-CONNECT.VALUE, without an exception (question 10).
- Method: The models of HR-009, each run by Python and checked by ruff, mypy --strict, pyright and ty.
- Metric: 0 findings of the four checkers and no exception when run.
- Reference: Versions of `requirements-dev.lock`; the project's `ruff.toml`.
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-25

### HR-012 – Measure: statements of the public examples
- Kind: measure
- Parent: FR-10
- Text: The chosen statements of two OMG examples, written in the language, shall state the same as the originals.
- Rationale: An excerpt is enough (maldun, 2026-12-25); the whole files need forms outside this goal.
- Method: The asserted relation and the declared value of `Derivation Constraints`, and the `bind` and `connect` lines of `2a-Parts Interconnection`, written in the language and compared with the originals statement by statement.
- Metric: 0 differences in the chosen statements.
- Reference: `third_party/omg-examples`, release 2026-09.1, fetched, not committed.
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-25

### HR-013 – Form of an import between model files
- Kind: design
- Parent: FR-14
- Text: The language shall take definitions of another model file with `from <module> import <name>`, where the module is the file name without its ending.
- Rationale: Python's own form (tried in round 04). Part classes, attribute definitions, port definitions and unit types can be imported; other kinds are refused until a later goal (R-15). `import *`, `as`, dotted and relative imports are wanted and come with later goals (maldun, 2026-12-27); until then they are an error that says so (OQ-7, OQ-17). Names through a module belong to G-OVERLAY.PLAIN.
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-27

### HR-014 – One result per file, with visible origin
- Kind: design
- Parent: FR-14
- Text: The translator shall write one SysML v2 package per model file and shall name an imported definition by a private import from the package of its file.
- Rationale: The origin stays visible and nothing is copied. With `-o` the results of the imported files go beside the named one (agreed by maldun, 2026-12-22).
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-27

### HR-015 – Where imported files are found
- Kind: rule
- Parent: FR-17
- Text: The translator shall look for an imported model file only in the folder of the translated file.
- Rationale: Search folders come with G-IMPORT.PACKAGES.
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-27

### HR-016 – Faults of imports stop the run
- Kind: rule
- Parent: FR-19
- Text: The translator shall stop, naming file, line, reason and the chain of importing files, for a missing file, a missing name, a cycle, and a file name that is no module name.
- Rationale: The messages of round 04 were read one by one by maldun. An import of a module of Python itself (`import os`) stays a warning (REQ-SRD-093, TC-SYN-002) until G-OVERLAY.PLAIN (maldun, 2026-12-27).
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-27

### HR-017 – A name means what its own file means
- Kind: rule
- Parent: FR-14
- Text: The translator shall look up every definition together with the file it comes from.
- Rationale: FB-01: `redefines` still compares bare names, so with two classes of the same name a wrong model is accepted and a valid one refused.
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-27

### HR-018 – Reference check of files that belong together
- Kind: dependency
- Parent: FR-14
- Text: The reference-check part shall check files that import each other in one session of the pilot implementation, every file after those it imports.
- Rationale: R-14: the pilot rejects the car alone and accepts both in this order (round 04).
- Depends on: DEP-5, DEP-6
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-27

### HR-019 – Measure: the pair of files
- Kind: measure
- Parent: FR-14
- Text: The engine and car example, and an example with definitions of the same name in two files, shall give the expected results.
- Rationale: Golden files say what the meaning is; the pilot says that it is valid SysML.
- Method: Translate each example, compare every result with its golden file, check the results together with the pilot.
- Metric: Every result equal to its golden file; the pilot reports 0 errors.
- Reference: Pinned pilot release 2026-09.1; examples in the repository.
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-27

### HR-020 – Measure: faults of imports
- Kind: measure
- Parent: FR-17, FR-19
- Text: Each fault of HR-016, and an engine that lies in another folder, shall stop the run with a message that names its place.
- Rationale: One faulty set per fault makes the list checkable.
- Method: One faulty set of files per fault, also one step further down the chain, translated by the command. The file in the other folder is no valid Python, so reading it would show.
- Metric: All of them: exit code not 0; the message names file, line, reason and chain; 0 output files.
- Reference: Python 3.12; fixtures in the tests.
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-27

### HR-021 – Measure: same results everywhere
- Kind: measure
- Parent: NFR-8
- Text: The results of the example pair shall not depend on the folder or the machine.
- Rationale: Two folders are cheap to check always. A second machine was not tried in round 04.
- Method: Translate copies of the pair in two folders with different names, and once in the development container; compare the files.
- Metric: 0 bytes differ.
- Reference: Host and development container, Python 3.12.
- Status: Approved
- History: Approved in batch in Emacs on 2026-12-27

### HR-022 – Forms for passing on and linking values and ports
- Kind: design
- Parent: FR-1, FR-3
- Text: The language shall state a flow with `flow(a, b)`, a link with `connect(a, b)`, a link or interface of a kind defined in the model with a class derived from `Connection` or `Interface` and a call with one keyword per end, and an interface between ports with `a >> b`.
- Rationale: Variants 4 to 9 of `ideas/attribute_connections_sketch.pyoil`. The arrow only where both ends have a direction (maldun, 2026-12-24); between values `flow` is the form (question 7, maldun, 2026-12-28). A definition has exactly two ends (maldun, 2026-12-28). Ends are named as in HR-006 and have values as in HR-007.
- Status: Approved
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK; Approved in batch in Emacs on 2026-12-29

### HR-023 – A directed attribute is a plain value for the checkers
- Kind: rule
- Parent: FR-1, FR-24
- Text: The language library shall make `Param[In, T]` and `Param[Out, T]` the type T for type checkers, so that every formula may use a directed attribute.
- Rationale: Question 7 of G-CONNECT, decided by maldun on 2026-12-28 after a try with ruff, mypy --strict, pyright, ty and Python: with `Param` as a class of its own the arrow works, but a method with `self` and a typed requirement function that compare a directed attribute fail in all three type checkers; as a plain value every formula passes and the arrow between values fails, so it is not offered.
- Status: Approved
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK; Approved in batch in Emacs on 2026-12-29

### HR-024 – Directions of flows and arrows
- Kind: rule
- Parent: FR-3, FR-13
- Text: The translator shall take the direction of a flow from the declarations of its ends and the direction of an arrow from the port definitions, and warn where a flow end has no direction.
- Rationale: Questions 4 and 6 of G-CONNECT; a flow with only one directed end warns too (maldun, 2026-12-28). A port sends when all its directed features go out of it, after conjugation.
- Status: Approved
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK; Approved in batch in Emacs on 2026-12-29

### HR-025 – Faults of flows and links stop the run
- Kind: rule
- Parent: FR-13, NFR-3
- Text: The translator shall stop, naming file, line and name, for a flow or arrow against the directions, an arrow at a port that both sends and receives, an end that does not exist, an end of a kind left out, unknown or given twice, and types that do not fit.
- Rationale: OC-4 of G-CONNECT.LINK. The pilot accepts reversed flows, reversed interfaces and out to out without a warning (tried 2026-12-24), so the translator checks.
- Status: Approved
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK; Approved in batch in Emacs on 2026-12-29

### HR-026 – Measure: the result of flows and links
- Kind: measure
- Parent: FR-2, FR-3
- Text: Each form of variants 4 to 9 in an example model shall appear in the result as the expected SysML v2 statement, accepted by the reference tooling.
- Rationale: As HR-009 for VALUE.
- Method: One example model per variant; translate, compare the statements with the SysML of the sketch (`#|` lines), run the pilot.
- Metric: Every statement as expected; the pilot reports 0 errors and 0 warnings for variants 4 and 6 to 9, and only its own warnings, if any, for variant 5.
- Reference: Pinned pilot release 2026-09.1; examples in the repository.
- Detail in: TC-CON-041, 043 to 048, 053
- Status: Approved
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK; Approved in batch in Emacs on 2026-12-29

### HR-027 – Measure: faults of flows and links
- Kind: measure
- Parent: FR-13, NFR-3
- Text: Each fault of HR-025 shall stop the run with a message that names its place.
- Rationale: As HR-010 for VALUE.
- Method: One faulty model per fault of HR-025, translated by the command.
- Metric: All of them: exit code not 0, the message names file, line and name, 0 output files.
- Reference: Python 3.12; fixtures in the tests.
- Detail in: TC-CON-055 to 069
- Status: Approved
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK; Approved in batch in Emacs on 2026-12-29

### HR-028 – Measure: ordinary tools for flows and links
- Kind: measure
- Parent: FR-1, FR-24
- Text: The example models of variants 4 to 9, and a model whose formulas use a directed attribute, shall pass the ordinary tools and run as ordinary programs.
- Rationale: OC-5 of G-CONNECT.LINK, without an exception (question 10, as decided for VALUE).
- Method: The models of HR-026 and the model of TC-CON-042, each run by Python and checked by ruff, mypy --strict, pyright and ty.
- Metric: 0 findings of the four checkers and no exception when run.
- Reference: Versions of `requirements-dev.lock`; the project's `ruff.toml`.
- Detail in: TC-CON-050, 051
- Status: Approved
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK; Approved in batch in Emacs on 2026-12-29

### HR-029 – Measure: the arrow in the Flashlight example
- Kind: measure
- Parent: FR-10
- Text: The interface of the OMG Flashlight example, written with the arrow, shall state the same as the original.
- Rationale: `ideas/connect-omg-examples.md`: the only public example for these forms is the one for variant 8; none was found for variants 4 to 7, and none was looked for variant 9.
- Method: `userToFlashlight` of `examples/Flashlight Example`, written with `>>` in the port of the structure half (`third_party/omg-ports`), translated and compared with the `connect` form and with the original.
- Metric: The same text as the `connect` form; the ends in the order of the original.
- Reference: `third_party/omg-examples`, release 2026-09.1, fetched, not committed.
- Detail in: TC-CON-054
- Status: Approved
- History: draft of 2026-12-28, Plan of G-CONNECT.LINK; Approved in batch in Emacs on 2026-12-29

No hard performance bound: owner decision 2026-11-16. Translation time is detailed in the node requirements of the reader and writer.

## 4. Split proposal

### Nodes (decomposition)
| Proposed node | Why it is its own unit | Interfaces (IF) | Early check |
|---|---|---|---|
| language-lib | Defines the syntax mapping that everything else reads; frozen between the subgoals | IF-1 (names and conventions a model may use) | Sketch files parse and type-check |
| reader | Biggest risk (FR-1, FR-4); testable alone with sample models | IF-2 (internal model) | Reads the thermostat example into the expected structure |
| writer | Pure function of the internal model; deterministic | IF-2 (internal model), IF-3 (SysML text) | Golden-file comparison on hand-written expected output |
| diagnostics | Shared by reader and writer | IF-4 (problem record) | Fixed set of bad models gives the expected messages |
| reference-check | Needs Java and the pilot; independent of translator code | IF-3 (SysML text in), IF-5 (accept/reject report) | Pilot accepts a hand-written file |
| dev-environment | Prerequisite of every other check | none | Image builds, one command per check |

### Goals and subgoals
| Proposed goal / subgoal | Outcome it delivers | Top-level items | Why this cut | How it is checked |
|---|---|---|---|---|
| G-MVP.CORE | Flashlight plus six further OMG examples translate and are accepted | FR-1, FR-2, FR-3, FR-4, FR-10, FR-13, NFR-2..5, NFR-7 | Checks the syntax mapping against official examples first | Pilot implementation |
| G-MVP.SNAKE | Snake model translates (states, guards) | FR-3, FR-4, FR-5, FR-11, FR-13, NFR-3 | Behavior is the separate risk | Pilot implementation |
(agreed in goals/G-MVP/goal.md)

## 5. Integration with the existing system
Greenfield; nothing to integrate. The repository holds `COPYING` (GPL v3 text), `COPYING.LESSER`, the concept and the specs. Environment facts (Python 3.12.15, Java 21.0.10 present, Maven absent, podman 5.7.1 rootless) were read on the owner's machine on 2026-11-16 and become assumptions in `requirements.md`.

## 6. Risks and open questions
| Risk / question | Impact | Mitigation / owner |
|---|---|---|
| R-1: Syntax mapping of constraints and behavior may not stay valid Python | High | Spikes in step 1b; prototype rounds 01 and 02 |
| R-2: Method form `a.implies(b)` needs typed expression objects (ASM-8) | Medium | RESOLVED 2026-11-16 (round 03): function form type-checks; method form only on an explicit wrapper `expr(...)` |
| R-3: Pilot implementation may be hard to build or run headless in the container | Medium | RESOLVED 2026-11-16 (round 03): runs headless in rootless podman from the release jar; Flashlight accepted, broken file rejected |
| OQ-7: Which pilot release tag to pin? | Low | Spike used 2026-09.1 (kernel 0.63.1); pin in T-01 |
| OQ-8: Port signature form and entry/exit effects in SysML (ASM-6) | Medium | Same spike as R-4 |
| OQ-9: Which Python constructs a constraint body may use (comparisons, and/or/not, implies, all/any, whitelist of calls) | Medium: REQ-SYN-004, REQ-RQT-002 | Decide in the requirement-reader node (N-2.2) requirements; owner |
| OQ-10: Entry/exit decorator names and body handling | Medium: REQ-BEH-003 | RESOLVED 2026-11-16: `@on_entry`/`@on_exit`; action name only, body as comment |
