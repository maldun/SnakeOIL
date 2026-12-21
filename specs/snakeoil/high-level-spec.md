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
