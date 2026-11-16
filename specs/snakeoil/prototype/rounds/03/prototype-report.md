# Prototype report: risk spikes R-2 and R-3, round 03

Status: Prototype (throwaway spike code kept for reference, no product guarantees) · Location: `specs/snakeoil/prototype/rounds/03/` · Date: 2026-11-16
Scope: high-level spec risks R-2 (method form of `implies`) and R-3 (pilot implementation in podman) · Budget: one sitting

## Question
1. Does the OMG pilot implementation run headless in a podman container, and does it give usable verdicts?
2. Does the method form `a.implies(b)` type-check?

## Spike R-3: pilot implementation in podman (answered: yes)
- Release `2026-09.1` of the pilot implementation ships `jupyter-sysml-kernel-0.63.1.zip` (126 MB). It holds one self-contained jar plus the model libraries. **No Maven is needed to run it.** Maven is only needed to build from source.
- `Check.java` (this folder) calls `SysMLInteractive.createInstance()`, `loadLibrary(<sysml.library dir>)`, `process(text)` and prints `ACCEPTED` or `REJECTED` plus the issues. Compiled and run in `docker.io/library/eclipse-temurin:21-jdk` under rootless podman; the host has only a Java runtime (no `javac`), so the container is needed to compile.
- Results: OMG `Flashlight Example.sysml` **ACCEPTED**; a deliberately broken file **REJECTED** with precise messages; each run takes a few seconds after the image is pulled (first pull about 40 s).
- The hand-written SysML of rounds 01 and 02 was **REJECTED** at first. Real findings, now fixed in both files and ACCEPTED:
  1. Scalar types need `private import ScalarValues::*;` (`Integer`, `Real`, `Boolean`, `String`).
  2. A port must be typed by a `port def`; a part-typed member must be declared `part`, value types as `attribute def`.
  3. Guard variables used in transitions must be declared in the state def.
  4. The name `start` clashes with an inherited member of the state library (warning); the translator needs a check for reserved names.
  5. The signature-port form (`@port def status(setpoint) -> Celsius`) maps to a `port def` with `in` and `out` features (ASM-6 confirmed), `implies` and entry/exit actions are accepted (ASM-3, ASM-8 for SysML side confirmed).
- Not yet checked: `always(...)` has no plain SysML expression (carried as documentation or metadata); the 73 KB Vehicle model; start-up time as part of a test run.

## Spike R-2: method form of `implies` (answered)
`expr_spike.py` checked with `mypy --strict`:
- Function form `always(implies(too_hot, not t.heater.power_on))`: type-checks.
- Method on a plain comparison `too_hot.implies(...)`: **fails**: `"bool" has no attribute "implies"`, because `a > b` on floats is a plain `bool`.
- Method on an explicit wrapper `expr(a > b).implies(...)`: type-checks.
(The "missing return" messages come from the stub bodies in the spike, not from the forms.)

## Assumptions and choices (updates)
| ID | Assumption or choice | Alternatives | Evidence |
|---|---|---|---|
| ASM-3 | SysML snippets are syntactically valid | – | confirmed for the thermostat and Snake files with the pilot, 2026-11-16 |
| ASM-8 | Implication: `implies(a, b)` function is the base form; the method form needs an explicit wrapper `expr(...)`, a plain comparison has no method | typed proxies for attributes (not tried) | mypy spike, this round |
| ASM-10 | Owner 2026-11-16: wrapper is ok. Fallback if the valid-Python design gets too cumbersome: a SageMath-style preparser (source text rewritten before parsing); not used now, because it breaks IDE and style tools for the files that use it | operator overloading | decided by owner |
| ASM-11 | Entry and exit actions are methods decorated `@on_entry` and `@on_exit` (names confirmed by the owner 2026-11-16); the `__enter__`/`__exit__` form of round 01 is dropped. Owner decision 2026-11-16 | dunder methods | decided by owner |
| ASM-9 | Reference check uses the release jar in a container; no Maven needed for running | Build from source with Maven | spike R-3 |

## Carry-over (the developer decides)
| Item | Where | Decision: adopt / adapt / drop / stand-in | Reason |
|---|---|---|---|
| Check.java | `Check.java` | adopt | basis for the reference-check part (re-implemented test-first via a task) |
| Type-check spike | `expr_spike.py` | adapt | evidence for ASM-8; becomes a type-check test |

Decided by: Stefan Reiterer, 2026-11-16.

## Effect on the TLS and the high-level spec
R-3 and R-2 resolved. Maven is not needed for the check (DEP-6 reduced to Java 21 in the image; Maven only if we build the pilot from source). New requirement candidates for step 1b: `private import ScalarValues::*` in every output; reserved-name diagnostics; mapping of `int`/`float`/`bool`/`str` to `Integer`/`Real`/`Boolean`/`String`.
