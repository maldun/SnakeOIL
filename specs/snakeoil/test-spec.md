# Test specification: SnakeOIL slice 1 (N-5 reference-check, N-6 dev-environment)

**Status:** Draft   Slice 1 of G-MVP.CORE. Later slices extend this file.

## Test cases
| Test ID | Verifies | Level | Setup / inputs | Expected result | Limit / tolerance |
|---|---|---|---|---|---|
| TC-ENV-001 | REQ-ENV-001 | unit | Containerfile text | names a Python 3.12 install and a JDK 21 base | exact strings (stage 0) |
| TC-ENV-002 | REQ-ENV-002 | unit | requirements-dev.lock and Containerfile | every line is name==version; pytest, ruff, mypy present; Containerfile installs from the lock | exact (stage 0) |
| TC-ENV-003 | REQ-ENV-003 | component | `./dev --dry-run test` with a fake `podman` first on PATH | printed command mounts the project folder at /work | exact (stage 1) |
| TC-ENV-004 | REQ-ENV-004 | component | `./dev --dry-run venv` | printed commands create a Python 3.12 venv and install from the lock | exact (stage 1) |
| TC-ENV-005 | REQ-ENV-005 | component | local mode with fake `pytest` (exit 0, then exit 1) | exit code follows the tool | 0 only if clean (stage 1) |
| TC-ENV-006 | REQ-ENV-006 | component | local mode with fake `ruff` (exit 0, then exit 1) | exit code follows the tool | 0 only if clean (stage 1) |
| TC-ENV-007 | REQ-ENV-007 | component | local mode with fake `mypy` (exit 0, then exit 1) | exit code follows the tool | 0 only if clean (stage 1) |
| TC-ENV-008 | REQ-ENV-008 | component | container mode with neither podman nor docker on PATH | message and non-zero exit | message contains 'no container engine' (stage 1) |
| TC-ENV-009 | REQ-ENV-009 | unit | requirements-dev.lock and Containerfile | every package has hashes, pip is told to require them; a lock entry without a hash or with a malformed one is reported | exact (stage 0) |
| TC-ENV-010 | REQ-ENV-010 | unit | Containerfile | one FROM line with `@sha256:` and 64 hex digits; a line with a tag only is not accepted | exact (stage 0) |
| TC-CHK-001 | REQ-CHK-001 | component | fake pilot runner; file `a.sysml` | runner called once with that file | exact (stage 1) |
| TC-CHK-002 | REQ-CHK-002 | component | recorded real transcripts: clean, with warning only, with errors | verdicts accepted, accepted, rejected | exact (stage 1) |
| TC-CHK-003 | REQ-CHK-003 | component | transcript `rejected_broken` | each message listed with severity, line and column | all 5 messages (stage 1) |
| TC-CHK-004 | REQ-CHK-004 | component | three runs: accepted, rejected, runner raises PilotUnavailable | exit codes 0, 1, 2 | exact (stage 1) |
| TC-CHK-005 | REQ-CHK-005 | component | path `nope.sysml` that does not exist | message with path, exit 2, runner not called | exact (stage 1) |
| TC-CHK-006 | REQ-CHK-006 | component | fake downloader returning a small archive | examples land under third_party/omg-examples | exact path (stage 1) |
| TC-CHK-007 | REQ-CHK-007 | component | pin files with tag A, then tag B | download URL contains exactly the pinned tag | exact (stage 1) |
| TC-CHK-008 | REQ-CHK-008 | component | fake downloader that fails; folder with an existing example | message, files unchanged, exit 2 | byte-identical (stage 1) |
| TC-CHK-009 | REQ-CHK-009 | component | list file with three paths; fake runner: accepted, rejected, accepted | one verdict per file | exact (stage 1) |
| TC-CHK-010 | REQ-CHK-010 | component | same as TC-CHK-009 | last line reports the counts | exact (stage 1) |
| TC-CHK-011 | REQ-CHK-011 | component | pin file with `pilot_tag` T1 | runner receives tag T1 | exact (stage 1) |
| TC-CHK-013 | REQ-CHK-013 | component | pin file with `kernel_sha256`, a downloader that serves the right or another zip | the other zip: PilotUnavailable naming both hashes and nothing unpacked; the right one unpacked; the committed pin file has a SHA-256 | exact (stage 1) |
| TC-CHK-014 | REQ-CHK-014 | component | pin file with `examples_sha256`, a downloader that serves the tar compressed two ways, and another tar | both compressions are unpacked; the other tar: exit 2, both hashes named, `third_party/omg-examples` absent; the committed pin file has a SHA-256 | exact (stage 1) |
| TC-CHK-015 | REQ-CHK-015 | component | a recording engine, a project with a pilot that is not compiled | the compile step and the check each have `--network none`, `--cap-drop all`, `--security-opt no-new-privileges`, `--read-only`, `--tmpfs /tmp` before the image name; the pilot folder is writable in the compile step only; a command without an option and a check with a writable pilot are reported | exact (stage 1) |
| TC-CHK-016 | REQ-CHK-015 | large | the real engine and the image `snakeoil-dev` | from inside a container started by the runner no connection to `1.1.1.1:53` opens, `/` cannot be written and `/tmp` can | exact (stage 3) |
| TC-CHK-017 | REQ-CHK-017 | unit | 1 | texts with names as written | the names are converted; `_SnakeGame`, `Lamp` as a usage and its references give the style of the originals; types, comments and strings are kept | exact (stage 1) |
| SMOKE-ENV-001 | REQ-ENV-001 | smoke | real engine on the owner's machine | image builds; python3.12 and javac 21 inside | exit 0 (stage 3) |
| SMOKE-CHK-001 | REQ-CHK-001 | smoke | real pilot, pinned release, Flashlight example fetched | ACCEPTED | verdict (stage 3) |
| SMOKE-CHK-002 | REQ-CHK-002 | smoke | real pilot, deliberately broken file | REJECTED with a line and column | verdict (stage 3) |
| SMOKE-CHK-003 | REQ-CHK-001 | smoke | real pilot, broken file directly in /tmp | REJECTED, not a pilot failure | verdict (stage 3) |

| TC-LIB-001 | REQ-LIB-001 | unit | import and subclass | Part is a class a model derives from | exact (stage 1) |
| TC-LIB-002 | REQ-LIB-002 | unit | annotations attribute[int], [float], [str] | annotations evaluate | exact (stage 1) |
| TC-LIB-003 | REQ-LIB-003 | unit | annotation Port[In, bool] | annotation evaluates | exact (stage 1) |
| TC-LIB-004 | REQ-LIB-004 | unit | names In and Out | two different markers | exact (stage 1) |
| TC-LIB-005 | REQ-LIB-005 | unit | decorated function | function stays callable and is marked | exact (stage 1) |
| TC-LIB-006 | REQ-LIB-006 | unit | imports of the library modules | only standard library | exact (stage 1) |
| TC-LIB-007 | REQ-LIB-007 | component | strict type check of the vocabulary module | no findings | exact (stage 1) |
| TC-LIB-008 | REQ-LIB-008 | component | strict type check of the example model | no findings | exact (stage 1) |
| TC-DIA-001 | REQ-DIA-001 | unit | one problem record | six fields readable | exact (stage 1) |
| TC-DIA-002 | REQ-DIA-002 | unit | kinds error, warning, info | only two accepted | exact (stage 1) |
| TC-DIA-003 | REQ-DIA-003 | unit | format of one problem | exact line | exact (stage 1) |
| TC-DIA-004 | REQ-DIA-004 | unit | three problems | order kept | exact (stage 1) |
| TC-DIA-005 | REQ-DIA-005 | unit | warnings only, then an error | flag follows | exact (stage 1) |
| TC-DIA-006 | REQ-DIA-006 | unit | names start and speed | warning for start only | exact (stage 1) |
| TC-DIA-007 | REQ-DIA-007 | unit | reserved-name list | contains start and self | exact (stage 1) |
| TC-RDR-001 | REQ-RDR-001 | component | model that writes a marker file at top level | marker not written, model read | exact (stage 1) |
| TC-RDR-002 | REQ-RDR-002 | component | the example model | parts and unit type read | exact (stage 1) |
| TC-RDR-003 | REQ-RDR-003 | component | file with a syntax error | error at the position | exact (stage 1) |
| TC-RDR-004 | REQ-RDR-004 | component | member without annotation | error naming it | exact (stage 1) |
| TC-RDR-005 | REQ-RDR-005 | component | annotation with an unknown type | error naming the type | exact (stage 1) |
| TC-RDR-006 | REQ-RDR-006 | component | if statement in a Part body | unsupported error | exact (stage 1) |
| TC-SRD-001 | REQ-SRD-001 | unit | source with a top-level call | call is not run | exact (stage 1) |
| TC-SRD-002 | REQ-SRD-002 | unit | class Heater(Part) at line 6 | part definition with name and line | exact (stage 1) |
| TC-SRD-003 | REQ-SRD-003 | unit | attributes with and without defaults | type and default | exact (stage 1) |
| TC-SRD-004 | REQ-SRD-004 | unit | member typed by a part class | part usage | exact (stage 1) |
| TC-SRD-005 | REQ-SRD-005 | unit | Port[In, bool] and Port[Out, Celsius] | two ports | exact (stage 1) |
| TC-SRD-006 | REQ-SRD-006 | unit | @port function with two inputs and a return | inputs and output | exact (stage 1) |
| TC-SRD-007 | REQ-SRD-007 | unit | class Celsius(float) | unit type | exact (stage 1) |
| TC-SRD-008 | REQ-SRD-008 | unit | parts and members out of alphabetical order | source order kept | exact (stage 1) |
| TC-SRD-009 | REQ-SRD-009 | unit | missing colon at line 4 column 18 | position of the first error | exact (stage 1) |
| TC-SRD-010 | REQ-SRD-010 | unit | `x = 5` in a Part class at line 5 | error naming member and line | exact (stage 1) |
| TC-SRD-011 | REQ-SRD-011 | unit | attribute[Foo] with Foo undefined | error naming the type | exact (stage 1) |
| TC-SRD-012 | REQ-SRD-012 | unit | if statement; pass; docstring | unsupported only for the if | exact (stage 1) |
| TC-WRT-001 | REQ-WRT-001 | component | structure model of the example | SysML text for it | exact (stage 1) |
| TC-WRT-002 | REQ-WRT-002 | component | same model written twice | identical text | exact (stage 1) |
| TC-SWR-001 | REQ-SWR-001 | unit | module thermostat_structure | package ThermostatStructure | exact (stage 1) |
| TC-SWR-002 | REQ-SWR-002 | unit | any model | import is the first line in the package | exact (stage 1) |
| TC-SWR-003 | REQ-SWR-003 | unit | attributes of type int, float, bool, str | four SysML types | exact (stage 1) |
| TC-SWR-004 | REQ-SWR-004 | unit | one part Heater | part def Heater | exact (stage 1) |
| TC-SWR-005 | REQ-SWR-005 | unit | part usage sensor of type Sensor | part usage line | exact (stage 1) |
| TC-SWR-006 | REQ-SWR-006 | unit | attributes with defaults of each kind | literal rules | exact (stage 1) |
| TC-SWR-007 | REQ-SWR-007 | unit | member max_safe | max_safe | exact (stage 1) |
| TC-SWR-008 | REQ-SWR-008 | unit | port power_on of Heater, In bool | port def and usage | exact (stage 1) |
| TC-SWR-009 | REQ-SWR-009 | unit | signature port status(setpoint: Celsius) -> Celsius | in and out features | exact (stage 1) |
| TC-SWR-010 | REQ-SWR-010 | unit | unit type Celsius(float) | attribute def | exact (stage 1) |
| TC-SWR-011 | REQ-SWR-011 | unit | layout of the example | golden text | exact (stage 1) |
| TC-SWR-012 | REQ-SWR-012 | unit | member named start | warning to the Diagnostics | exact (stage 1) |
| TC-TRN-001 | REQ-TRN-001 | component | translate the example to stdout and with -o | same text as the golden file | exact (stage 1) |
| TC-TRN-002 | REQ-TRN-002 | component | clean model, model with an error, unreadable file | 0, 1, 2 | exact (stage 1) |
| TC-TRN-003 | REQ-TRN-003 | component | missing model file | path named, exit 2 | exact (stage 1) |
| TC-TRN-014 | REQ-TRN-004 | component | a model with umlauts in the file name and in a docstring, an ASCII and a Latin-1 locale | the file and standard output are UTF-8 in both locales; the package is `Grün` | exact (stage 1) |
| TC-TRN-015 | REQ-TRN-005 | component | an existing output file with a mode and a link, a device, a log behind `/dev/stdout` | the file keeps its mode, a link stays a link, a device and the log are written into and not replaced | exact (stage 1) |
| TC-TRN-016 | REQ-TRN-006 | component | a write that fails (a size limit, a read-only file, a link loop, an unencodable text) | old content back, no new file, exit 2; if the old content cannot be put back the message says so | exact (stage 1) |
| TC-TRN-017 | REQ-TRN-007 | component | the model as its own output, and a link to it | nothing written, the file named, exit 2, the model unchanged | exact (stage 1) |
| TC-TRN-018 | REQ-TRN-008 | component | a model with and without `EF BB BF`, a model with the byte 0xff | the same text for the first two; for the third a message that the file is not valid UTF-8, exit 2, no output | exact (stage 1) |
| TC-IFC-002 | IF-002 | contract | fake structure model and the real reader | same invariants | exact (stage 1) |
| TC-IFC-004 | IF-004 | contract | fake problem sink and the real Diagnostics | same invariants | exact (stage 1) |

| TC-SWR-013 | REQ-SWR-013 | unit | 1 | the 123 recorded keywords as member names | each written in single quotes | exact (stage 1) |
| TC-SWR-016 | REQ-SWR-013 | unit | 1 | odd names and package names | quoted exactly where needed | exact (stage 1) |
| TC-SWR-014 | REQ-SWR-007 | unit | 1 | thirteen member names | the same names, not converted | exact (stage 1) |
| TC-SWR-015 | REQ-SWR-015 | unit | 1 | four collisions | one error each naming both | exact (stage 1) |
| TC-SRD-013 | REQ-SRD-013 | unit | 1 | float defaults 1e999 and 1e-5 | only the infinite one reported | exact (stage 1) |

| TC-IFC-006 | IF-006 | component | 1 | same invariants for the stand-in and for the real reader | as in the scenario | exact (stage 1) |
| TC-LIB-009 | REQ-LIB-009 | unit | 1 | `requirement(id=...)` returns the class and carries the id | as in the scenario | exact (stage 1) |
| TC-LIB-010 | REQ-LIB-010 | unit | 1 | implies(a, b) follows the truth table of implication | as in the scenario | exact (stage 1) |
| TC-LIB-011 | REQ-LIB-011 | unit | 1 | always(p) returns p | as in the scenario | exact (stage 1) |
| TC-LIB-012 | REQ-LIB-012 | unit | 1 | the example with requirement classes passes strict mypy | as in the scenario | exact (stage 1) |
| TC-RDR-007 | REQ-RDR-007 | unit | 1 | the example gives its three requirements in source order | as in the scenario | exact (stage 1) |
| TC-RDR-008 | REQ-RDR-008 | unit | 1 | the constraints of the example are the expected trees | as in the scenario | exact (stage 1) |
| TC-RDR-009 | REQ-RDR-009 | unit | 1 | a requirement with a wrong constraint gives a problem with line and name | as in the scenario | exact (stage 1) |
| TC-RDR-010 | REQ-RDR-010 | unit | 1 | a problem is named by the source name or the source text cut at 40 characters | as in the scenario | exact (stage 1) |
| TC-RQR-001 | REQ-RQR-001 | unit | 1 | a decorated class is a requirement with id, name and line | as in the scenario | exact (stage 1) |
| TC-RQR-002 | REQ-RQR-002 | unit | 1 | `subject = T` names the subject part | as in the scenario | exact (stage 1) |
| TC-RQR-003 | REQ-RQR-003 | unit | 1 | the docstring, cleaned of indentation, is the prose; none gives None | as in the scenario | exact (stage 1) |
| TC-RQR-004 | REQ-RQR-004 | unit | 1 | a static method with one parameter and one return is the constraint | as in the scenario | exact (stage 1) |
| TC-RQR-005 | REQ-RQR-005 | unit | 1 | a lambda with one parameter is the constraint; its name is kept | as in the scenario | exact (stage 1) |
| TC-RQR-006 | REQ-RQR-006 | unit | 1 | a missing or wrong annotation of the function parameter is an error | as in the scenario | exact (stage 1) |
| TC-RQR-007 | REQ-RQR-007 | unit | 1 | the six comparisons; a chain becomes two comparisons with and | as in the scenario | exact (stage 1) |
| TC-RQR-008 | REQ-RQR-008 | unit | 1 | and, or and not of boolean expressions | as in the scenario | exact (stage 1) |
| TC-RQR-009 | REQ-RQR-009 | unit | 1 | + - * / and negation; other operators are unsupported | as in the scenario | exact (stage 1) |
| TC-RQR-010 | REQ-RQR-010 | unit | 1 | int, float, bool and str literals; a negative number is one literal | as in the scenario | exact (stage 1) |
| TC-RQR-011 | REQ-RQR-011 | unit | 1 | a path starts at the parameter and ends at an attribute | as in the scenario | exact (stage 1) |
| TC-RQR-012 | REQ-RQR-012 | unit | 1 | implies(a, b) is an implication | as in the scenario | exact (stage 1) |
| TC-RQR-013 | REQ-RQR-013 | unit | 1 | always(p) outermost sets the flag; inside it is unsupported | as in the scenario | exact (stage 1) |
| TC-RQR-014 | REQ-RQR-014 | unit | 1 | a path member that does not exist is an error naming it | as in the scenario | exact (stage 1) |
| TC-RQR-015 | REQ-RQR-015 | unit | 1 | a construct outside the subset is an unsupported error at its line | as in the scenario | exact (stage 1) |
| TC-RQR-016 | REQ-RQR-016 | unit | 1 | no id or no subject is an error naming the class | as in the scenario | exact (stage 1) |
| TC-RQR-017 | REQ-RQR-017 | unit | 1 | an empty or repeated id is an error naming the id and the lines | as in the scenario | exact (stage 1) |
| TC-RQR-018 | REQ-RQR-018 | unit | 1 | a requirement without constraint gives a warning, exit code 0 | as in the scenario | exact (stage 1) |
| TC-RQR-019 | REQ-RQR-019 | unit | 1 | a second constraint member is an error at its line | as in the scenario | exact (stage 1) |
| TC-RQR-020 | REQ-RQR-020 | unit | 1 | a requirement without constraint has a parameter named after the part as written and _unconstrained | as in the scenario | exact (stage 1) |
| TC-RQR-021 | REQ-RQR-021 | unit | 1 | arithmetic negation of a bool literal is unsupported; not True is fine | as in the scenario | exact (stage 1) |
| TC-RQR-022 | REQ-RQR-022 | unit | 1 | a requirement class in a function or in a class is an error naming it | as in the scenario | exact (stage 1) |
| TC-RQR-023 | REQ-RQR-023 | unit | 1 | a subject not written as subject = Part is an error that shows the form | as in the scenario | exact (stage 1) |
| TC-RQR-024 | REQ-RQR-024 | unit | 1 | a constraint function without staticmethod is an error | as in the scenario | exact (stage 1) |
| TC-RQR-025 | REQ-RQR-025 | unit | 1 | a second subject declaration is an error at its line | as in the scenario | exact (stage 1) |
| TC-RQR-026 | REQ-RQR-026 | unit | 1 | two requirement decorators on one class are an error | as in the scenario | exact (stage 1) |
| TC-RQR-027 | REQ-RQR-027 | unit | 1 | an extra decorator or async on the constraint function is an error | as in the scenario | exact (stage 1) |
| TC-RQR-028 | REQ-RQR-028 | unit | 1 | problems of requirement classes come in line order, nested classes included | as in the scenario | exact (stage 1) |
| TC-RQR-029 | REQ-RQR-029 | unit | 1 | a decorator in an unknown requirement form, on a class or a function, is an error | as in the scenario | exact (stage 1) |
| TC-RQR-030 | REQ-RQR-017 | unit | 1 | every class with a requirement decorator reserves its id | as in the scenario | exact (stage 1) |
| TC-RQR-031 | REQ-RQR-001, REQ-RQR-026 | unit | 1 | the attribute form is a requirement decorator and counts for REQ-RQR-026 | as in the scenario | exact (stage 1) |
| TC-RQT-001 | REQ-RQT-001 | component | 1 | the example gives three requirement definitions with id and name | as in the scenario | exact (stage 1) |
| TC-RQT-002 | REQ-RQT-002 | component | 1 | the whole text equals the golden file the real pilot accepted | as in the scenario | exact (stage 1) |
| TC-RQT-003 | REQ-RQT-003 | component | 1 | the prose of the first two requirements is a doc comment | as in the scenario | exact (stage 1) |
| TC-RQT-004 | REQ-RQT-004 | component | 1 | a warning on stderr for REQ-T-001 and REQ-T-002, exit code 0 | as in the scenario | exact (stage 1) |
| TC-RQT-005 | REQ-RQT-005 | component | 1 | `// always` once, above the block of REQ-T-002; no `always(` in the text | as in the scenario | exact (stage 1) |
| TC-RQW-001 | REQ-RQW-001 | unit | 1 | `requirement def <'REQ-T-001'> TargetBelowLimit {` and its closing brace | as in the scenario | exact (stage 1) |
| TC-RQW-002 | REQ-RQW-002 | unit | 1 | `subject t : T;` with the name of the constraint parameter | as in the scenario | exact (stage 1) |
| TC-RQW-003 | REQ-RQW-003 | unit | 1 | the block has the expression on its own line, nothing else | as in the scenario | exact (stage 1) |
| TC-RQW-004 | REQ-RQW-004 | unit | 1 | `// always` above the block, the expression without always | as in the scenario | exact (stage 1) |
| TC-RQW-005 | REQ-RQW-005 | unit | 1 | requirements after the last part, in order, one blank line between | as in the scenario | exact (stage 1) |
| TC-RQW-006 | REQ-RQW-006 | unit | 1 | comparisons as in the source; and, or, not as words | as in the scenario | exact (stage 1) |
| TC-RQW-007 | REQ-RQW-007 | unit | 1 | + - * / and negation as in the source | as in the scenario | exact (stage 1) |
| TC-RQW-008 | REQ-RQW-008 | unit | 1 | numbers as written, bool as true/false, str in double quotes | as in the scenario | exact (stage 1) |
| TC-RQW-009 | REQ-RQW-009 | unit | 1 | the implication of b by a is `a implies b` | as in the scenario | exact (stage 1) |
| TC-RQW-010 | REQ-RQW-010 | unit | 1 | parentheses by binding strength; not and negation parenthesize operations | as in the scenario | exact (stage 1) |
| TC-RQW-011 | REQ-RQW-011 | unit | 1 | `t.max_safe`, `t.sensor.limit_x` | as in the scenario | exact (stage 1) |
| TC-RQW-012 | REQ-RQW-012 | unit | 1 | one line of prose becomes `doc /* text */` | as in the scenario | exact (stage 1) |
| TC-RQW-013 | REQ-RQW-013 | unit | 1 | one warning per requirement with prose; none without | as in the scenario | exact (stage 1) |
| TC-RQW-014 | REQ-RQW-014 | unit | 1 | prose of several lines is a block comment with one line per prose line | as in the scenario | exact (stage 1) |
| TC-RQW-015 | REQ-RQW-015 | unit | 1 | `*/` and `/*` inside prose are written `* /` and `/ *` | as in the scenario | exact (stage 1) |
| TC-SYN-004 | REQ-SYN-004 | component | 1 | a static method constraint is translated | as in the scenario | exact (stage 1) |
| TC-SYN-005 | REQ-SYN-005 | component | 1 | a lambda constraint gives the same text as the function | as in the scenario | exact (stage 1) |
| TC-SYN-008 | REQ-SYN-008 | component | 1 | implies(a, b) gives `a implies b` | as in the scenario | exact (stage 1) |
| TC-SYN-011 | REQ-SYN-011 | component | 1 | always(p) gives the marker and p | as in the scenario | exact (stage 1) |
| TC-WRT-004 | REQ-WRT-004 | unit | 1 | structure and requirements of the example equal the golden file | as in the scenario | exact (stage 1) |
| TC-WRT-005 | REQ-WRT-005 | unit | 1 | the example gives two warnings, one per requirement with prose | as in the scenario | exact (stage 1) |
| TC-LIB-013 | REQ-LIB-013 | unit | 1 | a class derived from Attribute is a valid class | as in the scenario | exact (stage 1) |
| TC-LIB-014 | REQ-LIB-014 | unit | 1 | a class derived from PortDef with a Port member is a valid class | as in the scenario | exact (stage 1) |
| TC-LIB-015 | REQ-LIB-015 | component | 1 | an annotation Conjugate[P] passes strict mypy | as in the scenario | exact (stage 1) |
| TC-LIB-016 | REQ-LIB-016 | component | 1 | connect(first, second) passes strict mypy and can be assigned | as in the scenario | exact (stage 1) |
| TC-LIB-017 | REQ-LIB-017 | component | 1 | the lamp example passes strict mypy and the style check | no findings | exact (stage 1) |
| TC-SRD-014 | REQ-SRD-014 | unit | 1 | `class Beam(Attribute)` at line 4 | one attribute definition, name Beam, line 4 | exact (stage 1) |
| TC-SRD-015 | REQ-SRD-015 | unit | 1 | a PortDef class with two Port members | two features in source order with direction and type | exact (stage 1) |
| TC-SRD-016 | REQ-SRD-016 | unit | 1 | a part member annotated with a port definition | a port usage typed by it, not conjugated | exact (stage 1) |
| TC-SRD-017 | REQ-SRD-017 | unit | 1 | a part member annotated Conjugate[P] | a port usage typed by P, conjugated | exact (stage 1) |
| TC-SRD-018 | REQ-SRD-018 | unit | 1 | a part class with two nested part classes, one nested again | nested usages with members in source order | exact (stage 1) |
| TC-SRD-019 | REQ-SRD-019 | unit | 1 | `connect(Person.signal_port, Lamp.signal_port)` in a part class | an interface with name, two ends, line | exact (stage 1) |
| TC-SRD-020 | REQ-SRD-020 | unit | 1 | connect with an end that is no port of a nested part | error naming the end and its line | exact (stage 1) |
| TC-SRD-021 | REQ-SRD-021 | unit | 1 | Conjugate[float] and Conjugate[Room] | one error each, naming the type | exact (stage 1) |
| TC-SRD-022 | REQ-SRD-022 | unit | 1 | an attribute definition with a member; a port definition with a non-port member | one error each, naming the member | exact (stage 1) |
| TC-SRD-023 | REQ-SRD-020 | unit | 1 | a connect before its nested part; a connect with the end path `Outer.Inner.p` | one error per end, naming it, at the statement line; no interface | exact (stage 1) |
| TC-SRD-024 | REQ-SRD-023, REQ-SRD-018 | unit | 1 | `class E(Part, metaclass=type)` nested in a part | one error naming E at its line | exact (stage 1) |
| TC-SRD-025 | REQ-SRD-024 | unit | 1 | `a, b = connect(...)` and `snakeoil.connect(...)` in a part | one error each; the second names connect | exact (stage 1) |
| TC-SRD-026 | REQ-SRD-025 | unit | 1 | `echo = connect(A.p, A.p)` | one warning at the line; the interface is written | exact (stage 1) |
| TC-SRD-027 | REQ-SRD-026 | unit | 1 | `x = connect(...)` at the top level | one error naming x | exact (stage 1) |
| TC-SRD-028 | REQ-SRD-027 | unit | 1 | `y = 5`, `print("hi")` and a function without a mark at the top level | a warning for each of the three | exact (stage 1) |
| TC-SRD-029 | REQ-SRD-028 | unit | 1 | `a: Port[Out, float] = 1.0` in a port definition | one error naming a | exact (stage 1) |
| TC-SRD-030 | REQ-SRD-029, REQ-SRD-030 | unit | 1 | a module-level `class IlluminateRegion(Action)` with the nested classes `SendOnOffCmd(Action)` and `ProduceDirectedLight(Action)` | one action definition with two nested action usages sendOnOffCmd and produceDirectedLight, in source order | exact (stage 1) |
| TC-SRD-031 | REQ-SRD-031 | unit | 1 | nested actions with `on_off_cmd: Param[Out, OnOffCmd]`, `on_off_cmd: In` and `light: Param[Out, Light]` | three parameters: out typed OnOffCmd, in untyped, out typed Light | exact (stage 1) |
| TC-SRD-032 | REQ-SRD-032 | unit | 1 | `on_off_cmd_flow = flow(SendOnOffCmd.on_off_cmd, ProduceDirectedLight.on_off_cmd)` in an action class at line 12 | one flow named on_off_cmd_flow with the two ends and line 12 | exact (stage 1) |
| TC-SRD-033 | REQ-SRD-033 | unit | 1 | `illuminate_region = IlluminateRegion()` at the top level at line 20 | one action usage illuminate_region of type IlluminateRegion at line 20 | exact (stage 1) |
| TC-SRD-034 | REQ-SRD-034 | unit | 1 | `perform(illuminate_region.SendOnOffCmd, on_off_cmd=on_off_cmd_port.on_off_cmd)` in a part with the port on_off_cmd_port | one perform with usage, nested action, one binding of direction out, and its line | exact (stage 1) |
| TC-SRD-035 | REQ-SRD-035 | unit | 1 | `connect(User.on_off_cmd_port, Flashlight.on_off_cmd_port, perform=illuminate_region.on_off_cmd_flow)` | one interface with the perform of the flow on_off_cmd_flow of illuminate_region | exact (stage 1) |
| TC-SRD-036 | REQ-SRD-036 | unit | 1 | `perform(illuminate_region.Nothing)`, a flow end with the unknown parameter `SendOnOffCmd.nothing`, a binding `nothing=port.f` | one error each, naming Nothing, nothing and nothing, with the line | exact (stage 1) |
| TC-SRD-037 | REQ-SRD-037 | unit | 1 | bindings `on_off_cmd=5` and `on_off_cmd=other_part.port.feature` | one error each at the line of the perform | exact (stage 1) |
| TC-SRD-038 | REQ-SRD-038 | unit | 1 | `flow(SendOnOffCmd.on_off_cmd)`, `perform()` and `x = IlluminateRegion(1)` | one error each at its line; nothing is read from the statements | exact (stage 1) |
| TC-SRD-039 | REQ-SRD-039 | unit | 1 | nested classes `E(Part)`, `F(Action, Part)` and `G(Action, metaclass=type)` in an action class | one error each, naming the class at its line | exact (stage 1) |
| TC-SRD-040 | REQ-SRD-040 | unit | 1 | `flow(A.B.p, C.q)` in an action class at line 15 | one error at line 15 | exact (stage 1) |
| TC-SRD-041 | REQ-SRD-041 | unit | 1 | module-level classes `X(Action, Part)` and `Y(Action, metaclass=type)` | one error each, naming the class at its line; no action definition is read | exact (stage 1) |
| TC-SRD-042 | REQ-SRD-031 | unit | 1 | `lamp: Param[In, Lamp]` with Lamp a part, and `level: Param[In, float]` | one error naming Lamp at the line; the float parameter is read | exact (stage 1) |
| TC-SRD-043 | REQ-SRD-031 (A-14) | unit | 1 | `p: Param[In, Cmd] = 3` and `q: In` in an action class | one error naming p at its line; only q is read | exact (stage 1) |
| TC-SRD-044 | REQ-SRD-038 (A-14) | unit | 1 | `bad = flow(A, B)` with two nested actions | one error naming bad at its line, not one per end | exact (stage 1) |
| TC-SRD-045 | REQ-SRD-032 (A-14) | unit | 1 | `late = flow(C.p, B.p)` where C is defined after the flow | one error naming C at the line of the flow; no flow is read | exact (stage 1) |
| TC-SRD-046 | REQ-SRD-004 (A-15) | unit | 1 | the part members `q: float`, `t: Celsius` (unit type), `g: Glow` (attribute definition), `lamp: Lamp` (part) and `r: attribute[float]` | one error each for q, t and g naming the member, at its line; lamp and r are read | exact (stage 1) |
| TC-SRD-047 | REQ-SRD-047 | unit | 1 | the scenario of state machine classes | the machine GameFlow with the subject SnakeGame | exact (stage 1) |
| TC-SRD-048 | REQ-SRD-048 | unit | 1 | the scenario of states and the initial state | three states in source order, Idle initial | exact (stage 1) |
| TC-SRD-049 | REQ-SRD-049 | unit | 1 | the scenario of entry and exit actions | one entry and one exit action with the body text | exact (stage 1) |
| TC-SRD-050 | REQ-SRD-050 | unit | 1 | the scenario of transitions | two transitions with name, source and target | exact (stage 1) |
| TC-SRD-051 | REQ-SRD-051 | unit | 1 | the scenario of guards and triggers | guard and trigger as expressions on the subject | exact (stage 1) |
| TC-SRD-052 | REQ-SRD-052 | unit | 1 | the scenario of missing or wrong subject | one error naming the machine at its line, each | exact (stage 1) |
| TC-SRD-053 | REQ-SRD-053 | unit | 1 | the scenario of not exactly one initial state | one error each; B names both states | exact (stage 1) |
| TC-SRD-054 | REQ-SRD-054 | unit | 1 | the scenario of unknown source or target | one error each naming the transition and the state | exact (stage 1) |
| TC-SRD-055 | REQ-SRD-055 | unit | 1 | the scenario of guard outside the subset or off the subject | one error each at the line of the transition | exact (stage 1) |
| TC-SRD-056 | REQ-SRD-056 | unit | 1 | the scenario of malformed state machine class | one error each; nothing dropped silently | exact (stage 1) |
| TC-SRD-057 | REQ-SRD-057 | unit | 1 | a state with two `@on_entry` and two `@on_exit` methods | one error for the second of each kind, naming it at its line; the first of each is read | exact (stage 1) |
| TC-SRD-058 | REQ-SRD-058, REQ-SRD-048 | unit | 1 | a method with two transition decorators, an async transition, an entry decorator on a machine method, a second `subject =`, and `initial: bool = True` | one error each with name and line; the annotated initial is seen | exact (stage 1) |
| TC-RDR-011 | REQ-RDR-011 | component | 1 | the lamp example read as a whole | two attribute definitions, two port definitions, one part with three nested usages and one interface | exact (stage 1) |
| TC-SWR-017 | REQ-SWR-016 | unit | 1 | an attribute definition Beam | `attribute def Beam;` | exact (stage 1) |
| TC-SWR-018 | REQ-SWR-017 | unit | 1 | a port definition with an out and an in feature | `port def` block with both features typed | exact (stage 1) |
| TC-SWR-019 | REQ-SWR-018 | unit | 1 | a typed port usage and a conjugated one | `port p : T;` and `port p : ~T;` | exact (stage 1) |
| TC-SWR-020 | REQ-SWR-019 | unit | 1 | a nested part ReflectingSource with one port, nested twice | `part reflectingSource {` with the members one step deeper | exact (stage 1) |
| TC-SWR-021 | REQ-SWR-020 | unit | 1 | one interface | `interface personToLamp connect person.signalPort to lamp.signalPort;` | exact (stage 1) |
| TC-SWR-022 | REQ-SWR-021 | unit | 1 | a model with a part first in the source and attribute and port definitions after it | part, attribute and port definition in the order of their lines | exact (stage 1) |
| TC-SWR-023 | REQ-SWR-008, REQ-SWR-019 | unit | 1 | a nested part Coil of Heater with a declarative port power_on; a nested part whose class name has no underscore | `port def HeaterCoilPowerOnPort` is written and used; the usage is `part coil {` | exact (stage 1) |
| TC-SWR-024 | REQ-SWR-022 | unit | 1 | an action definition IlluminateRegion with a nested action SendOnOffCmd that has one out parameter on_off_cmd of type OnOffCmd | the text has `action def IlluminateRegion {` and, one step deeper, `action sendOnOffCmd {` with `out onOffCmd : OnOffCmd;` one step deeper again, each closed with `}` | exact (stage 1) |
| TC-SWR-025 | REQ-SWR-023 | unit | 1 | a nested action with the typed out parameter light of type Light and the untyped in parameter on_off_cmd | the text has `out light : Light;` and `in onOffCmd;` | exact (stage 1) |
| TC-SWR-026 | REQ-SWR-024 | unit | 1 | an action IlluminateRegion with the nested actions ProduceDirectedLight and ReflectLight and the flow light_flow from ProduceDirectedLight.light to ReflectLight.light | inside `action def IlluminateRegion {` the text has `succession flow lightFlow from produceDirectedLight.light to reflectLight.light;` | exact (stage 1) |
| TC-SWR-027 | REQ-SWR-025 | unit | 1 | the action definition IlluminateRegion and the usage illuminate_region of it | the text has `action illuminateRegion : IlluminateRegion;` directly after the closing `}` of the definition | exact (stage 1) |
| TC-SWR-028 | REQ-SWR-026 | unit | 1 | a part with the port on_off_cmd_port, a perform of illuminate_region.SendOnOffCmd with the out binding on_off_cmd = on_off_cmd_port.on_off_cmd, and a perform of illuminate_region.ReflectLight without a binding | the text has `perform illuminateRegion.sendOnOffCmd {` with `out onOffCmd = onOffCmdPort.onOffCmd;` one step deeper and `}`, and `perform illuminateRegion.reflectLight;` | exact (stage 1) |
| TC-SWR-029 | REQ-SWR-027 | unit | 1 | an interface user_to_flashlight between User.on_off_cmd_port and Flashlight.on_off_cmd_port with the perform of the flow on_off_cmd_flow of illuminate_region | the text has the line `interface userToFlashlight connect user.onOffCmdPort to flashlight.onOffCmdPort {` without a semicolon, then `perform illuminateRegion.onOffCmdFlow;` one step deeper, then `}` | exact (stage 1) |
| TC-SWR-030 | REQ-SWR-028 | unit | 1 | a model whose lines have the part Context, the action definition IlluminateRegion, its usage and the port definition OnOffCmdPort | the text has them in the order of their lines | exact (stage 1) |
| TC-SWR-031 | REQ-SWR-029 | unit | 1 | an action with the parameters `my_x` and `myX`, and two action usages `my_use` and `myUse` | one error naming `my_x` and `myX` and one naming `my_use` and `myUse`; no text is presented as valid | exact (stage 1) |
| TC-SWR-032 | REQ-SWR-029 | unit | 1 | the usages `glow` (of G) and `act9` (of the action definition `act9`) with the attribute definition `glow` | one error naming `glow` twice at the usage line and one for `act9` | exact (stage 1) |
| TC-SWR-033 | REQ-SWR-012 | unit | 1 | an action with the parameter `start` and a nested action `self` with the parameter `start` | three warnings at the lines of the three members and no error | exact (stage 1) |
| TC-SWR-034 | REQ-SWR-030 | unit | 1 | the scenario of state definition with the subject reference | `state def GameFlow` with `ref snakeGame : SnakeGame;` | exact (stage 1) |
| TC-SWR-035 | REQ-SWR-031 | unit | 1 | the scenario of states and the entry transition | `entry; then idle;` before the states in source order | exact (stage 1) |
| TC-SWR-036 | REQ-SWR-032 | unit | 1 | the scenario of entry and exit actions | `entry action resetScore;` and `exit action saveHighscore;` with the body as a comment | exact (stage 1) |
| TC-SWR-037 | REQ-SWR-033 | unit | 1 | the scenario of transitions with conditions | transition lines with the condition from the trigger and the guard joined with `and` | exact (stage 1) |
| TC-SWR-038 | REQ-SWR-034 | unit | 1 | the scenario of order of state definitions | state definitions at the place of their lines | exact (stage 1) |
| TC-SWR-039 | REQ-SWR-035 | unit | 1 | the scenario of names in state machines | one error per collision and one warning for a reserved name | exact (stage 1) |
| TC-SWR-040 | REQ-SWR-036 | unit | 1 | a machine on the part `gadget`, on the part `Gadget` and on the part `do` | no error; `ref _gadget : gadget;`, `ref _Gadget : Gadget;` and `ref _do : 'do';` | exact (stage 1) |
| TC-WRT-006 | REQ-WRT-006 | component | 1 | the structure model of the lamp example (stand-in) | the text equals the golden text of TC-TRN-004 | exact (stage 1) |
| TC-TRN-004 | REQ-STR-011, REQ-STR-012, REQ-STR-013, REQ-STR-014, REQ-STR-015 | component | 1 | translate `examples/lamp_structure.pyoil` | exit 0 and the text of the scenario | exact (stage 1) |
| TC-LIB-018 | REQ-LIB-018 | unit | 1 | a class derived from Action with a nested class derived from Action | both are valid classes; `Action` is importable from `snakeoil` | exact (stage 1) |
| TC-LIB-019 | REQ-LIB-019 | component | 1 | the annotations `Param[Out, Light]`, `Param[In, Light]`, `In` and `Out` in action classes | strict mypy reports no finding | exact (stage 1) |
| TC-LIB-020 | REQ-LIB-020 | component | 1 | `flow(A.p, B.q)`, `perform(u.A)`, `perform(u.A, p=port.f)` and `connect(X.p, Y.q, perform=u.f)` in a model | strict mypy reports no finding, and each can be assigned or used as a statement as the form requires | exact (stage 1) |
| TC-LIB-021 | REQ-LIB-021 | component | 1 | the action look-alike `examples/lamp_actions.pyoil` | strict mypy and ruff report no findings | exact (stage 1) |
| TC-LIB-022 | REQ-LIB-022 | unit | 1 | a class derived from StateMachine with a nested class derived from State | both are valid classes; `StateMachine` and `State` are importable from snakeoil | exact (stage 1) |
| TC-LIB-023 | REQ-LIB-023 | component | 1 | `@on_entry`, `@on_exit` and `@transition(Idle, Running, trigger=lambda g: g.key_in == "space")` on methods | strict mypy reports no finding | exact (stage 1) |
| TC-LIB-024 | REQ-LIB-024 | component | 1 | the Snake model `examples/snake.pyoil` | strict mypy and ruff report no findings | exact (stage 1) |
| TC-RDR-012 | REQ-RDR-012 | component | 1 | the action look-alike read as a whole | one action definition with three nested actions, four parameters, two flows, one action usage, three performs and two interfaces with a perform, and no problem | exact (stage 1) |
| TC-RDR-013 | REQ-RDR-013 | component | 1 | the Snake model read as a whole | one state machine GameFlow with subject SnakeGame, three states, two actions, two transitions with guards, and no problem | exact (stage 1) |
| TC-WRT-007 | REQ-WRT-007 | component | 1 | the structure model of the action look-alike (stand-in) | the text equals the golden text of TC-TRN-005 | exact (stage 1) |
| TC-WRT-008 | REQ-WRT-008 | component | 1 | the structure model of the Snake model (stand-in) | the text equals the golden text of TC-TRN-006 | exact (stage 1) |
| TC-TRN-005 | REQ-STR-016, REQ-STR-017, REQ-STR-018, REQ-STR-019, REQ-STR-020 | component | 1 | translate `examples/lamp_actions.pyoil` | exit 0 and the text of the scenario | exact (stage 1) |
| TC-TRN-006 | REQ-BEH-001, REQ-BEH-002, REQ-BEH-003, REQ-BEH-004, REQ-BEH-005, REQ-BEH-006 | component | 1 | translate `examples/snake.pyoil` | exit 0 and the golden text | exact (stage 1) |
| TC-BEH-006 | REQ-BEH-006 | component | 1 | translate a model with the machine GameFlow of the part SnakeGame and a guard `g.key_in == "space"` | exit 0; the state definition has `ref snakeGame : SnakeGame;` and the guard reads `snakeGame.keyIn`; no feature is declared for the guard | exact (stage 1) |
| TC-BEH-001 | REQ-BEH-001 | component | 1 | translate the Snake model | a `state def GameFlow` holding `state idle;`, `state running {` and `state over;` | exact (stage 1) |
| TC-BEH-002 | REQ-BEH-002 | component | 1 | translate the Snake model | `entry; then idle;` before the states | exact (stage 1) |
| TC-BEH-003 | REQ-BEH-003 | component | 1 | translate the Snake model | entry and exit action lines in `state running` | exact (stage 1) |
| TC-BEH-004 | REQ-BEH-004 | component | 1 | translate the Snake model | two transition lines with source and target | exact (stage 1) |
| TC-BEH-005 | REQ-BEH-005 | component | 1 | translate a machine with a trigger and a guard, and one with a guard only | one condition: trigger and guard joined with `and`; a lone guard stands as it is | exact (stage 1) |
| TC-REF-006 | REQ-REF-006 | smoke | 3 | the translated Snake model checked by the real pilot | ACCEPTED | exact (stage 3) |
| SMOKE-TRN-002 | REQ-WRT-006 | smoke | 3 | the translated lamp example checked by the real pilot | ACCEPTED | verdict (stage 3) |
| SMOKE-TRN-003 | REQ-WRT-007 | smoke | 3 | the translated action look-alike checked by the real pilot | ACCEPTED | verdict (stage 3) |
| SMOKE-TRN-004 | REQ-REF-006, REQ-WRT-008 | smoke | 3 | the translated Snake model checked by the real pilot | ACCEPTED | verdict (stage 3) |
| TC-LIB-025 | REQ-LIB-025 | unit | 1 | `Ref[Person]`, `Many[Wheel]`, `Many[Wheel, Literal[4]]`, `Many[Cylinder, Literal[4], Literal[6]]` as annotations; `Ref` and `Many` imported from snakeoil | the classes with these annotations are valid; the names are importable | exact (stage 1) |
| TC-LIB-026 | REQ-LIB-026 | unit | 1 | `@abstract` on a part class | the decorator returns the same class object | exact (stage 1) |
| TC-LIB-027 | REQ-LIB-027 | unit | 1 | `subsets("parts")` and `redefines(Engine.cyl)` as member values | both are importable and callable; the class body runs without error | exact (stage 1) |
| TC-LIB-028 | REQ-LIB-028 | component | 1 | a model with Ref, Many, abstract, subsets and a redefinition with a more special type | strict mypy and ruff report no findings | exact (stage 1) |
| TC-LIB-029 | REQ-LIB-029 | component | 1 | the four shipped originals `examples/corpus_parts.pyoil`, `corpus_generalization.pyoil`, `corpus_subsetting.pyoil`, `corpus_redefinition.pyoil` | strict mypy and ruff report no findings | exact (stage 1) |
| TC-SRD-059 | REQ-SRD-059 | unit | 1 | an attribute class with `gear_setting: attribute[int]` and `accelerator_position: attribute[float]` | two members with name, type and line, in source order | exact (stage 1) |
| TC-SRD-060 | REQ-SRD-060 | unit | 1 | a part member `status: attribute[VehicleStatus]` and one with an unknown class | a usage typed by the attribute definition; one error for the unknown class | exact (stage 1) |
| TC-SRD-061 | REQ-SRD-061 | unit | 1 | a part member `driver: Ref[Person]` | a part usage marked reference with name, type and line | exact (stage 1) |
| TC-SRD-062 | REQ-SRD-062 | unit | 1 | `@abstract` on a part class and a part class without it | the first is abstract, the second is not | exact (stage 1) |
| TC-SRD-063 | REQ-SRD-063 | unit | 1 | `class HumanDrivenPoweredVehicle(HumanDrivenVehicle, PoweredVehicle)` and `class Engine(Part)` | the general types in source order; none for the second | exact (stage 1) |
| TC-SRD-064 | REQ-SRD-064 | unit | 1 | `class X(Vehicle, int)` at line 9 | one error naming X at line 9 | exact (stage 1) |
| TC-SRD-065 | REQ-SRD-065 | unit | 1 | `Many[VehiclePart]`, `Many[Wheel, Literal[4]]`, `Many[Cylinder, Literal[4], Literal[6]]` | bounds (0, unbounded), (4, 4), (4, 6) | exact (stage 1) |
| TC-SRD-066 | REQ-SRD-066 | unit | 1 | `Many[Wheel, Literal[6], Literal[4]]` and `Many[Wheel, 4]` | one error each naming the member | exact (stage 1) |
| TC-SRD-067 | REQ-SRD-067 | unit | 1 | `eng: Engine = subsets("parts")` next to the member `parts` | the member eng subsets `parts`; the value is not evaluated | exact (stage 1) |
| TC-SRD-068 | REQ-SRD-068 | unit | 1 | `subsets("parts")` in a class without a member `parts` | one error naming the member and its line | exact (stage 1) |
| TC-SRD-069 | REQ-SRD-069 | unit | 1 | `small_eng: SmallEngine = redefines(Vehicle.eng)` in a class derived from Vehicle | the member redefines `eng` of Vehicle | exact (stage 1) |
| TC-SRD-070 | REQ-SRD-070 | unit | 1 | `redefines(Engine.cyl)` in a class not derived from Engine, and `redefines(Vehicle.nothing)`; another model with `redefines(Sport.engine)`, where Sport inherits `engine` from Car | one error each naming the member and its line; the other model: no problem, and the usage redefines `engine` as with `redefines(Car.engine)` | exact (stage 1) |
| TC-RDR-014 | REQ-RDR-014 | component | 1 | the four corpus originals read as a whole | the attribute members, reference parts, abstract parts, general types, multiplicities, subsettings and redefinitions of training 02 to 05 in the model, and no problem | exact (stage 1) |
| TC-SWR-041 | REQ-SWR-037 | unit | 1 | the scenario of attribute definition members | `attribute def VehicleStatus` with two attribute usages inside | exact (stage 1) |
| TC-SWR-042 | REQ-SWR-038 | unit | 1 | the scenario of reference part usages | `ref part driver : Person;` | exact (stage 1) |
| TC-SWR-043 | REQ-SWR-039 | unit | 1 | the scenario of abstract part definitions | `abstract part def Vehicle {` | exact (stage 1) |
| TC-SWR-044 | REQ-SWR-040 | unit | 1 | the scenario of general types | `part def HumanDrivenPoweredVehicle :> HumanDrivenVehicle, PoweredVehicle {` | exact (stage 1) |
| TC-SWR-045 | REQ-SWR-041 | unit | 1 | the scenario of multiplicity | `[*]`, `[4]` and `[4..6]` after the type | exact (stage 1) |
| TC-SWR-046 | REQ-SWR-042 | unit | 1 | the scenario of subsets | `part eng : Engine subsets parts;` | exact (stage 1) |
| TC-SWR-047 | REQ-SWR-043 | unit | 1 | the scenario of redefines | `part smallEng : SmallEngine redefines eng;` and the same-name form | exact (stage 1) |
| TC-WRT-009 | REQ-WRT-009 | component | 1 | the structure models of training 02 to 05 (built by hand as stand-ins for the reader) | each text equals the golden text of TC-TRN-007 byte for byte | exact (stage 1) |
| TC-TRN-007 | REQ-STR-021, REQ-STR-022, REQ-STR-023, REQ-STR-024, REQ-STR-025, REQ-STR-026, REQ-STR-027 | component | 1 | translate the four corpus originals | exit 0 and the golden texts of the scenario | exact (stage 1) |
| TC-REF-007 | REQ-REF-007 | smoke | 3 | the four translated corpus originals checked by the real pilot | ACCEPTED each | verdict (stage 3) |
| SMOKE-TRN-005 | REQ-REF-007, REQ-WRT-009 | smoke | 3 | the four translated corpus originals checked by the real pilot | ACCEPTED each | verdict (stage 3) |
| TC-LIB-030 | REQ-LIB-030 | component | 1 | `from snakeoil.lib.isq import TorqueValue` and `from snakeoil.lib.scalar_values import Integer` in a typed file | both imports pass strict mypy | exact (stage 1) |
| TC-LIB-031 | REQ-LIB-031 | unit | 1 | `@private` and `@public` on a class | the class is returned unchanged | exact (stage 1) |
| TC-LIB-032 | REQ-LIB-032 | unit | 1 | `comment("t")`, `comment("t", about=A)`, `doc("t", about=A)`, `public_import(X)` | each returns None and does nothing else | exact (stage 1) |
| TC-LIB-033 | REQ-LIB-033 | component | 1 | the three shipped originals `examples/corpus_packages.pyoil`, `corpus_comments.pyoil`, `corpus_documentation.pyoil` | strict mypy and ruff report no findings | exact (stage 1) |
| TC-RDR-015 | REQ-RDR-015 | component | 1 | the three package originals read as a whole | the imports, visibilities, aliases, documentation and comments of training 01 in the model, and no problem | exact (stage 1) |
| TC-SRD-071 | REQ-SRD-071 | unit | 1 | `from snakeoil.lib.isq import TorqueValue` at line 3 | one private import of ISQ::TorqueValue at line 3 | exact (stage 1) |
| TC-SRD-072 | REQ-SRD-072 | unit | 1 | `from snakeoil.lib.mass import Kilogram` at line 3 | one error naming the module mass at line 3 | exact (stage 1) |
| TC-SRD-073 | REQ-SRD-073 | unit | 1 | `import snakeoil.lib.isq as isq` or `from snakeoil.lib import isq` and `x: attribute[isq.TorqueValue]` | the type of x is ISQ::TorqueValue | exact (stage 1) |
| TC-SRD-074 | REQ-SRD-074 | unit | 1 | `x: attribute[unknown.Mass]` at line 8 without such an import | one error naming unknown at line 8 | exact (stage 1) |
| TC-SRD-075 | REQ-SRD-075 | unit | 1 | `from snakeoil.lib.isq import TorqueValue` then `public_import(TorqueValue)` | the import of ISQ::TorqueValue is public | exact (stage 1) |
| TC-SRD-076 | REQ-SRD-076 | unit | 1 | `@private class A(Part)`, `@public class B(Part)`, `class C(Part)` | visibility private, public and none | exact (stage 1) |
| TC-SRD-077 | REQ-SRD-077 | unit | 1 | `@private()` at line 6, `@private class S(Action)` at line 9, `public_import(Missing)` at line 12 | one error each, with the line | exact (stage 1) |
| TC-SRD-078 | REQ-SRD-078 | unit | 1 | `Car = Automobile` and `Torque = isq.TorqueValue` | two aliases with their targets | exact (stage 1) |
| TC-SRD-079 | REQ-SRD-079 | unit | 1 | `Car = Unknown` at line 8, and `Car = Automobile` twice | one error each, with the line | exact (stage 1) |
| TC-SRD-080 | REQ-SRD-080 | unit | 1 | a module docstring and the docstring of a part, an attribute and a port class | each is the documentation of its element | exact (stage 1) |
| TC-SRD-081 | REQ-SRD-081 | unit | 1 | a docstring of three lines, the second blank, indented by four spaces | the lines `First line.`, an empty line and `Second.` without the indentation | exact (stage 1) |
| TC-SRD-082 | REQ-SRD-082 | unit | 1 | `comment("Unnamed.")` at line 5 and `Comment1 = comment("Named.")` at line 6 | two comments | exact (stage 1) |
| TC-SRD-083 | REQ-SRD-083 | unit | 1 | `comment("About.", about=Automobile)` and `comment("Alias.", about=Car)` | comments about the part and about the alias | exact (stage 1) |
| TC-SRD-084 | REQ-SRD-084 | unit | 1 | `doc("Alias doc.", about=Car)` after `Car = Automobile` | the alias Car has the documentation Alias doc. | exact (stage 1) |
| TC-SRD-086 | REQ-SRD-086 | unit | 1 | `from snakeoil.lib.isq import TorqueValue` and `torque: attribute[TorqueValue]` | the member has the type TorqueValue and no problem | exact (stage 1) |
| TC-SRD-085 | REQ-SRD-085 | unit | 1 | `comment(5)` at line 6, `comment("t", about=Missing)` at line 7, `doc("t", about=Automobile)` at line 9 | one error each, with the line | exact (stage 1) |
| TC-SRD-087 | REQ-SRD-087 | unit | 1 | the three uses of Nope and the counter case | one error each naming Nope, no import; counter case: no problem | exact (stage 1) |
| TC-SRD-088 | REQ-SRD-079, REQ-SRD-088 | unit | 1 | comments and aliases clashing with each other, a part and an import | five errors with the name and line; the first holder stays | exact (stage 1) |
| TC-SRD-089 | REQ-SRD-077 | unit | 1 | `@private` on a nested part class, `@private @public` on one class | two errors naming the class | exact (stage 1) |
| TC-SRD-090 | REQ-SRD-092 | unit | 1 | an alias as base class, part type and attribute type | four errors naming the alias | exact (stage 1) |
| TC-SRD-091 | REQ-SRD-091 | unit | 1 | alias target, comment and doc before the definition they name | three errors; the doc message says defined later | exact (stage 1) |
| TC-SRD-092 | REQ-SRD-094 | unit | 1 | five unsupported import forms, one at a time | one error each with the line, no import | exact (stage 1) |
| TC-SRD-093 | REQ-SRD-073 | unit | 1 | `from ... import isq as q` and two aliases of one module | both typed ISQ::TorqueValue, no problem | exact (stage 1) |
| TC-SRD-094 | REQ-SRD-078 | unit | 1 | an alias whose target is an alias | two aliases, no problem | exact (stage 1) |
| TC-SRD-095 | REQ-SRD-089 | unit | 1 | a late string in a part and a second module string | two warnings with the lines | exact (stage 1) |
| TC-SRD-096 | REQ-SRD-090 | unit | 1 | two docs about one alias | one warning, the later text kept | exact (stage 1) |
| TC-SRD-097 | REQ-SRD-093 | unit | 1 | imports of `__future__`, typing and os | one warning (os) | exact (stage 1) |
| TC-SRD-098 | REQ-SRD-079 | unit | 1 | an alias target with two dots | one error naming Bad | exact (stage 1) |
| TC-SRD-099 | REQ-SRD-080 | unit | 1 | docstrings on a unit type, nested part, action, nested action, state machine and state | each is the documentation of its element; a state without one has none | exact (stage 1) |
| TC-WRT-010 | REQ-WRT-010 | component | 1 | the structure models of training 01 (built by hand as stand-ins for the reader) | each text equals the golden text of TC-TRN-008 byte for byte | exact (stage 1) |
| TC-SWR-048 | REQ-SWR-044 | unit | 1 | the private import of ISQ::TorqueValue and of ScalarValues::Integer | two import lines after the standard import, in this order | exact (stage 1) |
| TC-SWR-049 | REQ-SWR-045 | unit | 1 | a public import of ISQ::TorqueValue | `public import ISQ::TorqueValue;` | exact (stage 1) |
| TC-SWR-050 | REQ-SWR-046 | unit | 1 | a private part, a public attribute definition, a private port definition and an unmarked part | the keyword before each marked definition | exact (stage 1) |
| TC-SWR-051 | REQ-SWR-047 | unit | 1 | the alias Car of Automobile and the alias Torque of the library member ISQ::TorqueValue | two alias lines | exact (stage 1) |
| TC-SWR-052 | REQ-SWR-048 | unit | 1 | an alias with a doc, an alias with a comment and an alias with none | a body for the first two, a semicolon for the third | exact (stage 1) |
| TC-SWR-053 | REQ-SWR-049 | unit | 1 | documentation of the package (one line) and of a part (two lines) | a doc block as first element of each | exact (stage 1) |
| TC-SWR-054 | REQ-SWR-050 | unit | 1 | a named comment and an unnamed comment about Automobile | two comment lines | exact (stage 1) |
| TC-SWR-055 | REQ-SWR-051 | unit | 1 | an attribute `torque` typed by the library member ISQ::TorqueValue | `attribute torque : ISQ::TorqueValue;` | exact (stage 1) |
| TC-SWR-056 | REQ-SWR-052 | unit | 1 | two aliases Car, and an alias Automobile next to a part Automobile | one error naming both | exact (stage 1) |
| TC-SWR-057 | REQ-SWR-053 | unit | 1 | a model with every element kind | documentation, imports, definitions, aliases, comments in this order | exact (stage 1) |
| TC-SWR-058 | REQ-SWR-047, REQ-SWR-050 | unit | 1 | alias and comment names that are SysML keywords | the names in single quotes | exact (stage 1) |
| TC-SWR-059 | REQ-SWR-054 | unit | 1 | comment marks and trailing spaces in comment text | `* /`, no trailing space | exact (stage 1) |
| TC-SWR-060 | REQ-SWR-049 | unit | 1 | documentation on a unit type, action, nested action, nested part, state machine and state | a doc block as first element of each, the text of the scenario | exact (stage 1) |
| TC-TRN-008 | REQ-STR-028, REQ-STR-029, REQ-STR-030, REQ-STR-031, REQ-STR-032, REQ-STR-033, REQ-STR-034 | component | 1 | translate the three package originals | exit 0 and the golden texts of the scenario | exact (stage 1) |
| TC-REF-008 | REQ-REF-008 | smoke | 3 | the three translated package originals checked by the real pilot | ACCEPTED each | verdict (stage 3) |
| SMOKE-TRN-006 | REQ-REF-008, REQ-WRT-010 | smoke | 3 | the three translated package originals checked by the real pilot | ACCEPTED each | verdict (stage 3) |
| TC-REF-004 | REQ-REF-004 | large | 3 | the Flashlight ports from third_party/ (skipped if not fetched), structure half and, from slice 5, the full example | ACCEPTED | verdict (stage 3) |
| TC-LIB-034 | REQ-LIB-034 | unit | 1 | `Requirement`, `Derivation`, `Original[R]`, `Derived[R]`, `usage`, `ref`, `satisfy` and `Part(sub=Part())` | each does nothing but return its input or an instance; `usage` and `ref` return their argument | exact (stage 1) |
| TC-LIB-035 | REQ-LIB-035 | component | 1 | the shipped original `examples/corpus_derivation.pyoil` copied to a .py file | strict mypy and ruff report no findings | exact (stage 1) |
| TC-RDR-016 | REQ-RDR-016 | component | 1 | `examples/corpus_derivation.pyoil` read as a whole | three requirement definitions, the derivation StopDerivation with three ends, the usage vehicle with two nested usages, the context SafetyCase with a reference, three satisfy declarations and one derivation usage, and no problem | exact (stage 1) |
| TC-SRD-100 | REQ-SRD-095 | unit | 1 | `class StopInTime(Requirement)` with a docstring and `class BrakeForce(Requirement): ...` | two requirement definitions, the first with its documentation | exact (stage 1) |
| TC-SRD-101 | REQ-SRD-096 | unit | 1 | a class derived from Requirement with `subject = Vehicle` | one error naming the class and the requirement mark at its line | exact (stage 1) |
| TC-SRD-102 | REQ-SRD-097 | unit | 1 | a derivation class with `stop: Original[StopInTime]` and two `Derived` members | three ends in source order with kind and type | exact (stage 1) |
| TC-SRD-103 | REQ-SRD-098 | unit | 1 | five bad derivation classes | one error naming the class at its line for each | exact (stage 1) |
| TC-SRD-104 | REQ-SRD-099 | unit | 1 | `vehicle = Vehicle(brakes=Brakes(), controller=Controller())` and a call nested two levels | the usage vehicle with two nested usages, and the deeper nesting kept | exact (stage 1) |
| TC-SRD-105 | REQ-SRD-100 | unit | 1 | `x = Nope()`, `y = Vehicle(Brakes())` and `z = Vehicle(brakes=3)` | one error naming the usage at its line for each | exact (stage 1) |
| TC-SRD-106 | REQ-SRD-101 | unit | 1 | `@usage class SafetyCase(Part)` with a docstring and members | the context SafetyCase with its documentation and its members in source order | exact (stage 1) |
| TC-SRD-107 | REQ-SRD-102 | unit | 1 | `vehicle = ref(vehicle)` and `brake_force = satisfy(BrakeForce, by="vehicle.brakes")` | a reference vehicle and a declaration brake_force of BrakeForce with the path vehicle.brakes | exact (stage 1) |
| TC-SRD-108 | REQ-SRD-103 | unit | 1 | six bad references and declarations | one error naming the member at its line for each | exact (stage 1) |
| TC-SRD-109 | REQ-SRD-104 | unit | 1 | a bare and an assigned call of a derivation class in a context | two derivation usages, the first without a name, with their bindings in the order of the call | exact (stage 1) |
| TC-SRD-110 | REQ-SRD-105 | unit | 1 | five bad derivation usages | one error naming the usage at its line for each | exact (stage 1) |
| TC-SRD-111 | REQ-SRD-106 | unit | 1 | `x = 3` inside a usage context | one error at its line, none else | exact (stage 1) |
| TC-SRD-112 | REQ-SRD-107 | unit | 1 | a requirement class, a part class and a usage with the names of earlier elements | one error naming the name and the first line for each | exact (stage 1) |
| TC-SRD-113 | REQ-SRD-108 | unit | 1 | seven classes without a base; two requirement classes and a class inside a function | one error naming the class at its line for each; no error for the other three | exact (stage 1) |
| TC-TRN-010 | REQ-SRD-108 | component | 1 | a model whose class has no base, translated with -o | exit code 1, nothing written, file, line and class named | exact (stage 1) |
| TC-REF-010 | REQ-REF-010 | large | 3 | the eight ports from third_party/ (skipped if not fetched) | each ACCEPTED with the declarations of the example; strict mypy and ruff without findings | verdict (stage 3) |
| TC-REF-011 | REQ-REF-011 | large | 3 | the ten corpus and lamp examples and their reference files | every model equals its reference | exact (stage 3) |
| TC-REF-012 | REQ-REF-012 | large | 3 | a model and eight copies, each with one change | differences for each copy | exact (stage 3) |
| TC-REF-013 | REQ-REF-012 | large | 3 | a model, a reordered and a relaid copy | no difference | exact (stage 3) |
| TC-REF-014 | REQ-REF-013 | large | 3 | each port, its fetched original and the rewrite rules (skipped if not fetched) | no difference | exact (stage 3) |
| TC-REF-015 | REQ-REF-014 | component | 1 | translate `examples/snake_game.pyoil` | exit 0, the declarations of the game, a warning that the prose is not verified | exact (stage 1) |
| TC-REF-016 | REQ-REF-014 | large | 3 | the translated Snake game checked by the pilot | ACCEPTED | exact (stage 3) |
| TC-REF-017 | REQ-REF-012 | large | 3 | pairs of files that differ in where an element stands, a value or the number of elements | differences for each | exact (stage 3) |
| TC-REF-018 | REQ-REF-012 | large | 3 | a paragraph wrapped at another place | no difference | exact (stage 3) |
| TC-REF-019 | REQ-REF-012 | large | 3 | the documentation texts of two unnamed actions of a succession swapped, multiplicity bounds swapped, layout lines of a string | a difference each | exact (stage 3) |
| TC-REF-020 | REQ-REF-012 | large | 3 | `[0..*]` and `[*]`, `[1]` and `[1..1]`, the asterisk and the indent of a comment line | no difference | exact (stage 3) |
| TC-REF-021 | REQ-REF-012 | large | 3 | unnamed actions with swapped types, swapped parameters, texts that collide in a short hash, a chain of repeated actions in another order | a difference each | exact (stage 3) |
| TC-REF-022 | REQ-REF-012 | large | 3 | the layout of a text and `[1]` against `[1..1]` or `[*]` against `[0..*]` inside an unnamed action; unnamed members in another order | no difference | exact (stage 3) |
| TC-REF-023 | REQ-REF-015 | large | 3 | each port, its fetched original and the edits of `tests/helpers/omg_patterns.toml` (skipped if not fetched); and each port with one edit left out | no difference outside the edits, every edit matched its count; not equal with an edit left out | exact (stage 3) |
| TC-REF-024 | REQ-REF-016 | large | 3 | a model and eight copies, each with one change of kind, attribute, owner, typing target, order of the ends of a connection, a removed member, an added member, a conjugated port | a difference for each copy | exact (stage 3) |
| TC-REF-025 | REQ-REF-016 | large | 3 | a model, a copy with every name changed and a copy with two definitions swapped | no difference; the changed names are listed | exact (stage 3) |
| TC-SRD-114 | REQ-SRD-109 | unit | 1 | `@final` on a part, nested part, unit type, attribute definition, port definition, action, nested action, requirement definition, derivation definition and usage context; `@typing.private` and `@on_entry` on a part; counter cases: a part marked `abstract` and `private`, an attribute definition marked `public`, a usage context | for each of the twelve one error at the line of the decorator, naming class and decorator; no problem for the counter cases | exact (stage 1) |
| TC-SRD-115 | REQ-SRD-110 | unit | 1 | `metaclass=type` on a part, unit type, attribute definition, port definition, requirement definition, derivation definition and usage context; and on an action | one error each at the line of the class, naming class and `metaclass`; for the action exactly one error too | exact (stage 1) |
| TC-SRD-116 | REQ-SRD-111 | unit | 1 | a port method marked `@final` and `@port` | one error at the line of `@final` naming the method and `final` | exact (stage 1) |
| TC-SRD-117 | REQ-SRD-112 | unit | 1 | a state `On` holding `class Dim(State)` and `class Note` | two errors, one at each class, naming `On` and the class | exact (stage 1) |
| TC-SRD-118 | REQ-SRD-113 | unit | 1 | machine methods: `switch_on` marked only `@staticmethod`, `go` marked `@transiton(Off, On)`, `wait` async and unmarked | one error each at the line of the method, naming it | exact (stage 1) |
| TC-SRD-119 | REQ-SRD-114 | unit | 1 | state methods: `plain` marked only `@staticmethod`, `enter` marked `@on_entrty`, `move` marked `@transition(Off, On)` | one error each at the line of the method, naming it | exact (stage 1) |
| TC-SRD-120 | REQ-SRD-115 | unit | 1 | a machine body with `count: int = 1`, `foo = 3`, `import os`, `if True: pass`; counter case: a machine with docstring, subject, `pass`, `...` and a late string | four errors at the lines of the statements, naming the machine and the statement; the counter case has one warning (the string) and no error | exact (stage 1) |
| TC-SRD-121 | REQ-SRD-116 | unit | 1 | a state body with `foo = 3`, `inital = True`, `initial = 1`, `import os`; counter case: states with `initial: bool = True`, `initial = False`, `pass`, `...` | four errors at the lines of the statements, naming the state and the statement; no problem for the counter case | exact (stage 1) |
| TC-SRD-122 | REQ-SRD-117 | unit | 1 | a machine marked `@final` and a state marked `@final` | one error at each decorator line, naming the class and `final` | exact (stage 1) |
| TC-SRD-123 | REQ-SRD-118 | unit | 1 | a transition with `@final`, an entry action with `@final`, an exit action with `@transition(Off, On)`; counter case: one method marked `on_entry`, `on_exit` and `staticmethod` | one error at each extra decorator, naming method and decorator; no problem for the counter case | exact (stage 1) |
| TC-SRD-124 | REQ-SRD-119 | unit | 1 | each of `snakeoil.abstract` on a part, `snakeoil.private` on a part and on a port definition, `snakeoil.public` on an attribute definition and `snakeoil.usage` on a usage context, and beside it the same model with the plain mark; misplaced: `snakeoil.private` on a unit type, a nested part, a state machine and a requirement class, `snakeoil.abstract` on a state machine, `snakeoil.usage` on a unit type | the attribute form gives no problem and the same model as the plain form, with the mark set; each misplaced one gives exactly one error, at the same line as the plain form, naming the class | exact (stage 1) |
| TC-SRD-125 | REQ-SRD-120 | unit | 1 | a class with type parameters, a class naming a base twice, a part member `Port[...]` with a value | one error each, naming class or member | exact (stage 1) |
| TC-SRD-126 | REQ-SRD-121 | unit | 1 | assignments `x, y = 1, 2`, `self.x = 3`, `d['x'] = 3` in a part | one error each, naming the target | exact (stage 1) |
| TC-SRD-127 | REQ-SRD-122 | unit | 1 | a state that sets `initial` twice, a state with `initial: int = True` | one error each, naming the state | exact (stage 1) |
| TC-SRD-128 | REQ-SRD-123 | unit | 1 | a machine with a second `subject` | one error naming the machine | exact (stage 1) |
| TC-SRD-129 | REQ-SRD-124 | unit | 1 | `@on_entry(1)` and `@on_exit(x=2)` | one error each, naming the method | exact (stage 1) |
| TC-SRD-130 | REQ-SRD-125 | unit | 1 | guards and entry and exit actions with a default, an extra, a keyword-only or a positional-only parameter, a wrong parameter annotation, a wrong return annotation | one error each, naming the method, at its line | exact (stage 1) |
| TC-SRD-131 | REQ-SRD-101 | unit | 1 | a class with nested parts, ports, performs, a typed member and a connect with perform, once marked usage and once not | the context members equal the members of the part class; no problem | exact (stage 1) |
| TC-SRD-132 | REQ-SRD-101 | unit | 1 | a context with a satisfy, a nested part and a reference in this order | three members in source order; no problem | exact (stage 1) |
| TC-SRD-133 | REQ-SRD-126 | unit | 1 | a nested part and a satisfy of one name, and a typed member beside a reference of its name | one error each, naming the name | exact (stage 1) |
| TC-SRD-134 | REQ-SRD-127 | unit | 1 | six top-level functions that take a state machine or a part (also `async`, the type as text, keyword-only, two at once); three helpers without such a parameter | one error naming the function at its line for each of the six; only the no-mark warning for the helpers | exact (stage 1) |
| TC-RQR-032 | REQ-RQR-030 | unit | 1 | requirement classes with, one each: a second static method `upper`, `constraint2 = lambda ...`, `x = len("a")`, the misspelled `constrant = lambda ...`, `constraint: object = ...`, `class Extra(Part)`, `import os`; counter cases: docstring with `pass` and `...`; a nested requirement class | one error each at the line of the statement, naming the class and the statement (for `x = len("a")` the error names the value `x`, as REQ-RQR-056 asks); no error for the first counter case; exactly one error for the nested requirement class | exact (stage 1) |
| TC-RQR-033 | REQ-RQR-031 | unit | 1 | a requirement class marked `@final`; a requirement function that also has `@unsafe`, `@private`, `@abstract` or a second `@requirement`; counter cases: the form `@snakeoil.requirement` alone, and a function with its requirement decorator only | one error each at the line of the extra decorator, naming the class or function and the decorator; no error for the counter cases | exact (stage 1) |
| TC-RQR-034 | REQ-RQR-032 | unit | 1 | a requirement class with `metaclass=type` | one error at the line of the class naming it and `metaclass` | exact (stage 1) |
| TC-RQR-035 | REQ-RQR-033 | unit | 1 | a requirement class with a string after its constraint | one warning at the line of the string and no error | exact (stage 1) |
| TC-RQR-036 | REQ-RQR-034 | unit | 1 | `@requirement(id='X', note='y')` on a class, and `@requirement(id='X', foo=1)` on a function | one error each, naming the argument `note` or `foo` | exact (stage 1) |
| TC-RQR-037 | REQ-RQR-035 | unit | 1 | `def constraint` with a default, with `-> int`, with `-> None`, with a parameter annotated `int` | one error each, naming the method | exact (stage 1) |
| TC-TRN-011 | REQ-SRD-112, REQ-SRD-113, REQ-RQR-030 | component | 1 | a model with a requirement class that has a second static method, a state inside a state and a machine method without `@transition` | exit code 1, nothing written, one error for each of the three with file and line | exact (stage 1) |
| TC-TRN-012 | REQ-STR-041 | component | 1 | the model of TC-SRD-131 as a file | exit code 0, nothing reported, `part context {` with `part user {` inside, no `part def Context` | exact (stage 1) |
| TC-TRN-013 | REQ-STR-042 | component | 1 | a model file with comments between its parts | exit code 0, the comments and parts in file order | exact (stage 1) |
| TC-WRT-011 | REQ-WRT-011 | component | 1 | the structure model of the derivation original (built by hand as a stand-in for the reader) | the text equals the golden text of TC-TRN-009 byte for byte | exact (stage 1) |
| TC-SWR-061 | REQ-SWR-055 | unit | 1 | the requirement definitions StopInTime (with documentation) and BrakeForce | a body with `doc` for the first, `requirement def BrakeForce;` for the second | exact (stage 1) |
| TC-SWR-062 | REQ-SWR-056 | unit | 1 | the derivation StopDerivation with three ends | `#derivation connection def StopDerivation {` and three end lines | exact (stage 1) |
| TC-SWR-063 | REQ-SWR-057 | unit | 1 | the usage vehicle with two nested usages and a usage without nested ones | a body with two part lines, and `part x : Brakes;` | exact (stage 1) |
| TC-SWR-064 | REQ-SWR-058 | unit | 1 | the context SafetyCase with documentation and a reference | `part safetyCase {`, the doc block, then `ref :>> vehicle;` | exact (stage 1) |
| TC-SWR-065 | REQ-SWR-059 | unit | 1 | three declarations with paths vehicle, vehicle.brakes and vehicle.controller | three satisfy lines | exact (stage 1) |
| TC-SWR-066 | REQ-SWR-060 | unit | 1 | an anonymous and a named derivation usage whose bindings are given in another order than the ends | `#derivation connection : StopDerivation {` and `#derivation connection link : StopDerivation {`, the end lines in the order of the bindings | exact (stage 1) |
| TC-SWR-067 | REQ-SWR-061 | unit | 1 | a model with a derivation and one without | the import line once after the ScalarValues import, and none in the other | exact (stage 1) |
| TC-SWR-068 | REQ-SWR-062 | unit | 1 | a model with elements of all four kinds in mixed source order, and a model with the usages Sys1 and sys1 | the order requirement definitions, derivation definitions, usages, contexts; one error naming sys1 for the collision | exact (stage 1) |
| TC-SWR-069 | REQ-SWR-063 | component | 1 | the model of TC-SRD-131, once marked usage and once not | the two texts differ only in `part context {` for `part def Context {` | exact (stage 1) |
| TC-SWR-070 | REQ-SWR-063 | component | 1 | the model of TC-SRD-132 | the satisfy line, the nested part and the `ref :>>` line in this order | exact (stage 1) |
| TC-SWR-071 | REQ-SWR-064 | component | 1 | a context with the members `max_safe` and `maxSafe` | no error, both written | exact (stage 1) |
| TC-SWR-072 | REQ-SWR-065 | component | 1 | a model that mixes comments, parts, an alias, a requirement, an attribute definition, a state machine and a signature port | the elements in the order of the file, the port definition before its part | exact (stage 1) |
| TC-SWR-073 | REQ-SWR-065 | component | 1 | a machine with a state, a transition, a state and a transition | the reference and the entry first, then the four in file order | exact (stage 1) |
| TC-SWR-074 | REQ-SWR-066 | component | 1 | a context member named like the start of a one-step and of a two-step `by` path | one error naming the member | exact (stage 1) |
| TC-SWR-075 | REQ-SWR-066 | component | 1 | a member named like a requirement definition or an action usage used in its body or below, in a context and a part class | one error naming the member | exact (stage 1) |
| TC-SWR-076 | REQ-SWR-066 | component | 1 | a `ref` used by a path and a member named like an element not used there | no problem | exact (stage 1) |
| TC-SWR-077 | REQ-SWR-064 | component | 1 | a member `start` in a part class and in a context | one warning each | exact (stage 1) |
| TC-SWR-078 | REQ-SWR-063 | component | 1 | a context with a `@port` method | the port definition once, before the context | exact (stage 1) |
| TC-SWR-079 | REQ-SWR-064 | component | 1 | `max_safe` and `maxSafe` in a nested part of a context | no error | exact (stage 1) |
| TC-SWR-080 | REQ-SRD-101 | component | 1 | a context member with `subsets` of a sibling and of an unknown name | the clause written; an error for the unknown name | exact (stage 1) |
| TC-SWR-081 | REQ-SWR-066 | component | 1 | a satisfy member named like its path or a requirement, a derivation member named like its definition | one error each | exact (stage 1) |
| TC-SWR-082 | REQ-SWR-066 | component | 1 | members named Real, ISQ, like a generated port definition, and an inherited member named like a type | one error each | exact (stage 1) |
| TC-SWR-083 | REQ-SWR-066 | component | 1 | such members in a port definition, attribute definition, action, nested part and part usage | one error each | exact (stage 1) |
| TC-SWR-084 | REQ-SWR-066 | component | 1 | a perform that binds a parameter to a port of the same name | one error | exact (stage 1) |
| TC-SWR-085 | REQ-SWR-066 | component | 1 | a member `float` beside a float attribute | no error | exact (stage 1) |
| TC-SWR-086 | REQ-SWR-066 | component | 1 | a package definition named like a library type in use, a transition named like its subject, an end named like its requirement | one error each; none where the name is not used | exact (stage 1) |
| TC-SWR-087 | REQ-SWR-067 | component | 1 | a satisfy path or a perform that starts with `start`, `done`, `self`, `subparts` | one error each; none for `parts`, `items` | exact (stage 1) |
| TC-SWR-088 | REQ-SWR-067 | component | 1 | a name that means a library feature in each place (perform, ref, interface, binding, member types, subject), and a name that means the model there | one error each; none for the second | exact (stage 1) |
| TC-SWR-089 | REQ-SWR-066 | component | 1 | a definition named ScalarValues, RequirementDerivation, derivation, original, derive, an alias named Real, ISQ beside an alias or a public import | one error each; none where the package is not used | exact (stage 1) |
| TC-SWR-090 | REQ-SWR-067 | large | 3 | every feature name of the kernel and systems libraries, probed with the pinned pilot for each place | the sets of the module equal the probe | exact (stage 3) |
| TC-TRN-009 | REQ-STR-035, REQ-STR-036, REQ-STR-037, REQ-STR-038, REQ-STR-039, REQ-STR-040 | component | 1 | translate the derivation original | exit 0 and the golden text of the scenario | exact (stage 1) |
| TC-REF-009 | REQ-REF-009 | smoke | 3 | the translated derivation original checked by the real pilot | ACCEPTED | verdict (stage 3) |
| SMOKE-TRN-007 | REQ-REF-009, REQ-WRT-011 | smoke | 3 | the translated derivation original and a variant with a named derivation checked by the real pilot | ACCEPTED each | verdict (stage 3) |
| TC-SYN-001 | REQ-SYN-001 | component | 1 | Only valid Python is accepted: a file whose line 1 is `class Lamp(:` | exit code 1, no output, one error with the file, line 1 and the name `syntax` | exact (stage 1) |
| TC-SYN-002 | REQ-SYN-002 | component | 1 | Model code is not executed: a model with `os.system("touch ran")` and `open("ran2", "w")` at module level, run in an empty folder | exit code 0; neither `ran` nor `ran2` exists | exact (stage 1) |
| TC-SYN-003 | REQ-SYN-003 | component | 1 | Features without a type annotation are reported: three models: a part member `on = 1`; a port function parameter `setpoint` without annotation; a constraint parameter `l` without annotation | exit code 1 and an error at the line of the feature naming `on`, `setpoint` and `l` | exact (stage 1) |
| TC-SYN-006 | REQ-SYN-006 | component | 1 | A state machine is a class with nested states: a part Lamp and `class LampFlow(StateMachine)` with `subject = Lamp` and the nested states Off (initial) and On | the text has `state def LampFlow` with `state off;` and `state on;` and `entry; then off;` | exact (stage 1) |
| TC-SYN-007 | REQ-SYN-007 | component | 1 | A declarative port is read: lamp.pyoil | the text has a port usage `power_on` whose definition holds `in power_on : Boolean;` | exact (stage 1) |
| TC-SYN-009 | REQ-SYN-009 | component | 1 | Unit types of the four base types: classes derived from int, float, bool and str with the body `pass`, and a part attribute typed by the int one | `attribute def` Count :> Integer, Ratio :> Real, Flag :> Boolean, Tag :> String; the attribute is typed Count | exact (stage 1) |
| TC-SYN-010 | REQ-SYN-010 | component | 1 | A signature port is read: lamp.pyoil | the definition of the port `status` holds `in setpoint : Celsius;` and `out result : Celsius;` | exact (stage 1) |
| TC-STR-001 | REQ-STR-001 | component | 1 | One package named after the module: lamp.pyoil | the text has exactly one `package`, `package Lamp {`, and its closing brace is the last line | exact (stage 1) |
| TC-STR-002 | REQ-STR-002 | component | 1 | The scalar library is imported first: lamp.pyoil with and without module docstring | in both the first import inside the package is `private import ScalarValues::*;`; only the package doc comes before it | exact (stage 1) |
| TC-STR-003 | REQ-STR-003 | component | 1 | Scalar types are mapped: lamp.pyoil | `attribute count : Integer;`, `attribute gain : Real;`, `attribute active : Boolean;`, `attribute label : String;` | exact (stage 1) |
| TC-STR-004 | REQ-STR-004 | component | 1 | Part classes are part definitions: lamp.pyoil | `part def Sensor` and `part def Heater`, and no other part definition | exact (stage 1) |
| TC-STR-005 | REQ-STR-005 | component | 1 | A member typed by a part is a part usage: lamp.pyoil | `part sensor : Sensor;` inside Heater | exact (stage 1) |
| TC-STR-006 | REQ-STR-006 | component | 1 | Scalar and unit members are attributes: lamp.pyoil | `attribute maxValue : Celsius;` inside Sensor and `attribute count : Integer;` inside Heater | exact (stage 1) |
| TC-STR-007 | REQ-STR-007 | component | 1 | Member and type names are written as they are: lamp.pyoil | `max_value` stays `max_value` and `power_on` stays `power_on`; Celsius, Sensor and Heater keep their names | exact (stage 1) |
| TC-STR-008 | REQ-STR-008 | component | 1 | A declarative port: lamp.pyoil | `port def Heater_power_on_Port` with exactly `in power_on : Boolean;`; `port power_on : Heater_power_on_Port;` inside Heater | exact (stage 1) |
| TC-STR-009 | REQ-STR-009 | component | 1 | A signature port: lamp.pyoil | `port def HeaterStatusPort` with `in setpoint : Celsius;` then `out result : Celsius;`; `port status : HeaterStatusPort;` inside Heater | exact (stage 1) |
| TC-STR-010 | REQ-STR-010 | component | 1 | Unit types are attribute definitions: lamp.pyoil | `attribute def Celsius :> Real;` | exact (stage 1) |
| TC-DGN-001 | REQ-DGN-001 | component | 1 | A problem names file, line and element: `undef.pyoil` with `level: Brightness` at line 5 | exit code 1 and a message with `undef.pyoil`, line 5 and `Brightness` | exact (stage 1) |
| TC-DGN-002 | REQ-DGN-002 | component | 1 | An undefined type is reported: the model of TC-DGN-001 | the message says that the type `Brightness` is undefined | exact (stage 1) |
| TC-DGN-003 | REQ-DGN-003 | component | 1 | Unsupported constructs are reported: models with, one each: a part member without annotation; a class without a base; a top-level statement `y = 5` | a message at the line of the construct for each: an error for the first two, a warning for the third | exact (stage 1) |
| TC-DGN-004 | REQ-DGN-004 | component | 1 | Reserved names are reported: a part with the attribute `start` at line 5 | exit code 0 and a warning at line 5 naming `start` as used by the SysML libraries | exact (stage 1) |
| TC-DGN-005 | REQ-DGN-005 | component | 1 | No output when there is an error: the model of TC-DGN-001 | nothing on standard output; the output file is not created | exact (stage 1) |
| TC-DGN-006 | REQ-DGN-006 | component | 1 | integer defaults, constraints, guards and triggers at 2147483647, 2147483648, -2147483647, -2147483648 and 10^26; a float 1e300 | the first and the third and the float are read; each of the others is one error naming the place and the range | exact (stage 1) |
| TC-DGN-007 | REQ-DGN-007 | component | 1 | an unsupported statement of 41 and one of 40 characters; a hexadecimal literal of 5000 digits | the first is named with 37 characters and `...`, the second whole; the literal is named "a very long number" | exact (stage 1) |
| TC-REP-001 | REQ-REP-001 | component | 1 | Identical output: `examples/snake.pyoil` and `examples/thermostat.pyoil`, each copied into two different folders | the two outputs of each model are equal byte for byte | exact (stage 1) |
| TC-REP-002 | REQ-REP-002 | component | 1 | Translation needs no network: `examples/thermostat.pyoil` and a process in which creating a socket raises | exit code 0 and the text equals that of a normal run | exact (stage 1) |
| TC-REP-003 | REQ-REP-003 | component | 1 | One command per check: DEV_MODE=local | exit code 0 each, printing `pytest tests`, `ruff check src tests` and `mypy src` | exact (stage 1) |
| TC-REP-004 | REQ-REP-004 | unit | 0 | The container recipe: `containers/Containerfile` and `requirements-dev.lock` | the recipe names Python 3.12 and a Java 21 JDK and installs from the lock; every line of the lock is `name==version` and pytest, ruff and mypy are among them | exact (stage 0) |
| TC-REP-005 | REQ-REP-005 | unit | 0 | the files of `src/`, `examples/` and `tools/`, `LICENSE`, `pyproject.toml` and the README, and three small files made by the check | every file names MPL-2.0 in its first lines; the scan reports the file without the line and the file with another identifier; `LICENSE` is the MPL-2.0 text and the project and README name it | exact (stage 0) |
| TC-REP-006 | REQ-REP-006 | unit | 0 | `sbom.cdx.json`, `tools/make_sbom.py`, the lock file, the pin file and the recipe | the file equals what the program makes from the sources; every lock package is a component with version and hashes; the downloads and the image are listed; a changed lock file changes the components | exact (stage 0) |
| TC-REP-007 | REQ-REP-007 | unit | 0 | `stages.yaml`, `ruff.toml`, `pyrightconfig.json`, `src` and `tools` | the ladder has the seven gates over src and tools with the limit 8; ruff.toml has complexity 8 and the rules C901 and S; no `type: ignore`; a ladder with limit 12, one without `ty` and a file with `type: ignore` are reported | exact (stage 0) |
| TC-REF-001 | REQ-REF-001 | component | 1 | A file is checked and the verdict reported: an existing SysML file and a fake runner with the recorded transcripts `accepted_clean` and `rejected_broken` | the runner gets the file; `ACCEPTED` and exit code 0; `REJECTED`, all 5 messages and exit code 1 | exact (stage 1) |
| TC-REF-002 | REQ-REF-002 | component | 1 | The examples are fetched into an untracked folder: a temporary root with the pin file and a fake downloader | the example lies under `third_party/omg-examples/<tag>/`; the repository's `.gitignore` excludes `/third_party/` | exact (stage 1) |
| TC-REF-003 | REQ-REF-003 | component | 1 | The corpus run reports each file: a list of two existing files and a fake runner answering accepted, then rejected | one verdict line per file with its name, the last line `1 accepted, 1 rejected`, exit code 1 | exact (stage 1) |
| TC-IFC-001 | IF-001 | contract | 1 | Vocabulary: stand-in and real package: the stand-in vocabulary and the package snakeoil | Part, Port, Requirement, StateMachine, implies and always can be imported; a class can derive from Part, Requirement and StateMachine; implies and always can be called | exact (stage 1) |
| TC-IFC-003 | IF-003 | contract | 1 | SysML text: stand-in and real writer: the stand-in that replays the expected files of the thermostat structure and Snake models, and the real translation of both | the text starts with `package ` or the package's name line and ends with `}` and a line feed, without carriage returns; two requests give the same text, and stand-in and real text are equal | exact (stage 1) |
| TC-IFC-005 | IF-005 | contract | 1 | Check report: stand-in and real reader of transcripts: the stand-in reports and the reports read from the recorded transcripts `accepted_clean`, `accepted_with_warning`, `rejected_broken` | accepted, accepted, rejected; each message has severity ERROR or WARNING and a text; line and column are both numbers or both empty; a report is accepted exactly if it has no ERROR | exact (stage 1) |
| TC-IFC-007 | IF-007 | contract | 1 | Behavior model: stand-in and real reader: the stand-in state machines of the Snake example, built from fixed data, and those read from `examples/snake.pyoil` | each machine has a name, a line, a subject that is a part of the model, states with exactly one initial one, and transitions between its own states, in source order; stand-in and real list are equal | exact (stage 1) |
| TC-IFC-008 | IF-008 | contract | 1 | Fragments: stand-in and real writers: the blocks of the stand-in and the blocks of the requirement writer (thermostat) and the behavior writer (Snake) | every block is a non-empty list of lines indented for the package body, without a package line; each real block is one contiguous piece of the written package, in the order given | exact (stage 1) |
| TC-INT-001 | IF-002, IF-003, IF-005 | integration | 1 | N-0 step 0: walking skeleton, all stand-ins: stand-ins for vocabulary, structure model, problem sink, SysML text and check report | the chain ends with an accepted report and no error in the sink | exact (stage 1) |
| TC-INT-002 | REQ-ENV-005 | integration | 1 | N-0 step 1: real development environment: the chain of step 0 as a script | exit code 0 for the working chain, and a non-zero exit code when the script fails | exact (stage 1) |
| TC-INT-003 | IF-003, IF-005 | integration | 1 | N-0 step 2: real reference check: the replayed SysML text in a file, the real check code and a fake runner with recorded transcripts | the real report has the same verdict and messages as the report stand-in, for an accepted and a rejected run | exact (stage 1) |
| TC-INT-004 | IF-001 | integration | 1 | N-0 step 3: real vocabulary: `examples/thermostat_structure.pyoil` and `examples/snake.pyoil` as `.py` copies; the rest as in step 2 | no finding, and every name the examples import is provided by the real package; the chain ends accepted | exact (stage 1) |
| TC-INT-005 | IF-004 | integration | 1 | N-0 step 4: real diagnostics: the chain of step 3 with the real problem sink | both are listed in order, formatted `file:line:column: kind: message [name]`, and the error flag is set | exact (stage 1) |
| TC-INT-006 | IF-002, REQ-SYN-005, REQ-SYN-009 | integration | 1 | N-0 step 5: real reader: the real reader on `examples/thermostat_structure.pyoil` and `examples/thermostat.pyoil`, the writer still replayed | the structure model equals the structure stand-in; the unit type Celsius and the lambda constraint of REQ-T-002 are in the models, without problems of kind error | exact (stage 1) |
| TC-INT-007 | IF-003, REQ-TRN-001, REQ-TRN-002, REQ-TRN-003, REQ-RQT-003, REQ-RQT-005, REQ-STR-002, REQ-STR-003, REQ-STR-005, REQ-STR-007, REQ-STR-008, REQ-STR-009, REQ-STR-010, REQ-REF-004, REQ-REF-010 | integration | 3 | N-0 step 6: the whole translator, no stand-in: the examples thermostat, thermostat_structure and snake, a broken model, a missing path and, if present, the OMG ports | standard output equals the expected file, and -o writes the same text; exit codes 0, 1 for the broken model and 2 with the path for the missing one; the thermostat text holds the requirement documentation and the `// always` comment; the pilot accepts the outputs and the ports (skipped if absent) | verdict (stage 1 and 3) |
| TC-INT-008 | IF-002, IF-006, IF-007 | integration | 1 | N-2 step 0: reader skeleton: the stand-ins of the structure, requirement and behavior models | every requirement subject and every machine subject is a part of the structure model it belongs to | exact (stage 1) |
| TC-INT-009 | IF-002, REQ-RDR-010 | integration | 1 | N-2 step 1: real structure reader: `examples/thermostat_structure.pyoil`, `examples/snake.pyoil` and a model with a bad construct | unit types and parts equal the stand-in's; the problem is named after the member concerned | exact (stage 1) |
| TC-INT-010 | IF-006 | integration | 1 | N-2 step 2: real requirement reader: `examples/thermostat.pyoil` read by the real structure and requirement readers | they equal the requirement stand-in, and every subject is a part the structure reader found | exact (stage 1) |
| TC-INT-011 | IF-007 | integration | 1 | N-2 step 3: real behavior reader: `examples/snake.pyoil` and a machine whose subject is no part | the machines equal the behavior stand-in; one error names the machine and its line | exact (stage 1) |
| TC-INT-012 | IF-008 | integration | 1 | N-3 step 0: writer skeleton: stand-in blocks for structure, requirements and behavior and the replayed expected text | the collected blocks are in the order structure, behavior, requirements, each found in the replayed text | exact (stage 1) |
| TC-INT-013 | IF-002, IF-003 | integration | 1 | N-3 step 1: real structure writer: the structure stand-in of the thermostat | the text equals the expected file of the thermostat structure | exact (stage 1) |
| TC-INT-014 | IF-006, IF-008 | integration | 1 | N-3 step 2: real requirement writer: the requirement stand-in and its structure model | the requirement definitions come after the part definitions, as the blocks of the requirement writer, and each requirement prose gives a warning | exact (stage 1) |
| TC-INT-015 | IF-007, IF-008, REQ-WRT-003 | integration | 3 | N-3 step 3: real behavior writer: the Snake structure model with the behavior stand-in's machines | the text equals the expected file of the Snake model; the pilot accepts it | verdict (stage 1 and 3) |
| TC-CON-001 | REQ-SYN-065, REQ-LIB-041 | end-to-end | 1 | the drive: `Motor` with `speed: attribute[float]`, `Gearbox` with `input_speed: attribute[float]`, `Bound` with `motor: Motor = Motor()`, `gearbox: Gearbox = Gearbox()` and `bind(motor.speed, gearbox.input_speed)` | exit code 0 and no message; `Bound` holds one binding of the two speeds | exact (stage 1) |
| TC-CON-002 | REQ-SYN-066 | end-to-end | 1 | the drive, and `Shown` with `motor: Motor = Motor()` and `shown_speed: attribute[float] = motor.speed` | exit code 0 and no message; `shown_speed` is an attribute that equals `motor.speed` | exact (stage 1) |
| TC-CON-003 | REQ-SYN-067, REQ-SRD-133 | component | 1 | a part with `motor: Motor = Motor()` before the `bind`; variants: the member declared after the statement, a `Ref[Motor]` member, a `Many[Motor]` member, and `speed` inherited from a general type of `Motor` | the member before the statement and the inherited `speed` give an end with the member name; the three other variants give one error each, naming the end and its line | exact (stage 1) |
| TC-CON-004 | REQ-SYN-068 | end-to-end | 1 | the drive with one `motor: Motor` without a value and `bind(Motor.speed, gearbox.input_speed)` | exit code 0 and no message; the binding names `motor` | exact (stage 1) |
| TC-CON-005 | REQ-SYN-069 | end-to-end | 1 | `Box` with `reader: Conjugate[P] = P()`, `inner: Inner = Inner()` with `pipe: Conjugate[P]`, and `bind(reader, inner.pipe)`; a variant with `connect(reader, inner.pipe)`; a variant with `bind(own_speed, motor.speed)` for an own attribute | the first gives `bind reader = inner.pipe;`; the two variants end with exit code 1 and an error naming the end | exact (stage 1) |
| TC-CON-006 | REQ-SYN-070 | end-to-end | 1 | two models that differ only in `motor: Motor = Motor()` and `motor: Motor`, with no connection | the two results are the same, without a message | exact (stage 1) |
| TC-CON-007 | REQ-SYN-071 | end-to-end | 1 | two models that differ only in `reader: Conjugate[P] = P()` and `reader: Conjugate[P]` (also a port without `Conjugate`), with no connection | the two results are the same, without a message | exact (stage 1) |
| TC-CON-008 | REQ-SYN-072 | end-to-end | 1 | `VerificationSkill` defined on its own with port `reader`, used twice as `verifier: VerificationSkill = VerificationSkill()` and `second: ...`; nested part `ExploreSkill` with port `out_code`; `check = connect(ExploreSkill.out_code, verifier.reader)` | exit code 0; the result holds `interface check connect ExploreSkill.out_code to verifier.reader;` and no connection to `second` | exact (stage 1) |
| TC-CON-009 | REQ-SYN-073, REQ-LIB-042 | unit | 1 | the models of TC-CON-001, 002, 005 and 008 | no exception | exact (stage 1) |
| TC-CON-010 | REQ-SYN-074 | component | 2 | the models of TC-CON-001, 002, 005 and 008 | no finding | exact (stage 2) |
| TC-CON-011 | REQ-STR-044, REQ-SRD-131, REQ-SWR-068 | end-to-end | 1 | the drive of TC-CON-001, with a second `bind` of two ports after the first | `part def Bound` holds `bind motor.speed = gearbox.input_speed;` and then the second `bind`, in source order, names as written | exact (stage 1) |
| TC-CON-012 | REQ-STR-045, REQ-SRD-132, REQ-SWR-069 | end-to-end | 1 | the model of TC-CON-002 | `part def Shown` holds `attribute shown_speed : Real = motor.speed;` | exact (stage 1) |
| TC-CON-013 | REQ-STR-046 | end-to-end | 1 | `bind(Motor.speed, Gearbox.input_speed)`, `shown_speed: attribute[float] = Motor.speed` and `connect(ExploreSkill.out_code, VerificationSkill.reader)`, each class held by one member | the result names `motor.speed`, `gearbox.input_speed` and `verifier.reader`; `ExploreSkill`, a nested part, keeps its name | exact (stage 1) |
| TC-CON-014 | REQ-DGN-031 | end-to-end | 1 | the drive with `bind(motor.sped, gearbox.input_speed)`; variants with `engine.speed`, an unknown own port, and a value `= motor.sped` | the run ends with exit code 1, writes no output, and reports one error naming the end and its line | exact (stage 1) |
| TC-CON-015 | REQ-DGN-032 | end-to-end | 1 | `left: Motor = Motor()`, `right: Motor = Motor()` and `bind(Motor.speed, gearbox.input_speed)` | the run ends with exit code 1, writes no output, and reports one error at that line naming `left` and `right` | exact (stage 1) |
| TC-CON-016 | REQ-DGN-033 | end-to-end | 1 | `motor: Motor` without a value, named by `bind(motor.speed, ...)`; variants: named by a declared value and by `connect` | the run ends with exit code 1, writes no output, and reports one error at the line of the use that contains `motor: Motor = Motor()` | exact (stage 1) |
| TC-CON-017 | REQ-DGN-034 | end-to-end | 1 | `reader: Conjugate[P]` without a value and `bind(reader, inner.pipe)` | the run ends with exit code 1, writes no output, and reports one error at that line that contains `reader: Conjugate[P] = P()` | exact (stage 1) |
| TC-CON-018 | REQ-DGN-035 | end-to-end | 1 | bindings and declared values of: `str` with `float`; two unit types `Speed(float)` and `Mass(float)`; `int` with `float` bound; `Speed` with `float` bound; an `int` value into `float`; a `float` value into `int` | for `str`/`float`, `Speed`/`Mass` and `float` into `int` the run ends with exit code 1, writes no output, and reports one error naming both types | exact (stage 1) |
| TC-CON-019 | REQ-DGN-036 | end-to-end | 1 | ports of the definitions `P` and `Q`, both with one `Port[Out, float]`, joined by `bind` | the run ends with exit code 1, writes no output, and reports one error at that line naming `P` and `Q` | exact (stage 1) |
| TC-CON-020 | REQ-DGN-037 | end-to-end | 1 | `reader: Conjugate[P] = P()` bound to `inner.pipe: P`; the reverse conjugation as a second case | the run ends with exit code 1, writes no output, and reports one error at that line naming `reader` and `inner.pipe` | exact (stage 1) |
| TC-CON-021 | REQ-DGN-038 | end-to-end | 1 | `bind(motor.speed, inner.pipe)`, and the reverse order | the run ends with exit code 1, writes no output, and reports one error at that line naming both ends | exact (stage 1) |
| TC-CON-022 | REQ-DGN-039 | end-to-end | 1 | `x = bind(a, b)`; `bind(a)`; `bind(a, b, c)`; a `bind` at the top level of the file | the run ends with exit code 1, writes no output, and reports one error naming the statement and its line | exact (stage 1) |
| TC-CON-023 | REQ-DGN-040 | end-to-end | 1 | `motor: Motor = Gearbox()`; `motor: Motor = Motor(x=Gearbox())`; `p: P = Q()` | the run ends with exit code 1, writes no output, and reports one error at the line of the member naming it | exact (stage 1) |
| TC-CON-024 | REQ-SRD-134 | end-to-end | 1 | `bind(motor.speed, motor.speed)` | exit code 0, one warning naming the end and its line, and the binding is in the result | exact (stage 1) |
| TC-CON-025 | REQ-STR-044, REQ-SYN-072, REQ-DGN-044 | end-to-end | 1 | the statements of `validation/02-Parts Interconnection/2a-Parts Interconnection.sysml` (release 2026-09.1) that this goal can write: `bind fuelCmdPort = engine.fuelCmdPort;`, `bind shaftPort_d = differential.shaftPort_d;`, and the ends `engine.drivePwrPort to transmission.clutchPort` and `transmission.shaftPort_a to rearAxleAssembly.shaftPort_d`; a model with the parts and ports these need, under the names of the original | both `bind` lines stand in the result as in the original, and both `interface` lines join the same two ends in the same order; the run ends with exit code 0 and reports exactly two warnings, one for each interface, naming its two definitions | 0 differences (stage 1) |
| TC-CON-026 | REQ-DGN-042 | end-to-end | 1 | `own: Port[In, float]` and `bind(own, inner.pipe)`; the same with an own `@port` method | the run ends with exit code 1, writes no output, and reports one error at that line that names `own` and `PortDef` | exact (stage 1) |
| TC-CON-027 | REQ-DGN-036 | end-to-end | 1 | `A` with `r: Port[In, float]`, `q: Port[In, float]`, `s: Port[Out, str]`, members `a` and `b` of `A`; `bind(a.r, b.r)`, `bind(a.r, b.q)`, `bind(a.r, b.s)` | the first: exit code 0 and no message; the two others: exit code 1, no output, one error naming both ends | exact (stage 1) |
| TC-CON-028 | REQ-DGN-043 | end-to-end | 1 | a definition `P`; parts with ports `P` and `Conjugate[P]`; `connect` of two ports `P`, of two ports `Conjugate[P]`, and of one of each, each in a model of its own | the first two: exit code 1, no output, one error at that line naming both ends; the third: exit code 0 and no message | exact (stage 1) |
| TC-CON-029 | REQ-DGN-044 | end-to-end | 1 | definitions `P` and `Q`; `connect` of a port `P` and a port `Q`, and of a port `P` and a port `Conjugate[Q]` | each: exit code 0, the interface is written, one warning at that line naming both ends, `P` and `Q` | exact (stage 1) |
| TC-CON-030 | REQ-SRD-133 | end-to-end | 1 | `K` with an attribute `x`, `L` with a port `x`, and a `connect` of `a.x` with a fitting port; one model with `class A(K, L)`, one with `class A(L, K)` | the first: exit code 1, no output, an error at the line of the `connect` naming `a.x`; the second: exit code 0, the interface is written, only the warning of REQ-DGN-045 | exact (stage 1) |
| TC-CON-031 | REQ-SYN-076, REQ-SYN-077, REQ-SYN-078, REQ-LIB-043, REQ-SRD-135, REQ-SRD-136, REQ-SWR-070, REQ-SWR-071 | end-to-end | 1 | the example of A-88: a formula at a declaration, a named and an unnamed relation, and a method under `@assert_constraint`; it is translated, run in Python and read by the four tools | the four statements in source order, exit code 0, no message and no report | exact (stage 1) |
| TC-CON-032 | REQ-SRD-137 | end-to-end | 1 | a relation and a formula over members of a general class and of an inherited part; it is translated | exit code 0 and both statements written | exact (stage 1) |
| TC-CON-033 | REQ-DGN-046 | end-to-end | 1 | one model each with an unknown member, a path that ends at a part, and a path through a port; each is translated | one error at that line naming the member, and no output | exact (stage 1) |
| TC-CON-034 | REQ-DGN-047 | end-to-end | 1 | one model that compares a text with a number, and one that declares a `float` from a text; each is translated | one error at that line naming both, and no output | exact (stage 1) |
| TC-CON-035 | REQ-DGN-048 | end-to-end | 1 | an attribute `total` whose formula names `total`; it is translated | one error at that line naming `total` | exact (stage 1) |
| TC-CON-036 | REQ-DGN-049 | end-to-end | 1 | one model each: at module level, in a requirement, two arguments, no lambda, `Expression` as an argument of `bind`; each is translated | one error at that line, and no output | exact (stage 1) |
| TC-CON-037 | REQ-DGN-050 | end-to-end | 1 | building code that calls `assert_constraint`, and building code that calls `Expression`; the overlay runs | it stops at that line naming the call, and writes no file | exact (stage 1) |
| TC-CON-038 | REQ-STR-047 | end-to-end | 4 | `vehicle1` and `vehicle2` of `Derivation Constraints`, found in the fetched file, and the same written in the language; the model is translated and the pilot checks the result | both statements as in the original with `Real` for `MassValue`; the pilot reports no error and no warning | exact (stage 4) |
| TC-CON-039 | REQ-DGN-047 | end-to-end | 1 | one model each with a number as relation, a text as relation, a text plus a number, a number as condition, branches of two kinds, and `always` in an `Expression`, each beside the model without the fault; each is translated | one error at the line of the relation or the attribute and no output; the model without the fault translates without a message | exact (stage 1) |
| TC-CON-040 | REQ-SRD-080, REQ-SWR-049 | end-to-end | 4 | a method under `@assert_constraint` with a docstring; it is translated and the pilot checks the result | the `doc` inside the constraint before the formula, no message; the pilot reports no error and no warning | exact (stage 4) |
| TC-STR-048 | REQ-STR-048 | end-to-end | 4 (pilot part), 1 | a general part with an attribute, a part and a conjugable port; a derived part declaring each again (a smaller value, a derived part class, the port conjugated) | exit code 0, no message; the three members of the derived part begin `attribute :>> `, `part :>> `, `port :>> `; the pilot accepts it without a warning | exact |
| TC-STR-049 | REQ-STR-049 | end-to-end | 4 (pilot part), 1 | classes `A` and `B`, each with `m: attribute[float]`, and `class L(A, B)` declaring `m` again | exit code 0; `part def L` holds `attribute :>> A::m, B::m : Real default = 3.0;`; no warning from the translator or the pilot | exact |
| TC-STR-050 | REQ-STR-050 | end-to-end | 4 (pilot part), 1 | in one file a class with a number and a bound end; in a second file a subclass declaring the number again | the number is written `default =`, the bound end `=`; the pilot accepts both without a warning | exact |
| TC-STR-051 | REQ-STR-048 | end-to-end | 4 | the three models of TC-SWR-092 and the models of TC-SWR-093, TC-SWR-094 and TC-SWR-095 | the pilot accepts each result without an error or a warning | exact |
| TC-DGN-052 | REQ-DGN-052 | end-to-end | 1 | an attribute declared again as a port | exit code 1, no output, one error at the line of the new member naming the class, the member and the general class | exact |
| TC-DGN-053 | REQ-DGN-053 | end-to-end | 1 | one model each: a part with an unrelated class; a `float` attribute declared `str`; a port with another definition; a `float` declared `int` (which fits) | the first three end with exit code 1, no output, one error naming the member and both types; the fourth ends with exit code 0 and no message | exact |
| TC-DGN-054 | REQ-DGN-054 | end-to-end | 1 | a general part with an attribute bound to a part's value, and one with a formula; each declared again | exit code 1, no output, one error at the line naming the member and the general class | exact |
| TC-DGN-055 | REQ-DGN-055 | end-to-end | 1 | a named relation in the general part and a relation of the same name in the derived one | exit code 0; both relations are in the text; exactly one warning at the line of the second, naming it | exact |
| TC-SRD-138 | REQ-SRD-138 | contract | 1 | the model of the scenario | `replaces` as stated | exact |
| TC-SWR-091 | REQ-SWR-072 | contract | 1 | a built structure model | both forms of `:>>` | exact |
| TC-SWR-092 | REQ-SRD-138, REQ-SWR-072, REQ-SWR-043 | end-to-end | 1 | a class that redefines an inherited part under another name, and a class below it that declares the old name again: in one file, in two files, and with a mark | `part :>> G::e : F;`, `part :>> cars::G::e : F;` and `part y : F redefines G::e;`, no message | exact |
| TC-SWR-093 | REQ-SWR-043 | end-to-end | 1 | a class `Sport` that redefines an inherited part under another name, and a class `X` below it with a mark that names the class above: in one file, in two files with the class not imported, and with it imported | `part y : F redefines Car::engine;` in one file, and `part y : F redefines cars::Car::engine;` in two files, imported or not, no message | exact |
| TC-SWR-094 | REQ-SWR-043 | end-to-end | 1 | a class `X` with two general types, `Sport` (or `Car`) and an unrelated `Truck` that has its own `engine`, and a mark that names the member of `Car`: in one file, with the general types the other way round, without a renaming, in two files, and a diamond in which `Van(Car)` still hands `engine` down | `part y : F redefines Car::engine;` in one file, `part y : F redefines cars::Car::engine;` in two files, and `part y : F redefines engine;` in the diamond; exit code 0; the only message is the warning that `X` inherits `engine` twice (none in the diamond) | exact |
| TC-SWR-095 | REQ-SWR-043 | end-to-end | 1 | a class `Z` below `X(Truck, Car)` that redefined only the member of `Car` (`Z(X, Van)`, `X(Sport, Truck)` with `Z(X, Car)`, a class between, and over two files), and a class `X` whose general types or whose member are named like the class or the package in the mark (`Truck` with a member `Car`, with the general types in both orders, and with `Car` in another file and a member `cars`) | `part w : F redefines Car::engine;`, `part w : F redefines cars::Car::engine;`, `part y : F redefines $::m::Car::engine;` and `part y : F redefines $::cars::Car::engine;`; exit code 0; every message is a warning | exact |
| TC-DGN-051 | REQ-DGN-051 | end-to-end | 1 | a relation that is `True`, one that is `False`, and an `assert False` in the longer form; each is translated | the first: one error naming the relation and no output; the others: exit code 0 and one warning naming it | exact (stage 1) |

## Test cases of G-BEHAVIOR.DEMAND

All models use `class Clock(Part)` with `elapsed: attribute[float]`, `limit: attribute[float]` and `ringing: attribute[bool]` unless they say otherwise. Status: Approved.

| Test ID | Verifies | Level | Setup / inputs | Expected result | Limit / tolerance |
|---|---|---|---|---|---|
| TC-SYN-043 | REQ-SYN-043 | component | `@requirement(id="R1") def positive(c: Clock) -> bool: return c.limit > 0.0` | exit 0 and `requirement def <'R1'> positive` with `subject c : Clock;` and one `require constraint` holding `c.limit > 0.0` | exact (stage 1) |
| TC-SYN-044 | REQ-SYN-044 | component | a requirement class with `def constraint(self, c: Clock) -> bool: return c.limit > 0.0` and no `subject` | `subject c : Clock;` and the block `c.limit > 0.0` | exact (stage 1) |
| TC-SYN-045 | REQ-SYN-045 | component | a requirement class with `longest = 60.0` whose constraint returns `c.elapsed <= self.longest` | `attribute longest : Real default = 60.0;` and the block `c.elapsed <= longest` | exact (stage 1) |
| TC-SYN-046 | REQ-SYN-046 | component | class `Long` (id R1, `longest = 60.0`) and `class Short(Long)` (id R2, `longest = 5.0`) | `requirement def <'R2'> Short :> Long` with `attribute :>> longest default = 5.0;` | exact (stage 1) |
| TC-SYN-047 | REQ-SYN-047 | component | a constraint with `assert c.limit > 0.0` and then `return True` | one `require constraint` holding `c.limit > 0.0` | exact (stage 1) |
| TC-SYN-048 | REQ-SYN-048 | component | a constraint `return c.elapsed < c.limit if c.ringing else c.elapsed >= 0.0` | the block `if c.ringing ? c.elapsed < c.limit else c.elapsed >= 0.0` | exact (stage 1) |
| TC-SYN-049 | REQ-SYN-049 | component | a constraint with `late: bool = c.elapsed > c.limit` and then `assert not late` | the block `not (c.elapsed > c.limit)` | exact (stage 1) |
| TC-SYN-050 | REQ-SYN-050 | component | the same condition once as `p` and once as `always(p)` | the two blocks are equal | exact (stage 1) |
| TC-SYN-075 | REQ-SYN-075 | component | a class `G` with `mass: attribute[float]` and a class `A(G)`; one model with a constraint `a.mass < 1.0`, one with a guard that returns `a.mass < 1.0`, and one with a constraint on `a.weight`, which no class declares | the first two: exit code 0, the constraint holds `a.mass < 1.0`, the guard the same condition on the subject reference of the machine; the third: exit code 1, no output, one error at that line naming `weight` | exact (stage 1) |
| TC-SYN-061 | REQ-SYN-061 | component | a requirement function `limit_is_positive` with the docstring `The limit is above zero.` | the definition has the name `limit_is_positive` and `doc /* The limit is above zero. */` | exact (stage 1) |
| TC-SYN-062 | REQ-SYN-062 | component | a top-level function `third` decorated with `unsafe` next to a part and a requirement | one warning naming `third` and its line, saying unsafe code remains | exact (stage 1) |
| TC-SYN-063 | REQ-SYN-063 | component | values `one_day: float = 24 * 60 * 60` and `strict = 1 < 2 and not False` | `default = 86400.0` with type `Real` and `default = true` with type `Boolean` | exact (stage 1) |
| TC-RQT-006 | REQ-RQT-006 | component | a constraint with `assert c.limit > 0.0`, `assert c.elapsed >= 0.0` and `return True` | two `require constraint` blocks, in source order, one condition each | exact (stage 1) |
| TC-RQT-007 | REQ-RQT-007 | component | `assert c.elapsed >= 0.0 if c.limit > 0.0 else c.ringing` | the block `if c.limit > 0.0 ? c.elapsed >= 0.0 else c.ringing` | exact (stage 1) |
| TC-RQT-008 | REQ-RQT-008 | component | `Long` with `longest = 60.0`, `Short(Long)` with `longest = 5.0` and a new `pause = 2.0` | `Short :> Long` with `attribute :>> longest default = 5.0;` and `attribute pause : Real default = 2.0;` | exact (stage 4) |
| TC-DGN-008 | REQ-DGN-008 | component | requirement class `NoEnding` whose constraint ends with an `assert` | one error naming `NoEnding` and the line of the constraint function | exact (stage 1) |
| TC-DGN-009 | REQ-DGN-009 | component | a constraint with a `for` loop, and one that assigns the local name `late` twice | one error each, naming the statement and its line | exact (stage 1) |
| TC-DGN-010 | REQ-DGN-010 | component | a constraint that is only `return True`, and one with `assert (c.ringing, c.ringing)` | one error each, naming the line | exact (stage 1) |
| TC-DGN-011 | REQ-DGN-011 | component | `subject = Clock` and a constraint parameter annotated `Lamp`; `subject = Lamp` in a version of a requirement on `Clock`; counter case: `subject = Clock` in that version | one error each for the first two, naming `Clock` and `Lamp`; no problem for the counter case | exact (stage 1) |
| TC-DGN-012 | REQ-DGN-012 | component | a value `longest` and a constraint using `self.longets` | one error naming `longets` and its line | exact (stage 1) |
| TC-DGN-017 | REQ-DGN-017 | component | `return c.limit > 0.0 if c.ringing else False`, and `return c.limit > 0.0`; a written False beside an error of the same requirement, and beside an error of another one | a warning naming the first requirement and its line, none for the second; the error alone in the first case, the warning and the error in the second | exact (stage 1) |
| TC-DGN-018 | REQ-DGN-018 | component | `class Short(Long)` without a `requirement` decorator | one error naming `Short` | exact (stage 1) |
| TC-DGN-019 | REQ-DGN-019 | component | a version that defines `constraint` | one error naming the class and the line | exact (stage 1) |
| TC-DGN-020 | REQ-DGN-020 | component | a top-level function `half` without a mark | one warning naming `half` and its line, saying it is left out | exact (stage 1) |
| TC-DGN-021 | REQ-DGN-021 | component | `assert c.limit > 0.0, "limit"` | one error naming the line | exact (stage 1) |
| TC-DGN-022 | REQ-DGN-022 | component | each of the values `base * 2`, `math.sqrt(2.0)`, `2 ** 10`, `1 / 0`, `-True`, `1 or 2` and `not 5` | one error each, naming the value and its line | exact (stage 1) |
| TC-DGN-023 | REQ-DGN-023 | component | a value `c = 3.0` in a requirement whose constraint takes `c: Clock`, and in a version of it | one error each, naming `c` and the line | exact (stage 1) |
| TC-DGN-024 | REQ-DGN-024 | component | a base with `count = 3` and `longest = 60.0`; a version with `count = 4.5`, one with `count = True`, one with `longest = 5` | an error naming `count` and its line for the first two | exact (stage 1) |
| TC-DGN-025 | REQ-DGN-025 | component | `x = 1.0` and `x = 2.0` in one requirement, and the same in a version | one error each, naming `x` and the line of the second one | exact (stage 1) |
| TC-DGN-026 | REQ-DGN-026 | component | a base with `longest = 60.0`; a version with `longets = 5.0`, and one with `longest = 5.0`; a new value beside an error in the same version, and beside an error of another requirement | one warning naming `longets` and its line, none for `longest`; the error alone in the first case, the warning and the error in the second | exact (stage 1) |
| TC-DGN-027 | REQ-DGN-027 | component | `class Short(Long, Second)`, with `Second` another requirement, `class Short(Long, Part)` and `class Short(Long, Undefined)` | one error each, naming `Short` and the further base | exact (stage 1) |
| TC-DGN-028 | REQ-DGN-028 | component | a local name `late` that nothing reads: in a constraint method, before a single return, in a requirement function, and one that reads another local name; counter cases: `late` asserted, as the condition of an `if`, read through another name, returned, and inside `always(...)` | one warning naming `late` and its line; no message for the counter cases | exact (stage 1) |
| TC-DGN-029 | REQ-DGN-029 | component | local names that each use the one before twice, 14 of them, in a constraint method and in a requirement function; 60 of them; asserts with 10001 parts; a lambda with 12 nested chained comparisons; counter cases: 13 such names (8193 parts) and asserts with exactly 10000 parts | one error at the constraint naming the requirement, the limit 10000, `--max-parts` and `limits`, and nothing is written; no message for the counter cases | exact (stage 1) |
| TC-TRN-019 | REQ-TRN-009 | component | a constraint of 16385 parts; the limits 16385 and 16384 as option, in the file, and both together; the same constraint in an imported file, with the limit raised in one of the two files | written with 16385, with 16384 an error naming it; the option goes before the file; only the limit of the file with the constraint counts | exact (stage 1) |
| TC-TRN-020 | REQ-TRN-010, REQ-TRN-011 | component | 400 local names that each add 1 to the one before; the recursion limit 20000 as option, in the file, and against 1000 in the other; the 400 names and a sum of 1000 terms in an imported file, and the names in a named file that imports another; a sum of 1000 terms with the recursion limit 20000 in the same file | without a limit exit code 2 and a message naming the file, the limit, the option and `limits`; with 20000 it is written with its 399 additions; the option goes before the file; the message names the file with the names; for the imported one also the named file as the place for `limits`; the sum is written without a message | exact (stage 1) |
| TC-TRN-021 | REQ-TRN-012 | component | a sum of 200000 terms, and a number with 200000 signs; counter cases: 201 nested parentheses and 100 levels of indentation | exit code 2 and a message that names the file and the parser of Python, but no option; the counter cases are syntax errors with a line, exit code 1 | exact (stage 1) |
| TC-TRN-022 | REQ-TRN-013 | component | each option without a value and with a value that is no whole number, `--max-parts 0`, `--recursion-limit 999`, and `--max-parts` twice; counter case: `--max-parts 3 --recursion-limit 1000` for a constraint of 3 parts; 2147483647 and 2147483648 for both options | exit code 2 and the usage with both options; the counter case is written; 2147483647 is accepted, 2147483648 gives the usage | exact (stage 1) |
| TC-SYN-064 | REQ-SYN-064 | component | a model with `so.limits(...)` below its imports: each setting alone, both, and the imported name `limits` | no message, and the same result as without the call | exact (stage 1) |
| TC-DGN-030 | REQ-DGN-030 | component | a call of `limits` a second time and below a definition; without an argument, without a keyword, with an unknown keyword, 0 parts, recursion 999, a bool, a float and an expression; a setting twice; a value of 2147483648; counter cases: a call that sets 1 part inside an `if`, in an assignment, in a function, in a part and in a constraint | one error at the line of the call that names `limits` and what is wrong with it, and nothing is written; for these too one error at the line of the call; a counter case gives the one message of its place, none of `limits`, and no limit | exact (stage 1) |
| TC-DGN-041 | REQ-DGN-041 | component | a requirement function, with and without code that builds a part; a method `constraint` with a value, and a version of it; counter cases: a class with a lambda, and a requirement function in an imported file | one error that names the class or function and its line, exit code 1, and no file; the counter cases are written | exact (stage 1) |
| TC-DGN-045 | REQ-DGN-045 | component | classes `K` and `L`, each with an attribute `x`; `class A(K, L)`; and the same model with `x` also declared in `A` | both: exit code 0; the first: exactly one warning, at the line of `class A`, naming `A`, `x`, `K` and `L`; the second: no message | exact (stage 1) |
| TC-LIB-040 | REQ-LIB-040 | component | calls with each setting and with both; `max_part=20000`, `recursion="5000"` and `20000` without a keyword | no complaint about the first three; an error at the line of each of the others | exact (stage 1) |
| TC-IFC-009 | IF-006 | contract | a model with a requirement of two asserts (one `always`), a value, and a version of it | `conditions` holds two `Condition` in source order with their `always` and line, `values` one `RequirementValue`, and `base` the name of the base | exact (stage 1) |
| TC-RQR-055 | REQ-RQR-055 | unit | requirement functions with two parameters, with a default, with `-> int`, and with a type parameter `[T]` | one error each, naming the function | exact (stage 1) |
| TC-RQR-057 | REQ-RQR-057 | unit | `longest: float = 60`, and `longest = 5` in a version of it | both values are the float 60.0 and 5.0 | exact (stage 1) |
| TC-WRT-015 | REQ-WRT-015 | component | a model with two conditions, a conditional inside `not`, values and a version of a version | the pilot accepts the result | exact (stage 4) |
| TC-RQW-024 | REQ-RQW-024 | unit | a requirement with the value `portions = 1` | one error naming `portions` | exact (stage 1) |
| TC-LIB-038 | REQ-LIB-038 | component | a model file using the forms of SYN-043 to SYN-046 | neither reports a finding | exact (stage 2) |
| TC-LIB-039 | REQ-LIB-039 | component | a requirement function and a method that use `c.limt` for `c.limit` | it reports `limt` at both lines | exact (stage 2) |

## Test cases of G-IMPORT.PAIR

| Test ID | Verifies | Level | Stage | Setup / inputs | Expected result | Limit / tolerance |
|---|---|---|---|---|---|---|
| TC-IMP-001 | REQ-IMP-001 | end-to-end | 1 | `engine.pyoil` with the class `Engine`, `car.pyoil` with `from engine import Engine` and `motor: Engine` in `Car`; `car.pyoil` is translated | exit code 0 and `part motor : Engine;` in the result of the car | exact (stage 1) |
| TC-IMP-002 | REQ-IMP-002 | end-to-end | 1 | `parts.pyoil` with a part class, an attribute definition, a port definition and a unit type, and a model that imports and uses each; the model is translated | exit code 0, no message, and each use is in the result | exact (stage 1) |
| TC-IMP-003 | REQ-IMP-003 | end-to-end | 1 | a model that imports `Engine` and `Kilowatt` from `engine`; it is translated | the result has exactly one line `private import engine::Engine;` and one line `private import engine::Kilowatt;` | exact (stage 1) |
| TC-IMP-004 | REQ-IMP-004 | end-to-end | 1 | the example pair (`examples/import_pair/singly`); `car.pyoil` is translated with `-o` | `part def Engine` is in `engine.sysml` once and in `car.sysml` not at all | exact (stage 1) |
| TC-IMP-005 | REQ-IMP-005 | end-to-end | 1 | `car` imports `gearbox`, `gearbox` imports `engine`; the folder `out` holds an old `engine.sysml`; `car.pyoil` is translated with `-o out/vehicle.sysml` | `out` holds `vehicle.sysml`, `gearbox.sysml` and a new `engine.sysml`, and nothing else | exact (stage 1) |
| TC-IMP-006 | REQ-IMP-006 | end-to-end | 1 | the example pair (`examples/import_pair/singly`); `car.pyoil` is translated without `-o` | the standard output holds only `package car`, the error output has a note naming `engine.pyoil`, and no file is written | exact (stage 1) |
| TC-IMP-007 | REQ-IMP-007 | end-to-end | 1 | `car.pyoil` imports `engine`; the only `engine.pyoil` lies in the folder `elsewhere` below it and is no valid Python; the command runs once in the folder of the car and once in `elsewhere`; `car.pyoil` is translated | both runs report that `engine.pyoil` was not found, and none reports a syntax error | exact (stage 1) |
| TC-IMP-008 | REQ-IMP-008 | end-to-end | 1 | `car.pyoil` with `from engine import Engine` in line 3 and no `engine.pyoil`; the same model with `import os` instead; each is translated | the first: exit code 1 and an error at line 3 naming `engine.pyoil`; the second: exit code 0 and a warning naming `os` | exact (stage 1) |
| TC-IMP-009 | REQ-IMP-009 | end-to-end | 1 | `engine.pyoil` with `Engine`, a class `Valve` inside it and an action `Start`; one model each that imports `Motor`, `Valve` and `Start`; each is translated | one error at the line of the import naming the module and the name; the message for `Motor` lists `Engine`, the one for `Valve` names the class `Engine`, the one for `Start` says that this kind cannot be imported | exact (stage 1) |
| TC-IMP-010 | REQ-IMP-010 | end-to-end | 1 | a cycle of `car` and `engine`; a cycle of three files; a file that imports itself; each is translated | exit code 1, and one error names every file of the cycle with the line of its import | exact (stage 1) |
| TC-IMP-011 | REQ-IMP-011 | end-to-end | 1 | one model with `from my-engine import Engine` beside a file `my-engine.pyoil`, one with `from class import Engine`; each is translated | an error at that line naming `my-engine` or `class`, and the allowed characters | exact (stage 1) |
| TC-IMP-012 | REQ-IMP-012 | end-to-end | 1 | `cars.pyoil` and `boats.pyoil`, both with a class `Engine`; one model imports `Engine` from both, another imports it twice from `cars`; each is translated | the first: exit code 1 and an error at the second import naming `Engine`, `cars` and `boats`; the second: exit code 0 | exact (stage 1) |
| TC-IMP-013 | REQ-IMP-013 | end-to-end | 1 | `from engine import Engine`, and in one model `engine = Engine()`, in another `class engine(Part)`, in a third a requirement function `engine`, in a fourth a requirement with the id `engine`; each is translated | an error at the line of the usage, the class or the requirement naming `engine` | exact (stage 1) |
| TC-IMP-014 | REQ-IMP-014 | end-to-end | 1 | one model each with `from engine import *`, `from engine import Engine as E`, `from parts.engine import Engine` and `from .engine import Engine`; each is translated | exit code 1 and an error at that line with the words `not supported yet` | exact (stage 1) |
| TC-IMP-015 | REQ-IMP-015 | end-to-end | 1 | `car` imports `gearbox` in line 2, `gearbox` imports `engine` in line 4; `engine.pyoil` has in one set a missing import and in the other an attribute of an unknown type; `car.pyoil` is translated | the error names `engine.pyoil` and its line, and the messages name `gearbox.pyoil` line 4 and `car.pyoil` line 2 | exact (stage 1) |
| TC-IMP-016 | REQ-IMP-016 | end-to-end | 1 | a correct `engine.pyoil` with a faulty `car.pyoil`; a correct `car.pyoil` with a faulty `engine.pyoil`; the output folder holds an old `car.sysml`; each is translated with `-o` | exit code 1, no new file, and the old `car.sysml` is unchanged | exact (stage 1) |
| TC-IMP-017 | REQ-IMP-017 | end-to-end | 1 | `from engine import Engine`, and a class `Engine` in the same file, once above and once below its use; the same import with a requirement function `Engine`, and with a requirement with the id `Engine`; each is translated | one error at the line of the class or the requirement naming `Engine` and `engine` | exact (stage 1) |
| TC-IMP-018 | REQ-IMP-018 | end-to-end | 1 | the three files of FB-01: `X` derives from `B` of `right`, whose `Base` has no `eng`; `redefines(Base.eng)` names the `Base` of `left`; `top.pyoil` is translated | exit code 1 and an error at the line of `eng` naming it, no output | exact (stage 1) |
| TC-IMP-019 | REQ-IMP-019 | end-to-end | 1 | `left` with `Root` (member `eng`) and a class `Mid`; `right` with another `Mid(Root)` and `B(Mid)`; `top` imports `Root`, `Mid` and `B` and has `redefines(Root.eng)` in `X(B)`; `top.pyoil` is translated | exit code 0 and `redefines eng` in `X` | exact (stage 1) |
| TC-IMP-020 | REQ-IMP-020 | end-to-end | 1 | `cars` with `Engine` (`power`) and `Car`, `boats` with `Engine` (`mass`) and `Boat`; models with `c.engine.power` and with `c.engine.mass`, each in a constraint and in a guard, each with both orders of the imports; each is translated | `power`: exit code 0 and the path in the result; `mass`: exit code 1 and an error at its line naming `mass` | exact (stage 1) |
| TC-IMP-021 | REQ-IMP-021 | end-to-end | 1 | `car` imports `gearbox` and `engine`, `gearbox` imports `engine`; the speeds of the engine and of the gearbox have the unit type `Rpm` of `engine`, and the car binds them; `car.pyoil` is translated with `-o` | exit code 0, no message about types, and one `engine.sysml` | exact (stage 1) |
| TC-IMP-022 | REQ-IMP-022 | end-to-end | 1 | copies of the example pair in `a` and in `other place`; both are translated, once from inside the folder and once with the full path | all results of the same name are equal byte for byte | exact (stage 1) |
| TC-IMP-023 | REQ-IMP-023 | component | 1 | the three results of `car`, `gearbox` and `engine`, given in every order; a stand-in for the pilot that records its input; they are checked together | one session, and every file comes after those it imports | exact (stage 1) |
| TC-IMP-024 | REQ-IMP-024 | component | 1 | a stand-in for the pilot that accepts `engine.sysml` and rejects `car.sysml`; both are checked together | one line `ACCEPTED` for `engine.sysml` and one `REJECTED` for `car.sysml`, and the exit code of a rejected file | exact (stage 1) |
| TC-IMP-025 | REQ-IMP-022 | end-to-end | 4 | the example pair; it is translated on the host and in the development container | all results are equal byte for byte | exact (stage 4) |
| TC-IMP-026 | REQ-IMP-003, REQ-IMP-019, REQ-IMP-023 | end-to-end | 4 | the example pair and the three files of TC-IMP-019, each with a golden file written by hand; they are translated and checked together by the pilot | every result equals its golden file, and the pilot accepts each file without an error; `car.sysml` checked alone is rejected | exact (stage 4) |
| TC-IMP-027 | REQ-IMP-025 | end-to-end | 1 | `cars.pyoil` with `Engine` and `Car`; one model each that has only `from cars import Car` and uses `Engine` as the parameter of a requirement function, as the subject of a requirement class, as the subject of a state machine, as the type of a member and as a base class; the same five models with `from cars import Car, Engine`; each is translated | the first five: exit code 1, one error at the line of the use naming `Engine`, no output; the other five: exit code 0; a model with only `from cars import Car` and the path `c.engine.power` is translated without an error | exact (stage 1) |
| TC-IMP-028 | REQ-IMP-026 | end-to-end | 1 | one model each with `import os.path` and `from collections.abc import Sequence` in line 3; each is translated | exit code 1, one error at line 3 naming the module and the overlay, no result file | exact (stage 1) |

## Test cases of G-BEHAVIOR.EFFECT

Draft. Every check translates a small model by the command, as TC-IMP does, and looks at the exit code, the text and the files. The step files of `prototype/effect/` are the base of the models. Faults are always translated with `-o`, so that "no file is written" can be seen.

| Test ID | Verifies | Level | Stage | Setup / inputs | Expected result | Limit / tolerance |
|---|---|---|---|---|---|---|
| TC-EFF-001 | REQ-EFF-001 | end-to-end | 1 | the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`) and in `Pomodoro` `@effect def close(self) -> None` that sets `self.rounds = 0`; it is translated | exit code 0 and `action close` stands inside `part def Pomodoro`, with `assign rounds := 0;` in it | exact (stage 1) |
| TC-EFF-002 | REQ-EFF-002 | end-to-end | 1 | the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`) and `class Session(StateMachine)` with `subject = Pomodoro` and `@effect def close(self, p: Pomodoro)` that sets `p.rounds = 0`; it is translated | exit code 0; `action close` stands inside `state def Session` with the line `inout ref part p : Pomodoro;`, and no `action def close` is written | exact (stage 1) |
| TC-EFF-003 | REQ-EFF-003 | end-to-end | 1 | the model of TC-EFF-002 with `@staticmethod @effect def close(p: Pomodoro)`; it is translated | exit code 0 and the text of `state def Session` equals the one of TC-EFF-002 | exact (stage 1) |
| TC-EFF-004 | REQ-EFF-004 | end-to-end | 1 | the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`) and a `Session` machine with `count: attribute[int] = 0` and a step `@effect def tick(self, p: Pomodoro)` with `self.count += 1`; it is translated | exit code 0; `state def Session` holds `attribute count : Integer default := 0;` and `action tick` holds `assign count := count + 1;` | exact (stage 1) |
| TC-EFF-005 | REQ-EFF-005 | end-to-end | 1 | the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`) and a step that sets `self.current.status = Status.CLOSED` and then `self.current = None`; then the same step with the two lines swapped; each is translated | each result holds the two `assign` lines in the order of its source, and the two results differ | exact (stage 1) |
| TC-EFF-006 | REQ-EFF-006 | end-to-end | 1 | the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`) and a step that assigns only `self.rounds`; it is translated | `action` of the step holds exactly one `assign`, and neither `title`, `status` nor `current` is named in it | exact (stage 1) |
| TC-EFF-007 | REQ-EFF-007 | end-to-end | 1 | the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`); it is translated | `attribute rounds : Integer default := 0;` and `attribute status : Status default := Status::OPEN;` are in the result, and the text `default =` is not | exact (stage 1) |
| TC-EFF-008 | REQ-EFF-008 | end-to-end | 1 | a part with `limit: attribute[int]` and a step that sets `self.limit = 5`; it is translated | exit code 0; `attribute limit : Integer;` has no `default` and the step holds `assign limit := 5;` | exact (stage 1) |
| TC-EFF-009 | REQ-EFF-009 | end-to-end | 1 | the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`) and the step `close` with `assert self.current is not None` before its changes; it is translated | exit code 0; the first element of `action close` is `action needs { assert constraint { current != null } }` | exact (stage 1) |
| TC-EFF-010 | REQ-EFF-010 | end-to-end | 1 | a step with `assert self.rounds >= 0` and `assert self.rounds < 10` before its changes; it is translated, and the result is checked with the pilot | one `action needs` holds both `assert constraint` elements in this order, and the pilot reports 0 errors (prototype test open: round 09 tried one) | exact (stage 1) |
| TC-EFF-011 | REQ-EFF-011 | end-to-end | 1 | a step with no `assert`; it is translated | `needs` is not in the result | exact (stage 1) |
| TC-EFF-012 | REQ-EFF-012 | end-to-end | 1 | the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`), a machine `Session` with a transition, and a step with `assert self.rounds > 0`; it is translated | the condition `rounds > 0` is in the result once, inside the step, and not in any transition | exact (stage 1) |
| TC-EFF-013 | REQ-EFF-013 | end-to-end | 1 | one step per form: a comparison, `and`, `or`, `not`, `is None`, `is Status.OPEN`, `if a: assert b`; each is translated | exit code 0 for each, and the result holds the condition of the form | exact (stage 1) |
| TC-EFF-014 | REQ-EFF-014 | end-to-end | 1 | a step with `assert self.title.upper() == "A"`, translated with `-o out.sysml`; it is translated | exit code not 0; the message names the file, the line and the form (a call); `out.sysml` is not written | exact (stage 1) |
| TC-EFF-015 | REQ-EFF-015 | end-to-end | 1 | a step that sets `self.rounds = 0` and then has `assert self.rounds == 0`, translated with `-o out.sysml`; it is translated | exit code not 0; the message names the file and the line of the `assert`; `out.sysml` is not written | exact (stage 1) |
| TC-EFF-016 | REQ-EFF-016 | end-to-end | 1 | a part with `@effect def set(self, time: int)` and `@effect def go(self, time: int)` that calls `self.set(time)`; it is translated | exit code 0 and `action go` holds a line that starts `then perform action` and contains `references` and `set` | exact (stage 1) |
| TC-EFF-017 | REQ-EFF-017 | end-to-end | 1 | the model of TC-EFF-016; it is translated | the line of the call holds `in time = go::time;` | exact (stage 1) |
| TC-EFF-018 | REQ-EFF-018 | end-to-end | 1 | a step `go` that sets `self.rounds = 1`, then `if self.rounds > 0:` calls `self.set(3)`, then sets `self.rounds = 2`; it is translated and checked with the pilot | the call stands inside the `if` branch, between the two `assign` lines, and the pilot reports 0 errors (prototype test open: round 09 tried no call in an `if`) | exact (stage 1) |
| TC-EFF-019 | REQ-EFF-019 | end-to-end | 1 | a step `set` with an `assert`, and a step `go` without one that calls `set`; it is translated | `action go` holds no `needs`; `needs` stands once, in `action set` | exact (stage 1) |
| TC-EFF-020 | REQ-EFF-020 | end-to-end | 1 | three models: `a` calls `a`; `a` calls `b` and `b` calls `a`; `a` calls `b`, `b` calls `c`, `c` calls `a`; translated with `-o`; each is translated | each: exit code not 0; the message names every step of the circle, the file and the line; no file is written | exact (stage 1) |
| TC-EFF-021 | REQ-EFF-021 | end-to-end | 1 | two steps, one that calls `len(self.title)` and one that calls a helper function of the model; translated with `-o`; each is translated | each: exit code not 0; the message names the call, the file and the line, and a goal or the overlay; no file is written | exact (stage 1) |
| TC-EFF-022 | REQ-EFF-022 | end-to-end | 1 | a part with a `@property remaining` and a step with `assert self.remaining > 0`; it is translated | exit code 0; the result holds `remaining > 0` and no `perform` | exact (stage 1) |
| TC-EFF-023 | REQ-EFF-023 | end-to-end | 1 | `class Status(Enum)` with `OPEN = "active"` and `CLOSED = "inactive"`; it is translated and checked with the pilot | `enum def Status :> String {` holds `enum OPEN = "active";` and `enum CLOSED = "inactive";` in this order; the pilot reports 0 errors | exact (stage 1) |
| TC-EFF-024 | REQ-EFF-024 | end-to-end | 1 | `class Level(IntEnum)` with `LOW = 1` and `HIGH = 2`; it is translated and checked with the pilot | `enum def Level :> Integer {` holds `enum LOW = 1;` and `enum HIGH = 2;`; the pilot reports 0 errors | exact (stage 1) |
| TC-EFF-025 | REQ-EFF-025 | end-to-end | 1 | `class Mode(Enum)` with `A = auto()` and `B = auto()`; it is translated | `enum def Mode {` holds `enum A;` and `enum B;`, and no `:>` and no value | exact (stage 1) |
| TC-EFF-026 | REQ-EFF-026 | end-to-end | 1 | one model each with `Enum`, `StrEnum` and `IntEnum`; each is translated | exit code 0 and one `enum def` for each | exact (stage 1) |
| TC-EFF-027 | REQ-EFF-027 | end-to-end | 1 | a `Status` with a docstring `"""State of a task."""`; it is translated | `enum def Status` holds `doc /* State of a task. */` | exact (stage 1) |
| TC-EFF-028 | REQ-EFF-028 | end-to-end | 1 | three models: a `Flag`, an `IntFlag`, and an `Enum` with a method; translated with `-o`; each is translated | each: exit code not 0; the message names the file, the line and the form; no file is written | exact (stage 1) |
| TC-EFF-029 | REQ-EFF-029 | end-to-end | 1 | three models: an `Enum` with a text and a number, one with `B = A.value + 1`, one with two members of value 1; translated with `-o`; each is translated | each: exit code not 0; the message names the file, the line and the member; no file is written | exact (stage 1) |
| TC-EFF-030 | REQ-EFF-030 | end-to-end | 1 | the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`) with `status: attribute[Status] = Status.CLOSED`; it is translated | `attribute status : Status default := Status::CLOSED;` | exact (stage 1) |
| TC-EFF-031 | REQ-EFF-031 | end-to-end | 1 | a part with `status: attribute[Status] = 42`, and one with a member of another `Enum`; translated with `-o`; each is translated | each: exit code not 0; the message names the file and the line; no file is written | exact (stage 1) |
| TC-EFF-032 | REQ-EFF-032 | end-to-end | 1 | two steps, one with `assert self.status is Status.OPEN`, one with `assert self.status == Status.OPEN`; each is translated | both results hold `status == Status::OPEN` and no other comparison | exact (stage 1) |
| TC-EFF-033 | REQ-EFF-033 | end-to-end | 1 | a part with `limit` and `rounds` and `@property def remaining(self) -> int: return self.limit - self.rounds`; it is translated and checked with the pilot | `attribute remaining : Integer = limit - rounds;` (with `=`, not `:=`); the pilot reports 0 errors | exact (stage 1) |
| TC-EFF-034 | REQ-EFF-034 | end-to-end | 1 | a `@property` without a return type, translated with `-o`; it is translated | exit code not 0; the message names the file, the line and the method; no file is written | exact (stage 1) |
| TC-EFF-035 | REQ-EFF-035 | end-to-end | 1 | a getter with a docstring and `return self.limit if self.limit > 0 else 1`; it is translated | exit code 0 and the conditional expression is in the attribute | exact (stage 1) |
| TC-EFF-036 | REQ-EFF-036 | end-to-end | 1 | three getters: with a local variable, with a `for` loop, with two `return` statements; translated with `-o`; each is translated | each: exit code not 0; the message names the file, the line and the form; no file is written | exact (stage 1) |
| TC-EFF-037 | REQ-EFF-037 | end-to-end | 1 | three steps: one assigns to a `@property`, one to a calculated attribute, one to a bound end; translated with `-o`; each is translated | each: exit code not 0; the message names the file, the line and the value; no file is written | exact (stage 1) |
| TC-EFF-038 | REQ-EFF-038 | end-to-end | 1 | a part with `table: attribute[dict[str, int]]`, translated with `-o`; it is translated | exit code not 0; the message names the file, the line, the kind and the overlay; no file is written | exact (stage 1) |
| TC-EFF-039 | REQ-EFF-039 | end-to-end | 1 | one model with a method of each mark in the place where it belongs: `@effect`, `@property`, `@port`, `@assert_constraint` in a part; `@transition`, `@on_entry`, `@on_exit` in a machine; it is translated | exit code 0 and no message that a function is not read | exact (stage 1) |
| TC-EFF-040 | REQ-EFF-040 | end-to-end | 1 | three models: an unmarked method in a part, in a state, in a machine; translated with `-o`; each is translated | each: exit code not 0; the message names the file, the line and the function; no file is written | exact (stage 1) |
| TC-EFF-041 | REQ-EFF-041 | end-to-end | 1 | the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`) and a step with `self.rounds += 1`, `self.rounds -= 1`, `self.rounds *= 2`, `self.current = None` and `self.current.status = Status.CLOSED`; it is translated | exit code 0 and one `assign` for each change | exact (stage 1) |
| TC-EFF-042 | REQ-EFF-042 | end-to-end | 1 | a step with a docstring, an `assert`, `if`/`elif`/`else`, a call of an `@effect` step and `pass`; it is translated | exit code 0 and each form is in the result (`pass` writes nothing) | exact (stage 1) |
| TC-EFF-043 | REQ-EFF-043 | end-to-end | 1 | one step each with `for`, `while`, a local variable, `try`, `with`, `return 1`, `del`, `lambda`, a comprehension and an assignment to a parameter; translated with `-o`; each is translated | each: exit code not 0; the message names the file, the line and the form; no file is written | exact (stage 1) |
| TC-EFF-044 | REQ-EFF-044 | end-to-end | 1 | the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`) and a step with a member to `status`, a whole number to a decimal value, `None` to `current` and a `Task` to `current`; it is translated | exit code 0 for all four | exact (stage 1) |
| TC-EFF-045 | REQ-EFF-045 | end-to-end | 1 | the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`) and four steps: a text to `rounds`, a member of another `Enum` to `status`, `None` to a value that cannot be missing, a `Pomodoro` to `current`; translated with `-o`; each is translated | each: exit code not 0; the message names the file, the line, the value and the kind that is needed; no file is written | exact (stage 1) |
| TC-EFF-046 | REQ-EFF-046 | end-to-end | 1 | the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`) and a step `def mark(self, s: Status)` that sets `self.current.status = s`; it is translated | exit code 0 and `action mark` holds `in attribute s : Status;` | exact (stage 1) |
| TC-EFF-047 | REQ-EFF-001, REQ-EFF-016, REQ-EFF-017, REQ-EFF-023, REQ-EFF-033 | integration (pilot) | 2 | the models `close_method`, `close_function` and `close_machine` of `prototype/effect`, one with a call, a start value redefined by a subclass, a fixed choice with texts and with numbers, and a getter; each is translated, compared with its golden file, and checked with the pilot; the names are resolved with the dump of the pilot | each result equals its golden file; the pilot reports 0 errors; every checked name resolves to the element named in the check (HR-035) | exact (stage 2) |
| TC-EFF-048 | REQ-EFF-014, REQ-EFF-040, REQ-EFF-043 | end-to-end | 1 | one model per fault of HR-034 (the cases of TC-EFF-014, 015, 020, 021, 028, 029, 031, 034, 036, 037, 040, 043, 045), and one fault in an imported file; each is translated | each: exit code not 0; the message names file and line; no output file (HR-036) | exact (stage 1) |

## Checks that change with G-BEHAVIOR.DEMAND

Existing tests that expect the behavior from before the amendments. The protected ones change only through a staged change that maldun installs.

| Check | File | Protected | New expectation | Amendment |
|---|---|---|---|---|
| TC-SRD-028 | `test_read_structure_a23.py` | yes | the unmarked function gets the warning of REQ-SRD-129 | A-67 |
| TC-SRD-134 (3 cases) | `test_example_runs_a66.py` | yes | a helper without a mark gets the warning; nothing else changes | A-67, A-72 |
| TC-RQR-004 | `test_read_requirements.py` | yes | the second model is one with a `for` loop: a local name before the return is now read | A-67 |
| TC-RQR-015 (conditional) | `test_read_requirements.py` | yes | the case `conditional` leaves the list of unsupported expressions | A-67 |
| TC-RQR-032 (assignment) | `test_read_requirements_a24.py` | yes | an assignment in the class is a value; the case uses `x = len("a")`, which is no constant | A-67, A-71 |
| TC-RQR-022 | `test_requirement_a06.py` | yes | the warning for the helper function of the model is expected; the model stays as it is | A-72 |
| TC-RQR-028 | `test_requirement_a07.py` | yes | as TC-RQR-022 | A-72 |
| TC-RQR-030 | `test_requirement_a09.py` | yes | as TC-RQR-022 | A-72 |
| TC-DGN-023 (counter case) | `test_translate_demand_problems.py` | yes | the version gives `d = 4.0`, a value of its base; the new value `e = 3.0` would get the warning of REQ-DGN-026 | A-75 |
| test_f6_other_top_level_statements_give_a_warning | `tests/unit/test_f6_decisions_slice4.py` | no | the unmarked function adds one warning | A-67 |

## Checks that change with G-BEHAVIOR.EFFECT

Existing tests that expect the behavior from before. The protected ones change only through a staged change that maldun installs. The change of the start value waits until G-REDEFINE has merged (decision of maldun, 2026-12-29), because T-88 of that goal writes `default =` first.

| Check | File | Protected | New expectation | Requirement |
|---|---|---|---|---|
| golden files `thermostat.sysml`, `thermostat_structure.sysml` | `tests/helpers/golden/` | yes | `default :=` for `default =` | REQ-EFF-007 |
| tests that name `default =` in an expected text | `tests/acceptance/translate/test_declared_again.py`, `test_translate_demand.py`, `test_translate_demand_problems.py`, `test_demand_pilot.py`, `tests/acceptance/reference/test_declared_again_pilot.py`, `tests/acceptance/writer/test_write_structure.py`, `tests/helpers/redeclared_models.py` | yes | `default :=` for `default =` | REQ-EFF-007 |
| same | `tests/unit/test_demand_writing.py`, `tests/unit/test_verification_findings_slice7.py` | no | as above | REQ-EFF-007 |
| the method in a machine without a mark | `tests/unit/test_lost_constructs_f6.py` | no | the text of the problem may change; the problem stays (REQ-EFF-040) | REQ-EFF-040 |

## Edge inputs
| Rule (REQ) | Edge or pair | Test ID | Expected result |
|---|---|---|---|
| REQ-CHK-005 | missing file | TC-CHK-005 | exit 2, runner not called |
| REQ-CHK-009 | empty list file | TC-CHK-009 | `0 accepted, 0 rejected`, exit 0 (covered as a second case of TC-CHK-010) |
| REQ-CHK-002, REQ-CHK-003 | warning only, no error | TC-CHK-002 | ACCEPTED, warning listed |
| REQ-CHK-004, REQ-CHK-002 | rejected and failing pilot together | TC-CHK-004 | failing pilot wins: exit 2 |
| REQ-ENV-005 to 007 | tool missing from PATH in local mode | TC-ENV-005 | non-zero exit and a message naming the tool |
| REQ-EFF-009, REQ-EFF-015 | an `assert` directly before the first change, and one directly after it | TC-EFF-009, TC-EFF-015 | the first is a precondition, the second stops the run |
| REQ-EFF-009, REQ-EFF-011 | a step that has only an `assert` and no change | TC-EFF-009 | `needs` and no `assign` (prototype test open) |
| REQ-EFF-016, REQ-EFF-017 | a call without an argument | TC-EFF-016 | no `in` line |
| REQ-EFF-020 | a step that calls itself | TC-EFF-020 | the circle names the one step |
| REQ-EFF-023, REQ-EFF-029 | a fixed choice with one member, and with two members of the same text | TC-EFF-023, TC-EFF-029 | the first is written, the second stops the run |
| REQ-EFF-007, REQ-EFF-008 | a value of 0 and of the empty text | TC-EFF-007 | `default := 0` and `default := ""` are written, and no start value is dropped |
| REQ-EFF-013, REQ-EFF-032 | `is` and `==` with a member in one condition | TC-EFF-032 | both written `==` |
| REQ-EFF-016, REQ-EFF-022 | a step that reads a getter and calls a step in one condition | TC-EFF-022 | the read is no `perform`, the call is one |

## Statistical checks
none: all checks are deterministic.

## Benchmarks and baselines
none in slice 1 (no performance bound; HR decision).

## Smoke tests (run in Phase 6, target environment)
| Test ID | Verifies | Target | Conditions | Expected result |
|---|---|---|---|---|
| SMOKE-ENV-001 | REQ-ENV-001 | owner's machine | rootless podman, network | image builds |
| SMOKE-CHK-001 | REQ-CHK-001 | owner's machine | pinned release fetched | Flashlight accepted |
| SMOKE-CHK-002 | REQ-CHK-002 | owner's machine | pinned release fetched | broken file rejected |
| SMOKE-CHK-003 | REQ-CHK-001 | owner's machine | pinned release fetched, file directly in /tmp | file is checked, not refused by the container engine |
| TC-WRT-003 | REQ-WRT-003 | owner's machine | pinned release fetched, image built | translated example accepted |
| SMOKE-RQT-001 | REQ-RQT-002 | owner's machine | pinned release fetched, image built | translated example with requirements accepted |
| SMOKE-TRN-001 | REQ-REF-005 | owner's machine | same | translate output of the example accepted |

## Validation criteria (checked in Phase 7)
| ID | Criterion | How we check | Who | Agreement |
|---|---|---|---|---|
| VAL-003 | Further names the SysML libraries inherit (beyond start and self) are added to the reserved-name list as models meet them | Owner reviews the warnings of real models | Stefan Reiterer | descriptive |
| VAL-004 | The list of SysML keywords that must be quoted (123 words rejected by pilot 2026-09.1) is complete for the models people write; further words are added when found | Owner reviews pilot rejections of real models | Stefan Reiterer | descriptive |
| VAL-001 | The owner can run `./dev check <file>`-style checks on a SysML file and trusts the verdict | Owner runs the pilot on two own SysML files and compares with the pilot's GUI | Stefan Reiterer | descriptive |
| VAL-002 | The OMG ports (the Flashlight and the six further examples) and the Snake model say the same as the OMG originals or the intended model, and the pilot accepts them | Owner's review of the nine ports (M-A of `manual-tests.md`, A-49), the graph comparison `tools/model_graph.py` and the acceptance checks of the ports | Stefan Reiterer | descriptive |
| VAL-005 | A person can state in a model of their own that values are equal or that a part hands its port on, and the result says what they meant | maldun writes a model that is not one of the examples: a reused closed part used twice, equal values, a shown value, a port handed on and a `connect` to one of the two; reads the SysML and judges each statement; then makes two mistakes on purpose and judges whether each message is enough to correct them without reading the documentation | maldun | descriptive |
| VAL-006 | A person can split a model of their own into two files, and the results say where each definition comes from | maldun writes two files that are not one of the examples, one using a part and a value type of the other; translates them, reads both results and has the pilot check them together; changes a definition in the imported file and translates again; then makes two mistakes on purpose (a wrong name, a missing file) and judges whether each message is enough to correct them without reading the documentation | maldun | descriptive |

## Scenarios

### TC-ENV-001 – Names a Python 3.12 install and a JDK 21 base
- Verifies: REQ-ENV-001
- Given: The container recipe `containers/Containerfile` as committed.
- When: The recipe text is read.
- Then: It names a Java 21 JDK base image and installs python3.12; it names no other Python version or JDK version.

### TC-ENV-002 – Every line is name==version; pytest, ruff, mypy present; Containerfile installs from the lock
- Verifies: REQ-ENV-002
- Given: The lock file `requirements-dev.lock` and the Containerfile.
- When: Both are read.
- Then: Every non-comment lock line has the form `name==version`; pytest, ruff and mypy are listed; the Containerfile installs from `requirements-dev.lock`.

### TC-ENV-003 – Printed command mounts the project folder at /work
- Verifies: REQ-ENV-003
- Given: A fake `podman` executable first on PATH; the project folder is /home/x/proj.
- When: `./dev --dry-run test` is run in container mode.
- Then: It prints a `podman run` command with `-v /home/x/proj:/work` (mount of the project folder) and runs nothing.

### TC-ENV-004 – Printed commands create a Python 3.12 venv and install from the lock
- Verifies: REQ-ENV-004
- Given: No tool is installed.
- When: `./dev --dry-run venv` is run.
- Then: It prints `python3.12 -m venv` for a folder `.venv` and `pip install -r requirements-dev.lock`, and runs nothing.

### TC-ENV-005 – Exit code follows the tool
- Verifies: REQ-ENV-005
- Given: Local mode (`DEV_MODE=local`); a fake `pytest` first on PATH that exits with 0 in one run and 1 in another.
- When: `./dev test` is run once with each fake.
- Then: It runs `pytest` with the project's test folder and ends with exit code 0 for the first and a non-zero exit code for the second.

### TC-ENV-006 – Exit code follows the tool
- Verifies: REQ-ENV-006
- Given: Local mode; a fake `ruff` first on PATH that exits 0 in one run and 1 in another.
- When: `./dev lint` is run once with each fake.
- Then: It runs `ruff check` on the project sources and ends with exit code 0 for the first and non-zero for the second.

### TC-ENV-007 – Exit code follows the tool
- Verifies: REQ-ENV-007
- Given: Local mode; a fake `mypy` first on PATH that exits 0 in one run and 1 in another.
- When: `./dev types` is run once with each fake.
- Then: It runs `mypy` on the project sources and ends with exit code 0 for the first and non-zero for the second.

### TC-ENV-008 – Message and non-zero exit
- Verifies: REQ-ENV-008
- Given: Container mode; an empty PATH folder without podman and docker.
- When: `./dev test` is run.
- Then: It prints a message containing `no container engine`, shows no stack trace and ends with a non-zero exit code.

### TC-CHK-001 – Runner called once with that file
- Verifies: REQ-CHK-001
- Given: A fake pilot runner that records its calls and a file `a.sysml`.
- When: `check a.sysml` is run.
- Then: The runner is called once with the path of `a.sysml`.

### TC-CHK-002 – Verdicts accepted, accepted, rejected
- Verifies: REQ-CHK-002
- Given: Three recorded real pilot transcripts: `accepted_clean`, `accepted_with_warning` (one warning, no error) and `rejected_broken` (errors).
- When: `check` is run with a fake runner returning each transcript.
- Then: The verdicts are ACCEPTED, ACCEPTED and REJECTED.

### TC-CHK-003 – Each message listed with severity, line and column
- Verifies: REQ-CHK-003
- Given: The recorded transcript `rejected_broken` with five errors, the first at line 3 column 20.
- When: `check` is run and its output is read.
- Then: The output lists all five messages, each with its severity, line and column; the first reads `ERROR line 3 column 20`.

### TC-CHK-004 – Exit codes 0, 1, 2
- Verifies: REQ-CHK-004
- Given: Fake runners for an accepted, a rejected and a failing pilot.
- When: `check` is run with each.
- Then: The exit codes are 0 (accepted), 1 (rejected) and 2 (the pilot failed to run).

### TC-CHK-005 – Message with path, exit 2, runner not called
- Verifies: REQ-CHK-005
- Given: No file `nope.sysml` exists.
- When: `check nope.sysml` is run.
- Then: The output names `nope.sysml` as missing, the exit code is 2 and the pilot runner is never called.

### TC-CHK-006 – Examples land under third_party/omg-examples
- Verifies: REQ-CHK-006
- Given: A fake downloader that supplies a small archive with the file `sysml/src/examples/Flashlight Example/Flashlight Example.sysml`; an empty project folder.
- When: `fetch` is run.
- Then: The file exists under `third_party/omg-examples/<tag>/` at the same relative path, and the exit code is 0.

### TC-CHK-007 – Download URL contains exactly the pinned tag
- Verifies: REQ-CHK-007
- Given: A pin file with `examples_tag = "T1"`, then one with `"T2"`; a recording fake downloader.
- When: `fetch` is run once for each pin file.
- Then: The first download URL contains `T1` and the second contains `T2`; no other tag appears.

### TC-CHK-008 – Message, files unchanged, exit 2
- Verifies: REQ-CHK-008
- Given: Existing example files under the third-party folder; a downloader that raises a download error.
- When: `fetch` is run.
- Then: The output reports the failure, the existing files are byte-identical to before, and the exit code is 2.

### TC-CHK-009 – One verdict per file
- Verifies: REQ-CHK-009
- Given: A list file naming three SysML files and a fake runner that accepts the first and the third and rejects the second.
- When: `corpus <list>` is run.
- Then: The output has one verdict line per file in list order: ACCEPTED, REJECTED, ACCEPTED.

### TC-CHK-010 – Last line reports the counts
- Verifies: REQ-CHK-010
- Given: The corpus run of TC-CHK-009.
- When: The output is read.
- Then: The last line is `2 accepted, 1 rejected`.

### TC-CHK-011 – Runner receives tag T1
- Verifies: REQ-CHK-011
- Given: A pin file with `pilot_tag = "T1"` and a recording fake runner.
- When: `check a.sysml` is run.
- Then: The runner receives the tag `T1`.

### SMOKE-ENV-001 – Image builds; python3.12 and javac 21 inside
- Verifies: REQ-ENV-001
- Given: podman rootless on the owner's machine and network access.
- When: `./dev image` is run, then `python3.12 --version` and `javac -version` inside the image.
- Then: The build succeeds; Python reports 3.12 and javac reports 21.

### SMOKE-CHK-001 – ACCEPTED
- Verifies: REQ-CHK-001
- Given: The pinned pilot release and the fetched OMG Flashlight example, real container engine.
- When: `check` is run on the Flashlight file.
- Then: The verdict is ACCEPTED and the exit code 0.

### SMOKE-CHK-002 – REJECTED with a line and column
- Verifies: REQ-CHK-002
- Given: The real pilot and a file with an undefined type.
- When: `check` is run on it.
- Then: The verdict is REJECTED, the exit code 1, and a message with line and column names the undefined type.

### SMOKE-CHK-003 – A file directly in /tmp is checked (amendment A-02)
- Verifies: REQ-CHK-001
- Given: The real pilot, a rootless podman with SELinux, and a file with an undefined type written directly into /tmp.
- When: `check` is run on it.
- Then: The verdict is REJECTED with exit code 1; it is not reported as a pilot failure (exit code 2).
- And: No folder of the user (here /tmp) is mounted into the container or relabeled.

### TC-LIB-001 – Part is a class a model derives from
- Verifies: REQ-LIB-001
- Given: The library `snakeoil`.
- When: `from snakeoil import Part` and `class Heater(Part): pass` are run.
- Then: Heater is a subclass of Part.

### TC-LIB-002 – Annotations evaluate
- Verifies: REQ-LIB-002
- Given: The library.
- When: `attribute[int]`, `attribute[float]` and `attribute[str]` are evaluated as annotations.
- Then: All three evaluate without error.

### TC-LIB-003 – Annotation evaluates
- Verifies: REQ-LIB-003
- Given: The library.
- When: `Port[In, bool]` and `Port[Out, float]` are evaluated as annotations.
- Then: Both evaluate without error.

### TC-LIB-004 – Two different markers
- Verifies: REQ-LIB-004
- Given: The library.
- When: In and Out are compared.
- Then: Both exist and In is not Out.

### TC-LIB-005 – Function stays callable and is marked
- Verifies: REQ-LIB-005
- Given: A function `status(self, x: float) -> float` decorated with `port`.
- When: The decorated function is called with arguments and inspected.
- Then: It returns what the function returns and carries the marker the reader looks for.

### TC-LIB-006 – Only standard library
- Verifies: REQ-LIB-006
- Given: The source files of the vocabulary module.
- When: Their import statements are read from the syntax tree.
- Then: Every imported top-level module is part of the Python standard library or of snakeoil.

### TC-LIB-007 – No findings
- Verifies: REQ-LIB-007
- Given: The vocabulary module of the library.
- When: The strict type checker is run on it.
- Then: It reports no findings.

### TC-LIB-008 – No findings
- Verifies: REQ-LIB-008
- Given: The example model `examples/thermostat_structure.pyoil` copied to a .py file.
- When: The strict type checker is run on the copy.
- Then: It reports no findings.

### TC-DIA-001 – Six fields readable
- Verifies: REQ-DIA-001
- Given: A problem with file m.pyoil, line 4, column 5, name Foo, kind error, message undefined type.
- When: The problem is reported to a Diagnostics and read back.
- Then: File, line, column, name, kind and message are the given values.

### TC-DIA-002 – Only two accepted
- Verifies: REQ-DIA-002
- Given: A Diagnostics.
- When: Problems of kind error, warning and info are reported.
- Then: error and warning are accepted; info raises a ValueError.

### TC-DIA-003 – Exact line
- Verifies: REQ-DIA-003
- Given: The problem of TC-DIA-001.
- When: The problem is formatted.
- Then: The result is `m.pyoil:4:5: error: undefined type [Foo]`.

### TC-DIA-004 – Order kept
- Verifies: REQ-DIA-004
- Given: Problems A, B, C reported in this order, B at an earlier line than A.
- When: The problems are listed.
- Then: The list is A, B, C (reporting order, not line order).

### TC-DIA-005 – Flag follows
- Verifies: REQ-DIA-005
- Given: A Diagnostics with one warning.
- When: The error flag is read, then an error is reported and it is read again.
- Then: False for the warning only, True after the error.

### TC-DIA-006 – Warning for start only
- Verifies: REQ-DIA-006
- Given: A Diagnostics.
- When: The names `start` and `speed` are checked at line 7 column 9.
- Then: One warning naming `start` at 7:9 is recorded; none for `speed`.

### TC-DIA-007 – Contains start and self
- Verifies: REQ-DIA-007
- Given: The reserved-name list.
- When: It is read.
- Then: It contains `start` and `self`.

### TC-RDR-001 – Marker not written, model read
- Verifies: REQ-RDR-001
- Given: A model file whose top level writes a marker file next to it, and then defines a Part class.
- When: `read_model` is run on it.
- Then: The marker file does not exist, and the Part class is in the model.

### TC-RDR-002 – Parts and unit type read
- Verifies: REQ-RDR-002
- Given: The example model `examples/thermostat_structure.pyoil`.
- When: `read_model` is run on it.
- Then: The model has the parts TemperatureSensor, Heater and Thermostat in this order and the unit type Celsius; no problem is reported.

### TC-RDR-003 – Error at the position
- Verifies: REQ-RDR-003
- Given: A model file with a missing colon at line 4.
- When: `read_model` is run on it.
- Then: An error is reported at line 4 and no part is returned.

### TC-RDR-004 – Error naming it
- Verifies: REQ-RDR-004
- Given: A Part class with the member `x = 5`.
- When: `read_model` is run on it.
- Then: An error names `x` and its line.

### TC-RDR-005 – Error naming the type
- Verifies: REQ-RDR-005
- Given: A Part class with `x: attribute[Foo]` and no Foo.
- When: `read_model` is run on it.
- Then: An error names `Foo`.

### TC-RDR-006 – Unsupported error
- Verifies: REQ-RDR-006
- Given: A Part class with an `if` statement in its body.
- When: `read_model` is run on it.
- Then: An error says the construct is unsupported, with its line.

### TC-SRD-001 – Call is not run
- Verifies: REQ-SRD-001
- Given: Model source whose top level calls a function that records a call.
- When: `read_source` is run on it.
- Then: The function was never called.

### TC-SRD-002 – Part definition with name and line
- Verifies: REQ-SRD-002
- Given: Model source with `class Heater(Part)` at line 6 and a class that is not a Part.
- When: `read_source` is run.
- Then: One part definition Heater at line 6; the other class is not a part.

### TC-SRD-003 – Type and default
- Verifies: REQ-SRD-003
- Given: A part with `width: attribute[int] = 20`, `name: attribute[str] = "a"`, `ok: attribute[bool] = True`, `gain: attribute[float] = -1.5` and `x: attribute[int]`.
- When: `read_source` is run.
- Then: Five attributes with types int, str, bool, float, int and defaults 20, "a", True, -1.5 and none; a default like `2 * 10` is reported as unsupported.

### TC-SRD-004 – Part usage
- Verifies: REQ-SRD-004
- Given: Parts Sensor and Thermostat; Thermostat has `sensor: Sensor`.
- When: `read_source` is run.
- Then: Thermostat has a part usage `sensor` of type Sensor.

### TC-SRD-005 – Two ports
- Verifies: REQ-SRD-005
- Given: A part with `a: Port[In, bool]` and `b: Port[Out, Celsius]`.
- When: `read_source` is run.
- Then: Port a with direction In and type bool; port b with direction Out and type Celsius.

### TC-SRD-006 – Inputs and output
- Verifies: REQ-SRD-006
- Given: A part with `@port def status(self, setpoint: Celsius, limit: float) -> Celsius: ...`.
- When: `read_source` is run.
- Then: A signature port status with inputs setpoint:Celsius and limit:float and output Celsius; `self` is not an input.

### TC-SRD-007 – Unit type
- Verifies: REQ-SRD-007
- Given: Model source with `class Celsius(float)` and `class Name(str)`.
- When: `read_source` is run.
- Then: Unit types Celsius with base float and Name with base str.

### TC-SRD-008 – Source order kept
- Verifies: REQ-SRD-008
- Given: Parts Zed, Alpha with members b, a.
- When: `read_source` is run.
- Then: Parts are Zed, Alpha and members b, a (source order).

### TC-SRD-009 – Position of the first error
- Verifies: REQ-SRD-009
- Given: Source `class A(Part)` without the colon at line 4.
- When: `read_source` is run.
- Then: An error with line 4 and the column of the syntax error is reported.

### TC-SRD-010 – Error naming member and line
- Verifies: REQ-SRD-010
- Given: A Part class with `x = 5` at line 5.
- When: `read_source` is run.
- Then: An error names `x` at line 5.

### TC-SRD-011 – Error naming the type
- Verifies: REQ-SRD-011
- Given: A Part class with `x: attribute[Foo]`.
- When: `read_source` is run.
- Then: An error names `Foo`; a unit type or a part defined later in the file is accepted as known.

### TC-SRD-012 – Unsupported only for the if
- Verifies: REQ-SRD-012
- Given: Three Part classes: one with an `if` statement, one with `pass`, one with a docstring only.
- When: `read_source` is run.
- Then: An unsupported error for the `if` only; `pass` and the docstring are accepted.

### TC-WRT-001 – SysML text for it
- Verifies: REQ-WRT-001
- Given: The structure model read from the example.
- When: `write_structure` is run on it.
- Then: The text starts with `package ThermostatStructure {` and contains a part definition for each part.

### TC-WRT-002 – Identical text
- Verifies: REQ-WRT-002
- Given: One structure model.
- When: `write_structure` is run twice.
- Then: The two texts are identical.

### TC-WRT-003 – ACCEPTED
- Verifies: REQ-WRT-003
- Given: The example translated by `write_structure` and the real pilot in the container.
- When: The text is checked with the reference check.
- Then: The verdict is ACCEPTED.

### TC-SWR-001 – Package ThermostatStructure
- Verifies: REQ-SWR-001
- Given: A model with module name thermostat_structure.
- When: It is written.
- Then: The first line is `package ThermostatStructure {`.

### TC-SWR-002 – Import is the first line in the package
- Verifies: REQ-SWR-002
- Given: A model with one part.
- When: It is written.
- Then: The first line inside the package is `    private import ScalarValues::*;`.

### TC-SWR-003 – Four SysML types
- Verifies: REQ-SWR-003
- Given: A part with attributes of type int, float, bool and str.
- When: It is written.
- Then: The attribute types are Integer, Real, Boolean and String.

### TC-SWR-004 – Part def Heater
- Verifies: REQ-SWR-004
- Given: A model with the part Heater.
- When: It is written.
- Then: The text contains `part def Heater {` and its closing brace.

### TC-SWR-005 – Part usage line
- Verifies: REQ-SWR-005
- Given: A part Thermostat with the part usage sensor : Sensor.
- When: It is written.
- Then: The text contains `part sensor : Sensor;` inside `part def Thermostat`.

### TC-SWR-006 – Literal rules
- Verifies: REQ-SWR-006
- Given: A part with width:int=20, gain:float=-1.5, ok:bool=True, name:str="a\"b".
- When: It is written.
- Then: The lines are `attribute width : Integer default = 20;`, `attribute gain : Real default = -1.5;`, `attribute ok : Boolean default = true;` and `attribute name : String default = "a\"b";`.

### TC-SWR-007 – Member names as written
- Verifies: REQ-SWR-007
- Given: A part with the member max_safe and one with the name Speed.
- When: It is written.
- Then: `max_safe` is written `max_safe` and `Speed` is written `Speed`; type names are unchanged.

### TC-SWR-008 – Port def and usage
- Verifies: REQ-SWR-008
- Given: A part Heater with the declarative port power_on, In, bool.
- When: It is written.
- Then: The text has `port def Heater_power_on_Port {` with `in power_on : Boolean;` and the usage `port power_on : Heater_power_on_Port;`; the port definition comes before `part def Heater`.

### TC-SWR-009 – In and out features
- Verifies: REQ-SWR-009
- Given: A part Heater with the signature port status(setpoint: Celsius) -> Celsius.
- When: It is written.
- Then: `port def HeaterStatusPort` has `in setpoint : Celsius;` and `out result : Celsius;`, and the part has `port status : HeaterStatusPort;`.

### TC-SWR-010 – Attribute def
- Verifies: REQ-SWR-010
- Given: A unit type Celsius with base float.
- When: It is written.
- Then: The text contains `attribute def Celsius :> Real;` before the first part.

### TC-SWR-011 – Golden text
- Verifies: REQ-SWR-011
- Given: The structure model of the example.
- When: It is written.
- Then: The text is byte-identical to the golden file (four-space indent, LF, one blank line between definitions, ends with one LF).

### TC-SWR-012 – Warning to the Diagnostics
- Verifies: REQ-SWR-012
- Given: A part with the member `start: attribute[int]`.
- When: It is written with a Diagnostics.
- Then: A warning naming `start` is recorded and the text is still written.

### TC-TRN-001 – Same text as the golden file
- Verifies: REQ-TRN-001
- Given: The example model and an output path.
- When: `translate examples/thermostat_structure.pyoil` and `translate ... -o out.sysml` are run.
- Then: Without -o the text on standard output equals the golden file; with -o the file equals the golden file and standard output is empty.

### TC-TRN-002 – 0, 1, 2
- Verifies: REQ-TRN-002
- Given: A clean model, a model with an undefined type and a file that cannot be read.
- When: `translate` is run on each.
- Then: The exit codes are 0, 1 and 2; for the model with the error nothing is written to standard output.

### TC-TRN-003 – Path named, exit 2
- Verifies: REQ-TRN-003
- Given: No file nope.pyoil.
- When: `translate nope.pyoil` is run.
- Then: The path nope.pyoil is named and the exit code is 2.


### TC-TRN-014 – The output is UTF-8 in every locale
- Verifies: REQ-TRN-004
- Given: a model whose file name and docstring have umlauts, and a locale that cannot write them (ASCII, Latin-1)
- When: the model is translated into a file and to standard output
- Then: both are UTF-8; the package is named `Grün` in every locale

### TC-TRN-015 – An existing output is written into
- Verifies: REQ-TRN-005
- Given: an output file with a mode and a link to it, a device, and a log that `/dev/stdout` is redirected to
- When: a model is translated into each
- Then: the file keeps its mode; the link stays a link; the device and the log are written into and what follows in the log is kept

### TC-TRN-016 – A failed write leaves the old output
- Verifies: REQ-TRN-006
- Given: an output file with content, and a write that fails (a size limit, a read-only file, a link loop, a text that no encoding can write)
- When: the model is translated into it
- Then: the exit code is 2, the old content is back and no new file is left
- And: if the old content cannot be put back, the message says so

### TC-TRN-017 – The model is never the output
- Verifies: REQ-TRN-007
- Given: a model, and the model itself or a link to it as the output
- When: `translate m.pyoil -o m.pyoil` is run
- Then: the file is named, the exit code is 2 and the model is unchanged

### TC-TRN-018 – The model file is read as UTF-8
- Verifies: REQ-TRN-008
- Given: a model with and without a byte order mark, and a model with the byte 0xff
- When: each is translated
- Then: the first two give the same text; the third gives "the file is not valid UTF-8", exit code 2 and no output
### TC-IFC-002 – Same invariants
- Verifies: IF-002
- Given: The fake structure-model builder (the stand-in of IF-002) and the real reader reading the example.
- When: The same invariant checks run on both.
- Then: Both provide parts, unit types, members in source order and line numbers for every element.

### TC-IFC-004 – Same invariants
- Verifies: IF-004
- Given: The fake problem sink (the stand-in of IF-004) and the real Diagnostics.
- When: The same checks run on both.
- Then: Both keep reporting order, accept the kinds error and warning and refuse others.

### SMOKE-TRN-001 – ACCEPTED
- Verifies: REQ-REF-005
- Given: The example translated by the command line and the real pilot in the container.
- When: `translate` output is checked with the reference check.
- Then: The verdict is ACCEPTED (the structure-only thermostat of OC-1).

### TC-SWR-013 – Each recorded keyword is written in single quotes
- Verifies: REQ-SWR-013
- Given: A part with one member named like each of the 123 SysML keywords the pilot rejects (tests/helpers/sysml_keywords.txt).
- When: The model is written.
- Then: Each member is written as `attribute 'word' : Integer;`.

### TC-SWR-016 – Odd names and package names are quoted, plain names are not
- Verifies: REQ-SWR-013
- Given: A member `größe`, a part `Größe`, a plain member `plain_x`, and models named `1model`, `my-model` and `it's`.
- When: Each model is written.
- Then: `größe` and `Größe` are in single quotes; `plainX` is not; the packages are `'1model'`, `'My-model'` and `'It\'s'`.

### TC-SWR-014 – Names are not converted
- Verifies: REQ-SWR-007
- Given: Members named max_safe, a__b, _x, _, x_, __x__, my_2nd, plain, r1_1, a1__2, v1_2_3, x1_y and a_1.
- When: They are written.
- Then: The SysML names are max_safe, a__b, _x, _, x_, __x__, my_2nd, plain, r1_1, a1__2, v1_2_3, x1_y and a_1.

### TC-SWR-015 – One error each naming the name
- Verifies: REQ-SWR-015
- Given: (1) the member max_safe twice in one part; (2) the port p_q twice in one part; (3) a signature port with a parameter result and an output; (4) a part H_power_Port and a part H with a port power.
- When: Each model is written.
- Then: Each gives exactly one error, naming the name (for (3) the name result, for (4) the name H_power_Port).

### TC-SRD-013 – Only the infinite one reported
- Verifies: REQ-SRD-013
- Given: A part with `x: attribute[float] = 1e999` at line 5 and `y: attribute[float] = 1e-5` at line 6.
- When: `read_source` is run.
- Then: One error at line 5 naming x, saying unsupported; none for y.

### SMOKE-RQT-001 – The example with requirements translates to SysML the pilot accepts
- Verifies: REQ-RQT-002
- Given: the example translated to a file
- When: the output is checked with the reference check
- Then: the verdict is ACCEPTED
- And: stage 3, real pilot in the container on the owner's machine

### TC-IFC-006 – Same invariants for the stand-in and for the real reader
- Verifies: IF-006
- Given: the requirement model of the example from one provider
- When: the contract invariants are checked
- Then: the requirements are in source order with lines
- And: each has id, name, subject and parameter
- And: the reader gives exactly what the stand-in promises for the example

### TC-LIB-009 – `requirement(id=...)` returns the class and carries the id
- Verifies: REQ-LIB-009
- Given: a class decorated with requirement
- When: it is inspected
- Then: it is still a class and carries the id

### TC-LIB-010 – Implies(a, b) follows the truth table of implication
- Verifies: REQ-LIB-010
- Given: the function implies
- When: it is called with the four combinations
- Then: it is false only for a true and b false

### TC-LIB-011 – Always(p) returns p
- Verifies: REQ-LIB-011
- Given: the function always
- When: it is called
- Then: it returns its argument

### TC-LIB-012 – The example with requirement classes passes strict mypy
- Verifies: REQ-LIB-012
- Given: the example with requirement classes copied to a .py file
- When: the strict type checker runs on the copy
- Then: it reports no findings

### TC-RDR-007 – The example gives its three requirements in source order
- Verifies: REQ-RDR-007
- Given: the example with requirements
- When: its requirements are read
- Then: the three requirements are there in source order and nothing is reported

### TC-RDR-008 – The constraints of the example are the expected trees
- Verifies: REQ-RDR-008
- Given: the requirements of the example
- When: the trees are read
- Then: they are the expected trees, REQ-T-002 with the always flag

### TC-RDR-009 – A requirement with a wrong constraint gives a problem with line and name
- Verifies: REQ-RDR-009
- Given: a requirement with an unknown member
- When: it is read
- Then: a problem names the member and the line, and the other requirements still read

### TC-RQR-001 – A decorated class is a requirement with id, name and line
- Verifies: REQ-RQR-001
- Given: a requirement class at line 22
- When: the requirements are read
- Then: id, name and line are read; a class without the decorator is no requirement

### TC-RQR-002 – `subject = T` names the subject part
- Verifies: REQ-RQR-002
- Given: a requirement with subject T
- When: it is read
- Then: the subject is T

### TC-RQR-003 – The docstring, cleaned of indentation, is the prose; none gives None
- Verifies: REQ-RQR-003
- Given: one requirement with a two-paragraph docstring and one without
- When: the requirements are read
- Then: the prose is the cleaned docstring, or None

### TC-RQR-004 – A static method with one parameter and one return is the constraint
- Verifies: REQ-RQR-004
- Given: a function constraint with a docstring and one return
- And: one with a `for` loop before the return
- When: both are read
- Then: the first gives the comparison with parameter t
- And: the second is reported as unsupported

### TC-RQR-005 – A lambda with one parameter is the constraint; its name is kept
- Verifies: REQ-RQR-005
- Given: a lambda constraint with parameter x
- When: it is read
- Then: the parameter is x and the constraint is the comparison

### TC-RQR-006 – A missing or wrong annotation of the function parameter is an error
- Verifies: REQ-RQR-006
- Given: a function without annotation and one with the wrong part
- When: it is read
- Then: an error names the parameter t and the requirement is left out

### TC-RQR-007 – The six comparisons; a chain becomes two comparisons with and
- Verifies: REQ-RQR-007
- Given: a comparison with each operator
- When: it is read
- Then: it is a Compare with that operator
- And: a chain gives two comparisons joined with and

### TC-RQR-008 – And, or and not of boolean expressions
- Verifies: REQ-RQR-008
- Given: a nested logic expression
- When: it is read
- Then: the tree has not, or, and in the Python grouping

### TC-RQR-009 – + - * / and negation; other operators are unsupported
- Verifies: REQ-RQR-009
- Given: an arithmetic expression with a negation
- When: it is read
- Then: the tree follows the grouping of the source
- And: an operator outside the set is unsupported

### TC-RQR-010 – Int, float, bool and str literals; a negative number is one literal
- Verifies: REQ-RQR-010
- Given: a constraint with literals of each kind
- When: it is read
- Then: each literal is a constant of its own kind

### TC-RQR-011 – A path starts at the parameter and ends at an attribute
- Verifies: REQ-RQR-011
- Given: paths of length one and two
- When: they are read
- Then: the names after the parameter are the path

### TC-RQR-012 – Implies(a, b) is an implication
- Verifies: REQ-RQR-012
- Given: an implication
- When: it is read
- Then: the antecedent and the consequent are the two arguments

### TC-RQR-013 – Always(p) outermost sets the flag; inside it is unsupported
- Verifies: REQ-RQR-013
- Given: always around the whole constraint
- When: it is read
- Then: the flag is set and the constraint is the inner expression
- And: always inside another expression is unsupported

### TC-RQR-014 – A path member that does not exist is an error naming it
- Verifies: REQ-RQR-014
- Given: a path with an unknown member
- When: it is read
- Then: an error names the member, at the constraint line, and the requirement is left out

### TC-RQR-015 – A construct outside the subset is an unsupported error at its line
- Verifies: REQ-RQR-015
- Given: a constraint with an unsupported construct at line 24
- When: it is read
- Then: exactly one unsupported error at line 24 is reported

### TC-RQR-016 – No id or no subject is an error naming the class
- Verifies: REQ-RQR-016
- Given: a requirement without id and one without subject
- When: they are read
- Then: each error names its class and neither requirement is in the model

### TC-RQR-017 – An empty or repeated id is an error naming the id and the lines
- Verifies: REQ-RQR-017
- Given: three requirements: `R1` at line 10, `R1` again at line 20, and one with id `""` at line 30
- When: they are read
- Then: an error at line 20 names `R1` and line 10, an error at line 30 says the id is empty, and two requirements with equal names but different ids give no error

### TC-RQR-018 – A requirement without constraint gives a warning
- Verifies: REQ-RQR-018
- Given: a requirement class `T` at line 12 with a subject and no constraint
- When: it is read and translated
- Then: a warning names `T` at line 12, the requirement is in the model with no constraint, and the exit code is 0

### TC-RQR-019 – A second constraint member is an error at its line
- Verifies: REQ-RQR-019
- Given: a requirement class with a lambda `constraint` at line 14 and another at line 15
- When: it is read
- Then: an error names the class at line 15

### TC-RQR-020 – A requirement without constraint has a parameter named after the part
- Verifies: REQ-RQR-020
- Given: a requirement on subject T without constraint
- When: it is read
- Then: its parameter is `T_unconstrained`; for a part named Thermostat it would be `Thermostat_unconstrained`

### TC-RQR-021 – Arithmetic negation of a bool literal is unsupported
- Verifies: REQ-RQR-021
- Given: constraints `-True` at line 24 and `not True`
- When: they are read
- Then: the first gives an unsupported error at line 24, the second is a logical negation without a problem

### TC-RQR-022 – A requirement class in a function or in a class is an error naming it
- Verifies: REQ-RQR-022
- Given: a requirement class inside a function and another inside a part class, each at line 23
- When: they are read
- Then: each error names its class at line 23 and says the class must be at the top level, and no requirement is in the model
- And: a helper function of the model gives the warning that it has no mark, and nothing else

### TC-RQR-023 – A subject not written as subject = Part is an error that shows the form
- Verifies: REQ-RQR-023
- Given: a requirement with `subject: type[T] = T`, one with `subject = "T"` and one without subject
- When: they are read
- Then: each gives one error naming its class that shows `subject = Part`

### TC-RQR-024 – A constraint function without staticmethod is an error
- Verifies: REQ-RQR-024
- Given: a requirement with `def constraint(t: T) -> bool` without the decorator at line 24
- When: it is read
- Then: an error names the class at line 24 and mentions staticmethod, and the requirement is not in the model

### TC-RQR-025 – A second subject declaration is an error at its line
- Verifies: REQ-RQR-025
- Given: a requirement with `subject = T` at lines 23 and 24
- When: it is read
- Then: an error names the class at line 24 and the requirement is not in the model

### TC-RQR-026 – Two requirement decorators on one class are an error
- Verifies: REQ-RQR-026
- Given: a class with `@requirement(id="R1")` and `@requirement(id="R2")`
- When: it is read
- Then: an error names the class at its class line and says more than one decorator, and the requirement is not in the model

### TC-RQR-027 – An extra decorator or async on the constraint function is an error
- Verifies: REQ-RQR-027
- Given: a constraint with decorators `@staticmethod` and `@cache` and the function at line 26, and an `async def` constraint at line 25
- When: they are read
- Then: each error names the class at the function line, and neither requirement is in the model

### TC-RQR-028 – Problems of requirement classes come in line order, nested classes included
- Verifies: REQ-RQR-028
- Given: a requirement without id at line 22, a requirement class in a function at line 29 and another requirement without id at line 35
- When: they are read
- Then: the three errors come in the order of lines 22, 29 and 35
- And: a helper function of the model gives the warning that it has no mark, and nothing else

### TC-RQR-029 – A decorator in an unknown requirement form is an error
- Verifies: REQ-RQR-029
- Given: `@sn.requirement(id="R1")`, `@sn.requirement` and `@a.b.requirement(id="R1")` on class X (class line 22), and `@x.requirement(id="R1")` on function `low` (function line 22)
- When: each is read
- Then: each gives one error naming X or `low` at line 22 that says unknown form and shows `@requirement` and `@snakeoil.requirement`, and no requirement is in the model

### TC-RQR-030 – Every class with a requirement decorator reserves its id
- Verifies: REQ-RQR-017
- Given: id R2 on a class with two decorators (line 23), id R3 on a class in a function (line 36), id R4 on a class with an unknown form (line 46), each repeated by a later top-level class
- When: they are read
- Then: the repeats at lines 29, 41 and 51 are errors that name lines 23, 36 and 46
- And: a helper function of the model gives the warning that it has no mark, and nothing else

### TC-RQR-031 – The attribute form is a requirement decorator
- Verifies: REQ-RQR-001, REQ-RQR-026
- Given: `@snakeoil.requirement(id="R1")` on class X, `@snakeoil.requirement` without id on class Y, and `@requirement` plus `@snakeoil.requirement` on one class
- When: they are read
- Then: X is a requirement with id R1 and line 22, Y gives a "no id" error, and the class with both forms gives the "more than one" error at line 23

### TC-RDR-010 – A problem is named by the source name or the source text cut at 40 characters
- Verifies: REQ-RDR-010
- Given: the statement `print('x')` in a part, and a constraint with an unsupported operation on a sum of five paths
- When: they are read
- Then: the first problem is named `print('x')`, the second is named by its source text with length 40 ending in three dots

### TC-RQT-001 – The example gives three requirement definitions with id and name
- Verifies: REQ-RQT-001
- Given: the example with three requirements
- When: it is translated
- Then: three requirement definitions with ids and names are written

### TC-RQT-002 – The whole text equals the golden file the real pilot accepted
- Verifies: REQ-RQT-002
- Given: the example
- When: it is translated
- Then: the text equals the golden file

### TC-RQT-003 – The prose of the first two requirements is a doc comment
- Verifies: REQ-RQT-003
- Given: the example
- When: it is translated
- Then: two doc lines are written, none for the third requirement

### TC-RQT-004 – A warning on stderr for REQ-T-001 and REQ-T-002, exit code 0
- Verifies: REQ-RQT-004
- Given: the example
- When: it is translated
- Then: two warnings name the ids and say the prose is not verified; the exit code is 0

### TC-RQT-005 – `// always` once, above the block of REQ-T-002; no `always(` in the text
- Verifies: REQ-RQT-005
- Given: the example
- When: it is translated
- Then: the marker appears once, directly above a constraint block

### TC-RQW-001 – `requirement def <'REQ-T-001'> TargetBelowLimit {` and its closing brace
- Verifies: REQ-RQW-001
- Given: one requirement and one named like a keyword
- When: they are written
- Then: the definition lines are as expected

### TC-RQW-002 – `subject t : T;` with the name of the constraint parameter
- Verifies: REQ-RQW-002
- Given: requirements with parameters t and x
- When: they are written
- Then: each has its subject line

### TC-RQW-003 – The block has the expression on its own line, nothing else
- Verifies: REQ-RQW-003
- Given: a requirement
- When: it is written
- Then: the three block lines follow the subject line

### TC-RQW-004 – `// always` above the block, the expression without always
- Verifies: REQ-RQW-004
- Given: a requirement with always set and one without
- When: they are written
- Then: the marker is directly above the block of the first only

### TC-RQW-005 – Requirements after the last part, in order, one blank line between
- Verifies: REQ-RQW-005
- Given: two requirements
- When: they are written
- Then: both come after the part definition, in order, separated by one blank line

### TC-RQW-006 – Comparisons as in the source; and, or, not as words
- Verifies: REQ-RQW-006
- Given: a comparison with each operator
- When: it is written
- Then: it reads as in the source
- And: the logic words are written

### TC-RQW-007 – + - * / and negation as in the source
- Verifies: REQ-RQW-007
- Given: each operation
- When: they are written
- Then: they read as in the source

### TC-RQW-008 – Numbers as written, bool as true/false, str in double quotes
- Verifies: REQ-RQW-008
- Given: constants of each kind
- When: they are written
- Then: they read as expected

### TC-RQW-009 – The implication of b by a is `a implies b`
- Verifies: REQ-RQW-009
- Given: an implication of two comparisons
- When: it is written
- Then: no parentheses are needed

### TC-RQW-010 – Parentheses by binding strength; not and negation parenthesize operations
- Verifies: REQ-RQW-010
- Given: an expression tree
- When: it is written
- Then: the text has parentheses exactly where the rule asks for them

### TC-RQW-011 – `t.max_safe`, `t.sensor.limit_x`
- Verifies: REQ-RQW-011
- Given: paths with underscores
- When: they are written
- Then: the members are as written, separated by dots

### TC-RQW-012 – One line of prose becomes `doc /* text */`
- Verifies: REQ-RQW-012
- Given: a requirement with the prose "Prose hint." and one without prose
- When: they are written
- Then: the first has the line `doc /* Prose hint. */` in its block, the second has no doc line

### TC-RQW-014 – Prose of several lines is a block comment with one line per prose line
- Verifies: REQ-RQW-014
- Given: a requirement with the prose "First line.\n\nMore text."
- When: it is written
- Then: the lines `doc /*`, ` * First line.`, ` *`, ` * More text.` and ` */` follow each other, indented under the block

### TC-RQW-015 – `*/` and `/*` inside prose are written `* /` and `/ *`
- Verifies: REQ-RQW-015
- Given: requirements with the prose "ends */ here", "a /* b" and "x /**/ y"
- When: they are written
- Then: the first gives `doc /* ends * / here */`, the second gives `doc /* a / * b */`, the third `doc /* x / ** / y */`, and no line of the output ends the comment early

### TC-RQW-013 – One warning per requirement with prose; none without
- Verifies: REQ-RQW-013
- Given: one requirement with prose and one without
- When: they are written
- Then: exactly one warning names REQ-T-001 and says the prose is not verified

### TC-SYN-004 – A static method constraint is translated
- Verifies: REQ-SYN-004
- Given: a requirement with a constraint function
- When: the model is translated
- Then: the constraint is in the text

### TC-SYN-005 – A lambda constraint gives the same text as the function
- Verifies: REQ-SYN-005
- Given: a requirement with a lambda constraint
- When: the model is translated
- Then: the constraint is in the text

### TC-SYN-008 – Implies(a, b) gives `a implies b`
- Verifies: REQ-SYN-008
- Given: a requirement with implies
- When: the model is translated
- Then: the implication is written

### TC-SYN-011 – Always(p) gives the marker and p
- Verifies: REQ-SYN-011
- Given: a requirement with always
- When: the model is translated
- Then: the marker and the plain expression are written

### TC-WRT-004 – Structure and requirements of the example equal the golden file
- Verifies: REQ-WRT-004
- Given: the structure and the requirement model of the example (stand-ins)
- When: write_structure is run with both
- Then: the text equals the golden file byte for byte

### TC-WRT-005 – The example gives two warnings, one per requirement with prose
- Verifies: REQ-WRT-005
- Given: the example requirements
- When: they are written
- Then: there is one warning for each of REQ-T-001 and REQ-T-002

### TC-LIB-013 – A class derived from Attribute is valid
- Verifies: REQ-LIB-013
- Given: `class Request(Attribute): ...` in a module that imports Attribute from snakeoil
- When: the module is imported
- Then: the class exists and is a subclass of Attribute

### TC-LIB-014 – A class derived from PortDef is valid
- Verifies: REQ-LIB-014
- Given: `class RequestPort(PortDef)` with the member `request: Port[Out, Request]`
- When: the module is imported
- Then: the class exists and is a subclass of PortDef

### TC-LIB-015 – Conjugate[P] passes strict mypy
- Verifies: REQ-LIB-015
- Given: a part class with the member `request_port: Conjugate[RequestPort]` in a file
- When: strict mypy is run on the file
- Then: it reports no findings

### TC-LIB-016 – connect passes strict mypy
- Verifies: REQ-LIB-016
- Given: a part class with two nested parts and `person_to_lamp = connect(Person.request_port, Lamp.request_port)`
- When: strict mypy is run on the file
- Then: it reports no findings, and `connect` returns without error when called with two values

### TC-LIB-017 – The lamp example passes strict mypy and the style check
- Verifies: REQ-LIB-017
- Given: the example `examples/lamp_structure.pyoil` copied to a .py file
- When: strict mypy and ruff (the rules of the project) are run on the copy
- Then: both report no findings

### TC-LIB-018 – A class derived from Action is a valid class
- Verifies: REQ-LIB-018
- Given: a file with `class A(Action)` holding the nested class `class B(Action)`, importing Action from snakeoil
- When: the file is imported
- Then: no error is raised and A and B are classes

### TC-LIB-019 – Parameter annotations pass strict mypy
- Verifies: REQ-LIB-019
- Given: a file with the action class holding `light: Param[Out, Light]`, `glow: Param[In, Light]`, `cmd: In` and `result: Out`
- When: strict mypy is run on it
- Then: mypy reports no findings

### TC-LIB-020 – Flow and perform pass strict mypy
- Verifies: REQ-LIB-020
- Given: a file with an action class using `x = flow(A.p, B.q)`, a part class using the statements `perform(u.A)` and `perform(u.A, p=port.f)`, and `y = connect(X.p, Y.q, perform=u.f)`
- When: strict mypy is run on it
- Then: mypy reports no findings

### TC-LIB-021 – The action look-alike passes strict mypy and the style check
- Verifies: REQ-LIB-021
- Given: the example `examples/lamp_actions.pyoil` copied to a .py file
- When: strict mypy and ruff (the rules of the project) are run on the copy
- Then: both report no findings

### TC-LIB-022 – Base classes StateMachine and State
- Verifies: REQ-LIB-022
- Given: a file with `class GameFlow(StateMachine)` holding the nested class `class Idle(State)`, importing both from snakeoil
- When: the file is imported
- Then: no error is raised and GameFlow and Idle are classes

### TC-LIB-023 – Decorators pass strict mypy
- Verifies: REQ-LIB-023
- Given: a file with a state machine whose state Running has a method under `@on_entry` and one under `@on_exit`, and a method under `@transition(Idle, Running, trigger=lambda g: g.key_in == "space")` and one under `@transition(Running, Over)`
- When: strict mypy is run on it
- Then: mypy reports no findings

### TC-LIB-024 – The Snake model passes strict mypy and the style check
- Verifies: REQ-LIB-024
- Given: the example `examples/snake.pyoil` (written in T-33) copied to a .py file
- When: strict mypy and ruff (the rules of the project) are run on the copy
- Then: both report no findings

### TC-SRD-014 – An attribute definition is read
- Verifies: REQ-SRD-014
- Given: a file with `class Beam(Attribute): ...` at line 4
- When: it is read
- Then: the model has one attribute definition Beam at line 4 and no problem

### TC-SRD-015 – A port definition with two features
- Verifies: REQ-SRD-015
- Given: a file with `class DrivePort(PortDef)` having `speed: Port[In, float]` and `state: Port[Out, str]`
- When: it is read
- Then: the model has one port definition DrivePort with the features (speed, in, float) and (state, out, str) in this order

### TC-SRD-016 – A typed port usage
- Verifies: REQ-SRD-016
- Given: a port definition RequestPort and a part Person with the member `request_port: RequestPort`
- When: it is read
- Then: Person has the port usage request_port typed RequestPort, not conjugated

### TC-SRD-017 – A conjugated port usage
- Verifies: REQ-SRD-017
- Given: the same with the member `request_port: Conjugate[RequestPort]`
- When: it is read
- Then: the member is a port usage typed RequestPort, conjugated

### TC-SRD-018 – Nested part usages
- Verifies: REQ-SRD-018
- Given: a part Room with nested parts Person and Lamp, and Lamp with a nested part Bulb
- When: it is read
- Then: Room has the usages person and lamp in this order, lamp has the usage bulb, each with its own members, and Room is the only part definition

### TC-SRD-019 – An interface
- Verifies: REQ-SRD-019
- Given: Room with the nested parts Person and Lamp (each with a port request_port) and `person_to_lamp = connect(Person.request_port, Lamp.request_port)` at line 15
- When: it is read
- Then: Room has an interface person_to_lamp with the ends (Person, request_port) and (Lamp, request_port) at line 15

### TC-SRD-020 – An unknown interface end is an error
- Verifies: REQ-SRD-020
- Given: the same Room with `connect(Person.nothing, Lamp.request_port)` at line 15
- When: it is read
- Then: one error names `Person.nothing` at line 15, and Room has no interface

### TC-SRD-021 – Conjugate of a non-port is an error
- Verifies: REQ-SRD-021
- Given: a part with `a: Conjugate[float]` at line 8 and `b: Conjugate[Room]` (a part) at line 9
- When: it is read
- Then: two errors name float and Room at lines 8 and 9

### TC-SRD-022 – Unsupported member of a definition is an error
- Verifies: REQ-SRD-022
- Given: an Attribute class with `x: float` at line 5 and a PortDef class with `y: float` at line 9
- When: it is read
- Then: two errors name x at line 5 and y at line 9

### TC-SRD-023 – Interface ends must be direct nested parts that come first
- Verifies: REQ-SRD-020
- Given: a part Room with a connect at line 9 that names the nested part A, which comes at line 10; and a part with a connect over the path `Outer.Inner.p`
- When: it is read
- Then: one error per end names it at the statement line, and no interface is read

### TC-SRD-024 – Nested class that is no part usage
- Verifies: REQ-SRD-023, REQ-SRD-018
- Given: a part with the nested class `E(Part, metaclass=type)` at line 5
- When: it is read
- Then: one error names E at line 5

### TC-SRD-025 – Malformed interface statements
- Verifies: REQ-SRD-024
- Given: a part with `a, b = connect(A.p, B.p)` and one with `c = snakeoil.connect(A.p, A.p)`
- When: it is read
- Then: one error each at the statement line; the message of the second names connect

### TC-SRD-026 – A port connected to itself
- Verifies: REQ-SRD-025
- Given: a part with the nested part A (port p) and `echo = connect(A.p, A.p)` at line 12
- When: it is read and written
- Then: one warning names echo at line 12 and the text has `interface echo connect a.p to a.p;`

### TC-SRD-027 – Connect outside a part class
- Verifies: REQ-SRD-026
- Given: `x = connect(Room.A.p, Room.A.p)` at the top level at line 12
- When: it is read
- Then: one error names x at line 12

### TC-SRD-028 – Ignored top-level statements
- Verifies: REQ-SRD-027
- Given: a file with a docstring, two imports, `y = 5` at line 4, `print("hi")` at line 5 and a function at line 6
- When: it is read
- Then: three warnings, at lines 4, 5 and 6, the third saying the function has no mark, and none for the docstring and the imports

### TC-SRD-029 – Default on a port definition feature
- Verifies: REQ-SRD-028
- Given: a port definition with `a: Port[Out, float] = 1.0` at line 5
- When: it is read
- Then: one error names a at line 5

### TC-SRD-030 – Action definition and nested actions
- Verifies: REQ-SRD-029, REQ-SRD-030
- Given: a file with `class IlluminateRegion(Action)` at module level, holding the nested classes `SendOnOffCmd(Action)` and `ProduceDirectedLight(Action)`
- When: it is read
- Then: one action definition IlluminateRegion with the action usages sendOnOffCmd and produceDirectedLight in source order, and no problem

### TC-SRD-031 – Action parameters
- Verifies: REQ-SRD-031
- Given: the nested actions `SendOnOffCmd` with `on_off_cmd: Param[Out, OnOffCmd]`, `ProduceDirectedLight` with `on_off_cmd: In` and `light: Param[Out, Light]`, where OnOffCmd and Light are attribute definitions of the model
- When: it is read
- Then: three parameters: on_off_cmd out with type OnOffCmd, on_off_cmd in without a type, light out with type Light

### TC-SRD-032 – Succession flow
- Verifies: REQ-SRD-032
- Given: an action class with the nested actions SendOnOffCmd and ProduceDirectedLight, and `on_off_cmd_flow = flow(SendOnOffCmd.on_off_cmd, ProduceDirectedLight.on_off_cmd)` at line 12
- When: it is read
- Then: one flow named on_off_cmd_flow from SendOnOffCmd/on_off_cmd to ProduceDirectedLight/on_off_cmd at line 12

### TC-SRD-033 – Action usage statement
- Verifies: REQ-SRD-033
- Given: the action class IlluminateRegion and `illuminate_region = IlluminateRegion()` at the top level at line 20
- When: it is read
- Then: one action usage illuminate_region of type IlluminateRegion at line 20

### TC-SRD-034 – Perform in a part
- Verifies: REQ-SRD-034
- Given: a part with the port on_off_cmd_port (feature on_off_cmd) and the statement `perform(illuminate_region.SendOnOffCmd, on_off_cmd=on_off_cmd_port.on_off_cmd)` at line 9, where SendOnOffCmd has the out parameter on_off_cmd
- When: it is read
- Then: one perform of illuminate_region and SendOnOffCmd with the binding on_off_cmd = on_off_cmd_port.on_off_cmd, direction out, at line 9

### TC-SRD-035 – Perform in an interface
- Verifies: REQ-SRD-035
- Given: a part with the nested parts User and Flashlight and `user_to_flashlight = connect(User.on_off_cmd_port, Flashlight.on_off_cmd_port, perform=illuminate_region.on_off_cmd_flow)`
- When: it is read
- Then: one interface user_to_flashlight holding the perform of on_off_cmd_flow of illuminate_region

### TC-SRD-036 – Unknown action or parameter
- Verifies: REQ-SRD-036
- Given: `perform(illuminate_region.Nothing)` at line 9, a flow with the end `SendOnOffCmd.nothing` at line 12, and a perform binding `nothing=on_off_cmd_port.on_off_cmd` at line 10
- When: it is read
- Then: one error each, naming Nothing, nothing and nothing, at the line of the statement

### TC-SRD-037 – Binding value that is no port feature
- Verifies: REQ-SRD-037
- Given: a perform with the binding `on_off_cmd=5` at line 9 and one with `on_off_cmd=other_part.port.feature` at line 10
- When: it is read
- Then: one error each at the line of the perform; no binding is read from them

### TC-SRD-038 – Malformed action statement
- Verifies: REQ-SRD-038
- Given: `flow(SendOnOffCmd.on_off_cmd)` at line 12 in an action class, `perform()` at line 9 in a part, and `x = IlluminateRegion(1)` at line 21 at the top level
- When: it is read
- Then: one error each at its line, and nothing is read from the three statements

### TC-SRD-039 – Nested class that is no action
- Verifies: REQ-SRD-039
- Given: an action class with the nested classes `E(Part)` at line 5, `F(Action, Part)` at line 6 and `G(Action, metaclass=type)` at line 7
- When: it is read
- Then: one error each, naming E, F and G at its line; no nested action is read from them

### TC-SRD-040 – Flow end through nested levels
- Verifies: REQ-SRD-040
- Given: an action class with `flow(A.B.p, C.q)` at line 15
- When: it is read
- Then: one error at line 15 and no flow is read

### TC-SRD-041 – Module-level class with Action and another base
- Verifies: REQ-SRD-041
- Given: the module-level classes `X(Action, Part)` at line 3 and `Y(Action, metaclass=type)` at line 6
- When: it is read
- Then: one error each, naming X at line 3 and Y at line 6; no action definition is read

### TC-SRD-042 – A part is no parameter type
- Verifies: REQ-SRD-031
- Given: a part class `Lamp`, an action class with `lamp: Param[In, Lamp]` at line 8 and `level: Param[In, float]`
- When: it is read
- Then: one error naming Lamp at line 8, no parameter lamp, and the parameter level of type float

### TC-SRD-043 – A default on an action parameter is an error
- Verifies: REQ-SRD-031 (A-14)
- Given: an action class with `p: Param[In, Cmd] = 3` at line 8 and `q: In`
- When: it is read
- Then: one error naming p at line 8; the parameter q is read and p is not

### TC-SRD-044 – A malformed flow end is reported once
- Verifies: REQ-SRD-038 (A-14)
- Given: an action class with the nested actions A and B and `bad = flow(A, B)` at line 11
- When: it is read
- Then: one error naming bad at line 11 (not one error per end) and no flow is read

### TC-SRD-045 – A flow end must come before the flow
- Verifies: REQ-SRD-032 (A-14)
- Note: SysML allows the forward reference; the error is the Python rule that a name is defined before it is used (decision of maldun, 2026-11-28)
- Given: an action class with the nested action B, then `late = flow(C.p, B.p)` at line 8, then the nested action C
- When: it is read
- Then: one error naming C at line 8 and no flow is read

### TC-SRD-046 – A member typed by a scalar, unit type or attribute definition is an error
- Verifies: REQ-SRD-004 (A-15)
- Given: a part class with the members `q: float` at line 15, `t: Celsius` at line 16, `g: Glow` at line 17, `lamp: Lamp` and `r: attribute[float]`, where Celsius is a unit type, Glow an attribute definition and Lamp a part class
- When: it is read
- Then: one error each for q, t and g naming the member, at its line; lamp and r are read

### TC-SRD-047 – State machine classes
- Verifies: REQ-SRD-047
- Given: `class GameFlow(StateMachine)` at line 12 with `subject = SnakeGame`, SnakeGame a part class
- When: it is read
- Then: the model has one state machine GameFlow at line 12 with the subject SnakeGame and no problem

### TC-SRD-048 – States and the initial state
- Verifies: REQ-SRD-048
- Given: a state machine with the nested classes `Idle(State)` with `initial = True`, `Running(State)` and `Over(State)` in this order
- When: it is read
- Then: three states in the order Idle, Running, Over; Idle is the initial state

### TC-SRD-049 – Entry and exit actions
- Verifies: REQ-SRD-049
- Given: the state Running with `@on_entry def reset_score(g): g.score = 0` and `@on_exit def save_highscore(g): ...`
- When: it is read
- Then: the entry action reset_score and the exit action save_highscore of Running, each with the source text of its body, and no problem

### TC-SRD-050 – Transitions
- Verifies: REQ-SRD-050
- Given: `@transition(Idle, Running)` on `def begin(g)` and `@transition(Running, Over)` on `def crash(g)`
- When: it is read
- Then: the transition begin from Idle to Running and the transition crash from Running to Over, each at its line

### TC-SRD-051 – Guards and triggers
- Verifies: REQ-SRD-051
- Given: `@transition(Idle, Running, trigger=lambda g: g.key_in == "space")` on `def begin(g): return g.ok`, and `@transition(Running, Over)` on `def crash(g): return g.wall_hit or g.self_hit`
- When: it is read
- Then: begin has the trigger `keyIn == "space"` and the guard `ok`; crash has the guard `wallHit or selfHit` and no trigger; the feature paths start at the subject

### TC-SRD-052 – Missing or wrong subject
- Verifies: REQ-SRD-052
- Given: the machine A at line 3 without `subject`, and the machine B at line 9 with `subject = int`
- When: it is read
- Then: one error each, naming A at line 3 and B at line 9

### TC-SRD-053 – Not exactly one initial state
- Verifies: REQ-SRD-053
- Given: the machine A at line 3 whose states have no `initial`, and the machine B at line 12 with `initial = True` on its states S and T
- When: it is read
- Then: one error naming A, and one error naming B and the states S and T

### TC-SRD-054 – Unknown source or target
- Verifies: REQ-SRD-054
- Given: a transition `go` at line 15 with `@transition(Idle, Elsewhere)` where Elsewhere is a state of another machine, and a transition `back` at line 18 with `@transition(Nowhere, Idle)` where Nowhere is no class
- When: it is read
- Then: one error naming go and Elsewhere at line 15, and one naming back and Nowhere at line 18; no transition is read from them

### TC-SRD-055 – Guard outside the subset or off the subject
- Verifies: REQ-SRD-055
- Given: the transitions `a` with a body of two statements at line 8, `b` returning `[x for x in g.items]` at line 12, `c` returning `h.key_in == "a"` (h is no parameter) at line 16 and `d` returning `g.nothing` (not a feature of the subject) at line 20
- When: it is read
- Then: one error each, naming the transition and the construct, at its line; no guard is read from them

### TC-SRD-056 – Malformed state machine class
- Verifies: REQ-SRD-056
- Given: the classes `A(StateMachine, Part)` at line 3, a machine with the nested class `E(Part)` at line 8, the state `F(State, Part)` at line 9, two states named Idle at lines 10 and 11, and a `@transition(Idle)` with one argument at line 14
- When: it is read
- Then: one error each, naming the class or the decorator at its line; nothing is read silently

### TC-SRD-057 – A second entry or exit action is an error
- Verifies: REQ-SRD-057
- Given: a state with the entry actions `one` and `two` and the exit actions `three` and `four`, each at its own line
- When: it is read
- Then: one error naming `two` and one naming `four`, each at its line; the state has the actions `one` (entry) and `three` (exit)

### TC-SRD-058 – Constructs that would be lost are errors
- Verifies: REQ-SRD-058, REQ-SRD-048
- Given: a machine with a method under two `@transition` decorators, an `async def` under `@transition`, a method of the machine under `@on_entry`, and a second `subject = G`; a second machine whose initial state is written `initial: bool = True`
- When: it is read
- Then: one error each, naming the method (or the machine) at its line; the annotated form gives the initial state and no problem

### TC-RDR-011 – The lamp example is read as a whole
- Verifies: REQ-RDR-011
- Given: the example `examples/lamp_structure.pyoil`
- When: read_model is run on it
- Then: two attribute definitions, two port definitions, the part Room with the usages person, lamp, wall and the interface person_to_lamp, and no problem

### TC-RDR-012 – The action look-alike is read as a whole
- Verifies: REQ-RDR-012
- Given: the example `examples/lamp_actions.pyoil`
- When: read_model is run on it
- Then: one action definition Illuminate with the nested actions press, radiate and receive, the parameters request out typed Request, request in untyped, glow out typed Glow and glow in typed Glow, the flows request_flow and glow_flow, one action usage illuminate of Illuminate, the performs of press (person), radiate (lamp, two bindings, directions in and out) and receive (wall), two interfaces each with the perform of its flow, and no problem

### TC-RDR-013 – The Snake model is read as a whole
- Verifies: REQ-RDR-013
- Given: the example `examples/snake.pyoil`
- When: read_model is run on it
- Then: one state machine GameFlow at its line with the subject SnakeGame; the states idle (initial), running (entry action reset_score, exit action save_highscore) and over; the transitions begin (idle to running, guard on `keyIn == "space"`) and crash (running to over, guard `wallHit or selfHit`); and no problem

### TC-SWR-017 – Attribute definition
- Verifies: REQ-SWR-016
- Given: an attribute definition Glow
- When: it is written
- Then: the text has `attribute def Glow;`

### TC-SWR-018 – Port definition with features
- Verifies: REQ-SWR-017
- Given: a port definition DrivePort with the features (speed, in, float) and (state, out, str)
- When: it is written
- Then: the text has `port def DrivePort {` with `in speed : Real;` and `out 'state' : String;` and `}` (state is a SysML keyword, so the writer quotes it, REQ-SWR-013)

### TC-SWR-019 – Typed and conjugated port usages
- Verifies: REQ-SWR-018
- Given: a part with the port usage request_port typed RequestPort and one conjugated
- When: it is written
- Then: the text has `port requestPort : RequestPort;` and `port requestPort : ~RequestPort;` inside the part

### TC-SWR-020 – Nested part usages
- Verifies: REQ-SWR-019
- Given: a part Room with the nested part ReflectingSource (one conjugated port glow_port of type GlowPort) and in it a nested part Spot (one attribute size of type float)
- When: it is written
- Then: the text has `part reflectingSource {` one step deeper than `part def Room {`, its port line `port glowPort : ~GlowPort;`, then `part spot {` with `attribute size : Real;` one step deeper again, each closed with `}`

### TC-SWR-021 – Interface
- Verifies: REQ-SWR-020
- Given: an interface person_to_lamp with the ends (Person, request_port) and (Lamp, request_port)
- When: it is written
- Then: the text has `interface personToLamp connect person.requestPort to lamp.requestPort;`

### TC-SWR-022 – Order of definitions
- Verifies: REQ-SWR-021
- Given: a model whose source has the part Room first and then the attribute definition Request and the port definition RequestPort
- When: it is written
- Then: the text has `part def Room` before `attribute def Request;` before `port def RequestPort`

### TC-SWR-023 – Port definitions of nested ports and usage names
- Verifies: REQ-SWR-008, REQ-SWR-019
- Given: a part Heater with the nested part Coil that has a declarative port power_on, and a nested part named Spot
- When: it is written
- Then: the text has `port def HeaterCoilPowerOnPort {`, the port usage `port powerOn : HeaterCoilPowerOnPort;` inside `part coil {`, and `part spot {`

### TC-SWR-024 – Action definitions
- Verifies: REQ-SWR-022
- Given: an action definition IlluminateRegion with a nested action SendOnOffCmd that has one out parameter on_off_cmd of type OnOffCmd
- When: it is written
- Then: the text has `action def IlluminateRegion {` and, one step deeper, `action sendOnOffCmd {` with `out onOffCmd : OnOffCmd;` one step deeper again, each closed with `}`

### TC-SWR-025 – Parameters
- Verifies: REQ-SWR-023
- Given: a nested action with the typed out parameter light of type Light and the untyped in parameter on_off_cmd
- When: it is written
- Then: the text has `out light : Light;` and `in onOffCmd;`

### TC-SWR-026 – Succession flows
- Verifies: REQ-SWR-024
- Given: an action IlluminateRegion with the nested actions ProduceDirectedLight and ReflectLight and the flow light_flow from ProduceDirectedLight.light to ReflectLight.light
- When: it is written
- Then: inside `action def IlluminateRegion {` the text has `succession flow lightFlow from produceDirectedLight.light to reflectLight.light;`

### TC-SWR-027 – Action usages
- Verifies: REQ-SWR-025
- Given: the action definition IlluminateRegion and the usage illuminate_region of it
- When: it is written
- Then: the text has `action illuminateRegion : IlluminateRegion;` directly after the closing `}` of the definition

### TC-SWR-028 – Performs
- Verifies: REQ-SWR-026
- Given: a part with the port on_off_cmd_port, a perform of illuminate_region.SendOnOffCmd with the out binding on_off_cmd = on_off_cmd_port.on_off_cmd, and a perform of illuminate_region.ReflectLight without a binding
- When: it is written
- Then: the text has `perform illuminateRegion.sendOnOffCmd {` with `out onOffCmd = onOffCmdPort.onOffCmd;` one step deeper and `}`, and `perform illuminateRegion.reflectLight;`

### TC-SWR-029 – Performs in interfaces
- Verifies: REQ-SWR-027
- Given: an interface user_to_flashlight between User.on_off_cmd_port and Flashlight.on_off_cmd_port with the perform of the flow on_off_cmd_flow of illuminate_region
- When: it is written
- Then: the text has the line `interface userToFlashlight connect user.onOffCmdPort to flashlight.onOffCmdPort {` without a semicolon, then `perform illuminateRegion.onOffCmdFlow;` one step deeper, then `}`

### TC-SWR-030 – Order of action definitions
- Verifies: REQ-SWR-028
- Given: a model whose source has the part Context first, then the action definition IlluminateRegion, the usage illuminate_region, and the port definition OnOffCmdPort
- When: it is written
- Then: the text has `part def Context` before `action def IlluminateRegion` before `action illuminateRegion : IlluminateRegion;` before `port def OnOffCmdPort`

### TC-SWR-031 – Name collisions in actions
- Verifies: REQ-SWR-029
- Given: an action with the parameters `my_x` and `myX`, and two action usages `my_use` and `myUse`
- When: it is written
- Then: one error naming `my_x` and `myX` and one naming `my_use` and `myUse`; no text is presented as valid

### TC-SWR-032 – Action usage against a package definition
- Verifies: REQ-SWR-029
- Given: the attribute definition `glow`, the action definition G with the usage `glow` at line 4, and the action definition `act9` with the usage `act9` at line 5
- When: it is written
- Then: one error naming the usage and the definition `glow`, and one naming the usage and the definition `act9`, at the usage lines; no text is presented as valid

### TC-SWR-033 – Reserved names of action members
- Verifies: REQ-SWR-012
- Given: an action with the parameter `start` at line 2 and the nested action `self` at line 3 with the parameter `start` at line 4
- When: it is written
- Then: three warnings, at lines 2, 3 and 4, no error, and the text is still written

### TC-SWR-034 – State definition with the subject reference
- Verifies: REQ-SWR-030
- Given: the state machine GameFlow with the subject SnakeGame and no states
- When: it is written
- Then: the text has `state def GameFlow {` with `ref snakeGame : SnakeGame;` one step deeper and `}`

### TC-SWR-035 – States and the entry transition
- Verifies: REQ-SWR-031
- Given: the state machine with the states idle (initial), running and over
- When: it is written
- Then: the text has `entry; then idle;` followed by `state idle;`, `state running;` and `state over;`, each one step deeper than the `state def` line, in this order

### TC-SWR-036 – Entry and exit actions
- Verifies: REQ-SWR-032
- Note: the format of the comment with the body is proposed, to be confirmed by maldun
- Given: the state running with the entry action reset_score (body `g.score = 0`) and the exit action save_highscore (body `...`)
- When: it is written
- Then: the text has `state running {` with `entry action resetScore; // g.score = 0` and `exit action saveHighscore; // ...` one step deeper and `}`

### TC-SWR-037 – Transitions with conditions
- Verifies: REQ-SWR-033
- Given: the transitions begin (idle to running, trigger `keyIn == "space"`, no guard), crash (running to over, guard `wallHit or selfHit`) and both (idle to over, trigger `keyIn == "q"`, guard `wallHit`)
- When: it is written
- Then: the text has `transition begin first idle if snakeGame.keyIn == "space" then running;`, `transition crash first running if snakeGame.wallHit or snakeGame.selfHit then over;` and `transition both first idle if snakeGame.keyIn == "q" and snakeGame.wallHit then over;`

### TC-SWR-038 – Order of state definitions
- Verifies: REQ-SWR-034
- Given: a model whose source has the state machine GameFlow first, then the part SnakeGame, then the port definition KeyPort
- When: it is written
- Then: the text has `state def GameFlow` before `part def SnakeGame` before `port def KeyPort`

### TC-SWR-039 – Names in state machines
- Verifies: REQ-SWR-035
- Given: a machine with the states `my_state` and `myState` at lines 4 and 5, a transition `start` at line 9, and a machine named like the part SnakeGame at line 20
- When: it is written
- Then: one error naming `my_state` and `myState`, one naming the machine and the part SnakeGame, and one warning for `start` (reserved name) at line 9; no text is presented as valid

### TC-SWR-040 – The subject reference has a leading underscore
- Verifies: REQ-SWR-036
- Given: the part `gadget`, the part `Gadget` and the part `do`, each with a machine on it
- When: it is written
- Then: no error; the references are `ref _gadget : gadget;`, `ref _Gadget : Gadget;` and `ref _do : 'do';`

### TC-WRT-006 – The lamp example is written as the golden text
- Verifies: REQ-WRT-006
- Given: the structure model of the lamp example (built by hand as a stand-in for the reader)
- When: write_structure is run
- Then: the text equals the text of TC-TRN-004 byte for byte

### TC-WRT-007 – The action look-alike is written as the golden text
- Verifies: REQ-WRT-007
- Given: the structure model of the action look-alike (built by hand as a stand-in for the reader)
- When: write_structure is run
- Then: the text equals the text of TC-TRN-005 byte for byte

### TC-WRT-008 – The Snake model is written as the golden text
- Verifies: REQ-WRT-008
- Given: the structure model of the Snake model (built by hand as a stand-in for the reader)
- When: write_structure is run
- Then: the text equals the text of TC-TRN-006 byte for byte

### TC-TRN-004 – The lamp example is translated
- Verifies: REQ-STR-011, REQ-STR-012, REQ-STR-013, REQ-STR-014, REQ-STR-015
- Given: `examples/lamp_structure.pyoil`
- When: `translate` is run on it
- Then: the exit code is 0 and the output is exactly:
```
package LampStructure {
    private import ScalarValues::*;

    attribute def Request;

    attribute def Glow;

    port def RequestPort {
        out request : Request;
    }

    port def GlowPort {
        out glow : Glow;
    }

    part def Room {
        part person {
            port requestPort : RequestPort;
        }
        part lamp {
            port requestPort : ~RequestPort;
            port glowPort : GlowPort;
        }
        part wall {
            port glowPort : ~GlowPort;
        }
        interface personToLamp connect person.requestPort to lamp.requestPort;
    }
}
```

### SMOKE-TRN-002 – The pilot accepts the translated lamp example
- Verifies: REQ-WRT-006
- Given: the output of TC-TRN-004 written to a file
- When: the real pilot checks it (`snakeoil.refcheck check`)
- Then: the verdict is ACCEPTED

### TC-TRN-005 – The action look-alike is translated
- Verifies: REQ-STR-016, REQ-STR-017, REQ-STR-018, REQ-STR-019, REQ-STR-020
- Given: `examples/lamp_actions.pyoil`
- When: `translate` is run on it
- Then: the exit code is 0 and the output is exactly:
```
package LampActions {
    private import ScalarValues::*;

    attribute def Request;

    attribute def Glow;

    port def RequestPort {
        out request : Request;
    }

    port def GlowPort {
        out glow : Glow;
    }

    action def Illuminate {
        action press {
            out request : Request;
        }
        action radiate {
            in request;
            out glow : Glow;
        }
        action receive {
            in glow : Glow;
        }
        succession flow requestFlow from press.request to radiate.request;
        succession flow glowFlow from radiate.glow to receive.glow;
    }
    action illuminate : Illuminate;

    part def Room {
        part person {
            port requestPort : RequestPort;
            perform illuminate.press {
                out request = requestPort.request;
            }
        }
        part lamp {
            port requestPort : ~RequestPort;
            port glowPort : GlowPort;
            perform illuminate.radiate {
                in request = requestPort.request;
                out glow = glowPort.glow;
            }
        }
        part wall {
            port glowPort : ~GlowPort;
            perform illuminate.receive {
                in glow = glowPort.glow;
            }
        }
        interface personToLamp connect person.requestPort to lamp.requestPort {
            perform illuminate.requestFlow;
        }
        interface lampToWall connect lamp.glowPort to wall.glowPort {
            perform illuminate.glowFlow;
        }
    }
}
```

### TC-TRN-006 – The Snake model is translated
- Verifies: REQ-BEH-001, REQ-BEH-002, REQ-BEH-003, REQ-BEH-004, REQ-BEH-005, REQ-BEH-006
- Note: the golden text is a sketch of the target form (pilot spike 2026-11-28); it is fixed when `examples/snake.pyoil` exists, together with the amended TC-BEH-006
- Given: `examples/snake.pyoil` (written in T-33): the part SnakeGame with the attributes keyIn (String), wallHit and selfHit (Boolean), and the state machine GameFlow of TC-RDR-013
- When: `translate` is run on it
- Then: the exit code is 0 and the output is exactly:
```
package Snake {
    private import ScalarValues::*;

    part def SnakeGame {
        attribute keyIn : String;
        attribute wallHit : Boolean;
        attribute selfHit : Boolean;
    }

    state def GameFlow {
        ref snakeGame : SnakeGame;
        entry; then idle;
        state idle;
        state running {
            entry action resetScore; // ...
            exit action saveHighscore; // ...
        }
        state over;
        transition begin first idle if snakeGame.keyIn == "space" then running;
        transition crash first running if snakeGame.wallHit or snakeGame.selfHit then over;
    }
}
```

### TC-BEH-006 – The subject is declared and guards read from it
- Verifies: REQ-BEH-006 (A-16)
- Given: a model with the part SnakeGame (attribute keyIn of type String) and the state machine GameFlow with `subject = SnakeGame` and the transition `begin` with the trigger `lambda g: g.key_in == "space"`
- When: `translate` is run on it
- Then: the exit code is 0; the text has `ref snakeGame : SnakeGame;` as the first line of `state def GameFlow` and `snakeGame.keyIn == "space"` in the transition; no attribute is declared in the state definition for the guard

### TC-BEH-001 – A machine and its states are written as a state definition
- Verifies: REQ-BEH-001
- Given: `examples/snake.pyoil` (the machine GameFlow with the states Idle (initial), Running and Over)
- When: `translate` is run on it
- Then: the text has `state def GameFlow {` and, inside it, the states `state idle;`, `state running {` (with a body) and `state over;`, and no other state

### TC-BEH-002 – The initial state is the target of the entry transition
- Verifies: REQ-BEH-002
- Given: `examples/snake.pyoil` (the machine GameFlow with the states Idle (initial), Running and Over)
- When: `translate` is run on it
- Then: the line `entry; then idle;` is the first line after the reference in `state def GameFlow`, before `state idle;`, and Running and Over are not the target

### TC-BEH-003 – Entry and exit actions
- Verifies: REQ-BEH-003
- Given: `examples/snake.pyoil` (the machine GameFlow with the states Idle (initial), Running and Over) where Running has the methods `reset_score` under `@on_entry` and `save_highscore` under `@on_exit`
- When: `translate` is run on it
- Then: the state `running` has the lines `entry action resetScore; // ...` and `exit action saveHighscore; // ...`, and the states idle and over have no action

### TC-BEH-004 – Transitions
- Verifies: REQ-BEH-004
- Given: `examples/snake.pyoil` (the machine GameFlow with the states Idle (initial), Running and Over) with the transitions begin (Idle to Running) and crash (Running to Over)
- When: `translate` is run on it
- Then: the text has `transition begin first idle if snakeGame.keyIn == "space" then running;` and `transition crash first running if snakeGame.wallHit or snakeGame.selfHit then over;`, in this order, after the states

### TC-BEH-005 – Trigger and guard are one condition
- Verifies: REQ-BEH-005
- Given: a model with the part SnakeGame (attributes key_in of type str and over of type bool), the machine GameFlow with the states Idle (initial), Running and Over, the transition `begin` from Idle to Running with the trigger `lambda g: g.key_in == "space"` and the guard `return not g.over`, and the transition `crash` from Running to Over with the guard `return g.over`
- When: `translate` is run on it
- Then: the text has `transition begin first idle if snakeGame.keyIn == "space" and not snakeGame.over then running;` and `transition crash first running if snakeGame.over then over;`

### TC-REF-006 – The pilot accepts the Snake output
- Verifies: REQ-REF-006
- Given: the output of TC-TRN-006 written to a file (SMOKE-TRN-004 is the automated check of this scenario)
- When: the real pilot checks it (`snakeoil.refcheck check`)
- Then: the verdict is ACCEPTED, with the state definition, the states, the actions and the two transitions in the model

### SMOKE-TRN-003 – The pilot accepts the translated action look-alike
- Verifies: REQ-WRT-007
- Given: the output of TC-TRN-005 written to a file
- When: the real pilot checks it (`snakeoil.refcheck check`)
- Then: the verdict is ACCEPTED

### SMOKE-TRN-004 – The pilot accepts the translated Snake model
- Verifies: REQ-REF-006, REQ-WRT-008
- Given: the output of TC-TRN-006 written to a file
- When: the real pilot checks it (`snakeoil.refcheck check`)
- Then: the verdict is ACCEPTED

### TC-REF-004 – The Flashlight structure half is accepted
- Verifies: REQ-REF-004
- Given: the ports of the OMG Flashlight example in `third_party/omg-ports/` (not committed; each part of the check is skipped if its port is absent): `flashlight_structure.pyoil` (structure half) and, from slice 5, `flashlight.pyoil` (structure and actions)
- When: each is translated and the result is checked by the pilot
- Then: the verdict is ACCEPTED, and the deviations of `docs/deviations.md` (D-1 to D-7) are the only differences from the example

### TC-LIB-025 – Ref and Many types
- Verifies: REQ-LIB-025
- Given: a module importing Ref and Many from snakeoil with the annotations `Ref[Person]`, `Many[Wheel]`, `Many[Wheel, Literal[4]]` and `Many[Cylinder, Literal[4], Literal[6]]` on part members
- When: the module is imported
- Then: it imports without error and the four annotations are valid

### TC-LIB-026 – Abstract decorator
- Verifies: REQ-LIB-026
- Given: a part class Vehicle decorated with `@abstract`
- When: the module is imported
- Then: the name Vehicle is bound to the same class that was decorated, and it is still derived from Part

### TC-LIB-027 – Subsets and redefines markers
- Verifies: REQ-LIB-027
- Given: a class with the member `parts` and `eng: Engine = subsets("parts")`, and a subclass of Engine with `cyl = redefines(Engine.cyl)`
- When: the module is imported
- Then: it imports without error; subsets and redefines are importable from snakeoil

### TC-LIB-028 – Structure forms pass the strict type check
- Verifies: REQ-LIB-028
- Given: a model with `driver: Ref[Person]`, `@abstract`, `wheels: Many[Wheel, Literal[4]] = subsets("parts")` and `small_eng: SmallEngine = redefines(Vehicle.eng)` where SmallEngine derives from Engine, copied to a .py file
- When: strict mypy and ruff (the rules of the project) are run on the copy
- Then: both report no findings

### TC-LIB-029 – Corpus structure examples pass the checks
- Verifies: REQ-LIB-029
- Given: `examples/corpus_parts.pyoil`, `corpus_generalization.pyoil`, `corpus_subsetting.pyoil` and `corpus_redefinition.pyoil` (written in slice 7) copied to .py files
- When: strict mypy and ruff are run on each copy
- Then: both report no findings for each

### TC-SRD-059 – Attribute definition members
- Verifies: REQ-SRD-059
- Given: `class VehicleStatus(Attribute)` with `gear_setting: attribute[int]` at line 5 and `accelerator_position: attribute[float]` at line 6
- When: it is read
- Then: the attribute definition has two members: gear_setting (Integer) at line 5 and accelerator_position (Real) at line 6, in this order, and no problem

### TC-SRD-060 – Attribute typed by an attribute class
- Verifies: REQ-SRD-060
- Given: a part Vehicle with `status: attribute[VehicleStatus]` (VehicleStatus is an attribute class of the model) and a part Other at line 12 with `x: attribute[Missing]` (no such class)
- When: it is read
- Then: Vehicle has the attribute status typed by VehicleStatus; one error naming Missing at line 12

### TC-SRD-061 – Reference parts
- Verifies: REQ-SRD-061
- Given: the part classes Person and Vehicle, Vehicle with `driver: Ref[Person]` at line 7
- When: it is read
- Then: Vehicle has the part usage driver typed Person, marked as reference, at line 7; a member `eng: Engine` has no mark

### TC-SRD-062 – Abstract part classes
- Verifies: REQ-SRD-062
- Given: `@abstract class Vehicle(Part)` and `class Engine(Part)`
- When: it is read
- Then: Vehicle is an abstract part definition and Engine is not

### TC-SRD-063 – General types
- Verifies: REQ-SRD-063
- Given: the part classes Vehicle, HumanDrivenVehicle(Vehicle), PoweredVehicle(Vehicle), `HumanDrivenPoweredVehicle(HumanDrivenVehicle, PoweredVehicle)` and `Engine(Part)`
- When: it is read
- Then: the general types are none for Vehicle and Engine, Vehicle for the next two, and HumanDrivenVehicle then PoweredVehicle for the last one; no problem

### TC-SRD-064 – Wrong base of a part class
- Verifies: REQ-SRD-064
- Given: `class X(Vehicle, int)` at line 9
- When: it is read
- Then: one error naming X at line 9

### TC-SRD-065 – Multiplicity
- Verifies: REQ-SRD-065
- Given: the members `parts: Many[VehiclePart]`, `wheels: Many[Wheel, Literal[4]]` and `cyl: Many[Cylinder, Literal[4], Literal[6]]`
- When: it is read
- Then: the bounds are lower 0 and unbounded upper, 4 and 4, and 4 and 6; no problem

### TC-SRD-066 – Wrong multiplicity
- Verifies: REQ-SRD-066
- Given: `a: Many[Wheel, Literal[6], Literal[4]]` at line 5 and `b: Many[Wheel, 4]` at line 6
- When: it is read
- Then: one error naming a at line 5 and one naming b at line 6

### TC-SRD-067 – Subsets
- Verifies: REQ-SRD-067
- Given: a part with `parts: Many[VehiclePart]` and `eng: Engine = subsets("parts")`
- When: it is read
- Then: the usage eng has the subsetted member name parts; the value is not evaluated (a call with a side effect in the source never runs)

### TC-SRD-068 – Subsets of an unknown member
- Verifies: REQ-SRD-068
- Given: a part with `eng: Engine = subsets("parts")` at line 8 and no member `parts`
- When: it is read
- Then: one error naming eng and parts at line 8

### TC-SRD-069 – Redefines
- Verifies: REQ-SRD-069
- Given: `Vehicle` with `eng: Engine` and `SmallVehicle(Vehicle)` with `small_eng: SmallEngine = redefines(Vehicle.eng)`
- When: it is read
- Then: the usage small_eng of SmallVehicle redefines the member eng of Vehicle

### TC-SRD-070 – Redefines of an unknown member
- Verifies: REQ-SRD-070
- Given: `x: Cylinder = redefines(Engine.cyl)` at line 15 in a class that does not derive from Engine, and `y: Engine = redefines(Vehicle.nothing)` at line 20 in a class derived from Vehicle; in another model `redefines(Sport.engine)` in a class derived from Sport, which inherits `engine` from Car
- When: each is read
- Then: one error naming x at line 15 and one naming y at line 20; the other model has no problem, and its usage redefines `engine` as with `redefines(Car.engine)`

### TC-RDR-014 – The corpus structure examples are read as a whole
- Verifies: REQ-RDR-014
- Given: `examples/corpus_parts.pyoil`, `corpus_generalization.pyoil`, `corpus_subsetting.pyoil` and `corpus_redefinition.pyoil`
- When: read_model is run on each
- Then: parts: the attribute definition VehicleStatus with two members, the part Vehicle with mass, status, eng and the reference driver, and no problem; generalization: the abstract Vehicle and the general types of the three derived parts; subsetting: parts as `[*]`, eng and trans subsetting it, wheels as `[4]` subsetting it; redefinition: smallEng and bigEng redefining eng, cyl as `[4..6]` and its two redefinitions with `[4]` and `[6]`

### TC-SWR-041 – Attribute definition members
- Verifies: REQ-SWR-037
- Given: the attribute definition VehicleStatus with the members gear_setting (Integer) and accelerator_position (Real)
- When: it is written
- Then: the text has `attribute def VehicleStatus {` with `attribute gearSetting : Integer;` and `attribute acceleratorPosition : Real;` one step deeper, in this order, and `}`

### TC-SWR-042 – Reference part usages
- Verifies: REQ-SWR-038
- Given: the part Vehicle with the part usage eng (Engine) and the reference part usage driver (Person)
- When: it is written
- Then: the text has `part eng : Engine;` and `ref part driver : Person;` inside `part def Vehicle {`

### TC-SWR-043 – Abstract part definitions
- Verifies: REQ-SWR-039
- Given: the abstract part definition Vehicle without members and the part definition Engine without members
- When: it is written
- Then: the text has `abstract part def Vehicle {` and `part def Engine {`, each followed by `    }` (an empty part keeps the braces, as in slice 2)

### TC-SWR-044 – General types
- Verifies: REQ-SWR-040
- Given: the part definitions PoweredVehicle (general type Vehicle, with a member) and HumanDrivenPoweredVehicle (general types HumanDrivenVehicle and PoweredVehicle, no member)
- When: it is written
- Then: the text has `part def PoweredVehicle :> Vehicle {` and `part def HumanDrivenPoweredVehicle :> HumanDrivenVehicle, PoweredVehicle {`

### TC-SWR-045 – Multiplicity
- Verifies: REQ-SWR-041
- Given: the part usages parts (Vehicle part, unbounded), wheels (Wheel, 4 to 4) and cyl (Cylinder, 4 to 6)
- When: it is written
- Then: the text has `part parts : VehiclePart[*];`, `part wheels : Wheel[4]` and `part cyl : Cylinder[4..6];`

### TC-SWR-046 – Subsets
- Verifies: REQ-SWR-042
- Given: the part usage eng (Engine) that subsets the member `parts`, and wheels (Wheel, 4) that subsets `parts`
- When: it is written
- Then: the text has `part eng : Engine subsets parts;` and `part wheels : Wheel[4] subsets parts;`

### TC-SWR-047 – Redefines
- Verifies: REQ-SWR-043
- Given: the usage small_eng (SmallEngine) that redefines eng, and the usage cyl (Cylinder, 4 to 4) that redefines cyl
- When: it is written
- Then: the text has `part smallEng : SmallEngine redefines eng;` and `part cyl : Cylinder[4] redefines cyl;`

### TC-WRT-009 – The corpus structure examples are written as the golden text
- Verifies: REQ-WRT-009
- Given: the structure models of training 02 to 05 (built by hand as stand-ins for the reader)
- When: write_structure is run on each
- Then: each text equals its golden text of TC-TRN-007 byte for byte

### TC-TRN-007 – The corpus structure examples are translated
- Verifies: REQ-STR-021, REQ-STR-022, REQ-STR-023, REQ-STR-024, REQ-STR-025, REQ-STR-026, REQ-STR-027
- Note: the golden texts are `tests/helpers/golden/corpus_parts.sysml`, `corpus_generalization.sysml`, `corpus_subsetting.sysml`, `corpus_redefinition.sysml` and `same_name_redefinition.sysml`; they follow the target forms of PRT-13 to PRT-17 with the writer's order of definitions (attribute definitions first, parts in source order, an empty part ends with `;`) and were accepted by the real pilot on 2026-11-29
- Given: `examples/corpus_parts.pyoil`, `corpus_generalization.pyoil`, `corpus_subsetting.pyoil` and `corpus_redefinition.pyoil`, and a model whose member `cyl` redefines the member `cyl` of its general type
- When: `translate` is run on each
- Then: the exit code is 0 and each output equals its golden file

### TC-REF-007 – The pilot accepts the structure examples
- Verifies: REQ-REF-007
- Given: the outputs of TC-TRN-007 written to files (SMOKE-TRN-005 is the automated check of this scenario)
- When: the real pilot checks each (`snakeoil.refcheck check`)
- Then: the verdict is ACCEPTED for each, with the definitions, usages, reference parts, general types, multiplicities, subsettings and redefinitions in the model

### SMOKE-TRN-005 – The pilot accepts the translated corpus structure examples
- Verifies: REQ-REF-007, REQ-WRT-009
- Given: the outputs of TC-TRN-007 written to files
- When: the real pilot checks each (`snakeoil.refcheck check`)
- Then: the verdict is ACCEPTED for each

### TC-LIB-030 – Library modules
- Verifies: REQ-LIB-030
- Given: a file with `from snakeoil.lib.isq import TorqueValue`, `from snakeoil.lib.scalar_values import Integer` and `x: attribute[TorqueValue]` in a part
- When: strict mypy is run on it
- Then: it reports no findings; TorqueValue is an attribute class

### TC-LIB-031 – Visibility decorators
- Verifies: REQ-LIB-031
- Given: `@private class A(Part)` and `@public class B(Part)`
- When: the module is imported and strict mypy is run
- Then: A and B are the classes themselves (`A.__name__` is `A`) and mypy reports no findings

### TC-LIB-032 – Comment, doc and public_import
- Verifies: REQ-LIB-032
- Given: the four calls with a class A
- When: they are run
- Then: each returns None; mypy accepts `Comment1 = comment("t")` as an assignment

### TC-LIB-033 – Corpus package examples pass the checks
- Verifies: REQ-LIB-033
- Given: the three originals (written in slice 8) copied to .py files
- When: strict mypy and ruff are run on each copy
- Then: both report no findings for each

### TC-RDR-015 – The corpus package examples are read as a whole
- Verifies: REQ-RDR-015
- Given: `examples/corpus_packages.pyoil`, `corpus_comments.pyoil` and `corpus_documentation.pyoil`
- When: read_model is run on each
- Then: packages: the public import of ISQ::TorqueValue, the private part Automobile, the aliases Car (of Automobile) and Torque (of ISQ::TorqueValue) and the package documentation; comments: the named comment Comment1, the comment about Automobile and a comment about the alias Car; documentation: the documentation of Automobile and of the alias Car; no problem for any

### TC-SRD-071 – Library import
- Verifies: REQ-SRD-071
- Given: `from snakeoil.lib.isq import TorqueValue` at line 3 and `from snakeoil.lib.scalar_values import Integer` at line 4
- When: it is read
- Then: two private imports: ISQ::TorqueValue and ScalarValues::Integer, in this order, and no problem

### TC-SRD-072 – Unknown library module
- Verifies: REQ-SRD-072
- Given: `from snakeoil.lib.mass import Kilogram` at line 3
- When: it is read
- Then: one error naming the module mass at line 3; the import is not in the model

### TC-SRD-073 – Module alias and qualified name
- Verifies: REQ-SRD-073
- Given: `import snakeoil.lib.isq as isq` and a part with `torque: attribute[isq.TorqueValue]`
- When: it is read
- Then: the part has the attribute torque typed ISQ::TorqueValue and no import is added to the model

### TC-SRD-074 – Unknown module alias
- Verifies: REQ-SRD-074
- Given: a part with `x: attribute[unknown.Mass]` at line 8 and no import of unknown
- When: it is read
- Then: one error naming unknown at line 8

### TC-SRD-075 – Public import
- Verifies: REQ-SRD-075
- Given: `from snakeoil.lib.isq import TorqueValue`, `from snakeoil.lib.scalar_values import Integer` and `public_import(TorqueValue)`
- When: it is read
- Then: the import of TorqueValue is public and the import of Integer is private

### TC-SRD-076 – Visibility reading
- Verifies: REQ-SRD-076
- Given: the three classes, and `@private class L(Attribute)` and `@private class Q(PortDef)`
- When: it is read
- Then: A is private, B is public, C has none; L and Q are private; no problem

### TC-SRD-077 – Misused visibility mark
- Verifies: REQ-SRD-077
- Given: a part class with `@private()` at line 6, `@private class S(Action)` at line 9 and the statement `public_import(Missing)` at line 12
- When: it is read
- Then: three errors at lines 6, 9 and 12, each naming the class or the name

### TC-SRD-078 – Alias reading
- Verifies: REQ-SRD-078
- Given: the part class Automobile, `import snakeoil.lib.isq as isq`, `Car = Automobile` at line 8 and `Torque = isq.TorqueValue` at line 9
- When: it is read
- Then: the aliases Car (of Automobile) at line 8 and Torque (of ISQ::TorqueValue) at line 9, in this order, and no problem

### TC-SRD-079 – Bad alias
- Verifies: REQ-SRD-079
- Given: the part class Automobile, `Car = Unknown` at line 8, `Car = Automobile` at line 9 and `Car = Automobile` at line 10
- When: it is read
- Then: an error naming Unknown at line 8 and an error naming Car at line 10; the alias at line 9 is read

### TC-SRD-080 – Docstring reading
- Verifies: REQ-SRD-080
- Given: a module with a docstring and the classes `Automobile(Part)`, `Status(Attribute)` and `Link(PortDef)` with docstrings, a class `Plain(Part)` without one and a class `Blank(Part)` with a docstring of only blank lines
- When: it is read
- Then: the package and the three definitions have their documentation; Plain and Blank have none; no problem

### TC-SRD-081 – Order of documentation lines
- Verifies: REQ-SRD-081
- Given: a part class whose docstring is `First line.`, an empty line and `Second.`, indented by four spaces
- When: it is read
- Then: the documentation of the part has the three lines in this order, without the indentation

### TC-SRD-082 – Comment reading
- Verifies: REQ-SRD-082
- Given: `comment("Unnamed.")` at line 5 and `Comment1 = comment("Named.")` at line 6
- When: it is read
- Then: an unnamed comment with the text Unnamed. at line 5 and a comment named Comment1 with the text Named. at line 6, in this order

### TC-SRD-083 – Comment about an element
- Verifies: REQ-SRD-083
- Given: the part class Automobile, `Car = Automobile` and the two comment statements
- When: it is read
- Then: one comment about Automobile and one about the alias Car, with their texts

### TC-SRD-084 – Documentation of an alias
- Verifies: REQ-SRD-084
- Given: the part class Automobile, `Car = Automobile` and `doc("Alias doc.", about=Car)`
- When: it is read
- Then: the alias Car has the documentation `Alias doc.` and no problem

### TC-SRD-085 – Bad comment or doc
- Verifies: REQ-SRD-085
- Given: the part class Automobile, `comment(5)` at line 6, `comment("t", about=Missing)` at line 7 and `doc("t", about=Automobile)` at line 9
- When: it is read
- Then: three errors at lines 6, 7 and 9

### TC-WRT-010 – The corpus package examples are written as the golden text
- Verifies: REQ-WRT-010
- Given: the structure models of the three package originals (built by hand as stand-ins for the reader)
- When: write_structure is run on each
- Then: each text equals its golden text of TC-TRN-008 byte for byte

### TC-SWR-048 – Imports
- Verifies: REQ-SWR-044
- Given: a model with the imports of ISQ::TorqueValue and ScalarValues::Integer, both private
- When: it is written
- Then: the lines `private import ScalarValues::*;`, `private import ISQ::TorqueValue;` and `private import ScalarValues::Integer;` follow each other under the package line

### TC-SWR-049 – Public import
- Verifies: REQ-SWR-045
- Given: a model with the public import of ISQ::TorqueValue
- When: it is written
- Then: the text has `public import ISQ::TorqueValue;` and no `private import ISQ::TorqueValue;`

### TC-SWR-050 – Visibility keyword
- Verifies: REQ-SWR-046
- Given: the part Automobile marked private, the attribute definition Status marked public, the port definition Link marked private and the part Engine unmarked
- When: it is written
- Then: the text has `private part def Automobile {`, `public attribute def Status;`, `private port def Link {` and `part def Engine {`

### TC-SWR-051 – Alias
- Verifies: REQ-SWR-047
- Given: a model with the part Automobile, the alias Car of it and the alias Torque of ISQ::TorqueValue
- When: it is written
- Then: the text has `alias Car for Automobile;` and `alias Torque for ISQ::TorqueValue;`, each after a blank line

### TC-SWR-052 – Alias body
- Verifies: REQ-SWR-048
- Given: the aliases Car (with the documentation `Alias doc.`), Auto (with the comment `Alias note.`) and Torque (with neither)
- When: they are written
- Then: `alias Car for Automobile {` with `doc /* Alias doc. */` inside, `alias Auto for Automobile {` with `comment /* Alias note. */` inside and `alias Torque for ISQ::TorqueValue;`

### TC-SWR-053 – Documentation block
- Verifies: REQ-SWR-049
- Given: a model with the package documentation `Package doc.` and a part Automobile with the documentation lines `One.` and `Two.`
- When: it is written
- Then: the line `doc /* Package doc. */` follows the package line, and the part has `doc /*`, ` * One.`, ` * Two.` and ` */` as its first lines, indented under it

### TC-SWR-054 – Comments
- Verifies: REQ-SWR-050
- Given: a model with the comment Comment1 (`Named.`) and the comment about Automobile (`About.`)
- When: it is written
- Then: the text has `comment Comment1 /* Named. */` and `comment about Automobile /* About. */`, each after a blank line

### TC-SWR-055 – Qualified library type
- Verifies: REQ-SWR-051
- Given: a part with the attribute torque typed by the library member ISQ::TorqueValue
- When: it is written
- Then: the part has the line `attribute torque : ISQ::TorqueValue;`

### TC-SWR-056 – Alias name collision
- Verifies: REQ-SWR-052
- Given: a model with two aliases Car of the part Automobile, and the alias Automobile of the part Engine next to the part Automobile
- When: it is written
- Then: an error that names Car twice, and an error that names the alias Automobile and the part Automobile

### TC-SWR-057 – Order of a package
- Verifies: REQ-SWR-053
- Given: a model with a comment, an alias, a part, a public import and the package documentation, given in this order
- When: it is written
- Then: the order in the text is: documentation, standard import, the public import, the part, the alias, the comment

### TC-TRN-008 – The corpus package examples are translated
- Verifies: REQ-STR-028, REQ-STR-029, REQ-STR-030, REQ-STR-031, REQ-STR-032, REQ-STR-033, REQ-STR-034
- Note: the golden texts are `specs/snakeoil/staging/slice8/golden/corpus_packages.sysml`, `corpus_comments.sysml` and `corpus_documentation.sysml` (installed as `tests/helpers/golden/...`); the package carries the docstring of the module as `doc`; each element block follows a blank line; they were accepted by the real pilot on 2026-11-29
- Given: `examples/corpus_packages.pyoil`, `corpus_comments.pyoil` and `corpus_documentation.pyoil`
- When: `translate` is run on each
- Then: the exit code is 0 and each output equals its golden file

### TC-REF-008 – The pilot accepts the package examples
- Verifies: REQ-REF-008
- Given: the outputs of TC-TRN-008 written to files (SMOKE-TRN-006 is the automated check of this scenario)
- When: the real pilot checks each (`snakeoil.refcheck check`)
- Then: the verdict is ACCEPTED for each, with the package documentation, imports, visibility, aliases and comments in the model

### SMOKE-TRN-006 – The pilot accepts the translated corpus package examples
- Verifies: REQ-REF-008, REQ-WRT-010
- Given: the outputs of TC-TRN-008 written to files
- When: the real pilot checks each (`snakeoil.refcheck check`)
- Then: the verdict is ACCEPTED for each

### TC-SRD-086 – Imported name as attribute type
- Verifies: REQ-SRD-086
- Given: `from snakeoil.lib.isq import TorqueValue` and a part with `torque: attribute[TorqueValue]` and `mass: attribute[Unknown]` at line 9
- When: it is read
- Then: the member torque has the type TorqueValue; one error naming Unknown at line 9

### TC-SRD-087 – Unknown library member
- Verifies: REQ-SRD-087
- Note: amendment A-20 (findings of the slice 8 verification)
- Given: `from snakeoil.lib.isq import Nope`, a part member `torque: attribute[isq.Nope]` and `Bad = isq.Nope`; as a counter case the imports of TorqueValue, Integer, Boolean, Real and String and `attribute[isq.TorqueValue]`
- When: it is read
- Then: an error naming Nope at each of the three lines, no import of Nope and no alias; the counter case has the five imports and no problem

### TC-SRD-088 – Taken comment and alias names
- Verifies: REQ-SRD-079, REQ-SRD-088
- Note: amendment A-20 (findings of the slice 8 verification)
- Given: the part Automobile, then `Comment1 = comment("first")`, `Comment1 = comment("second")`, `Automobile = comment(...)`, `Car = Automobile`, `Car = comment(...)`, `Note = comment("a note")`, `Note = Automobile` and `TorqueValue = Automobile` after the import of TorqueValue
- When: it is read
- Then: five errors at the second Comment1, at Automobile, at the comment Car, at the alias Note and at TorqueValue, each naming its name; the comments Comment1 (first) and Note and the alias Car remain

### TC-SRD-089 – Visibility on a nested part or twice
- Verifies: REQ-SRD-077
- Note: amendment A-20 (findings of the slice 8 verification)
- Given: a part Car with a nested class `Wheel(Part)` under `@private`, and a part `Both` under `@private` and `@public`
- When: it is read
- Then: two errors, naming Wheel and Both, at the line of the mark or the class; Both has no visibility

### TC-SRD-090 – An alias is no type name
- Verifies: REQ-SRD-092
- Note: amendment A-20 (findings of the slice 8 verification)
- Given: the part A, the attribute definition M, the aliases `B = A`, `M2 = M`, `T2 = TorqueValue`, then `class C(B)` and a part D with `b: B`, `m: attribute[M2]`, `t: attribute[T2]`
- When: it is read
- Then: four errors at `class C(B)`, `b: B`, `m: attribute[M2]` and `t: attribute[T2]`, each naming its alias and saying it is an alias

### TC-SRD-091 – Name used before its definition
- Verifies: REQ-SRD-091
- Note: amendment A-20 (findings of the slice 8 verification)
- Given: `B = A`, `comment("early", about=A)` and `doc("early", about=Car)` before `class A(Part)` and `Car = A`
- When: it is read
- Then: three errors at the first three lines naming A, A and Car; the error of the doc says that Car is defined later; only the alias Car and no comment remain

### TC-SRD-092 – Unsupported library import forms
- Verifies: REQ-SRD-094
- Note: amendment A-20 (findings of the slice 8 verification)
- Given: one of: `import snakeoil.lib.isq`, `import snakeoil.lib as lib`, `from snakeoil.lib import *`, `from snakeoil.lib.isq import *`, `from snakeoil.lib.isq import TorqueValue as T`
- When: it is read
- Then: one error at the line of the import naming it, and no import in the model

### TC-SRD-093 – Module alias forms
- Verifies: REQ-SRD-073
- Note: amendment A-20 (findings of the slice 8 verification)
- Given: `from snakeoil.lib import isq as q`, `import snakeoil.lib.isq as units` and a part with `a: attribute[q.TorqueValue]` and `b: attribute[units.TorqueValue]`
- When: it is read
- Then: both members have the type ISQ::TorqueValue and there is no problem

### TC-SRD-094 – Alias of an alias
- Verifies: REQ-SRD-078
- Note: amendment A-20 (findings of the slice 8 verification)
- Given: the part A, `B = A` and `C = B`
- When: it is read
- Then: the aliases B (of A) and C (of B), in this order, and no problem

### TC-SRD-095 – String that is no docstring
- Verifies: REQ-SRD-089
- Note: amendment A-20 (findings of the slice 8 verification)
- Given: a module docstring, a part A with `x: attribute[int]` followed by the string `"""Late text."""`, and a second string statement at module level
- When: it is read
- Then: two warnings at the two strings and no error; the module keeps its documentation and A has none

### TC-SRD-096 – Second doc of one alias
- Verifies: REQ-SRD-090
- Note: amendment A-20 (findings of the slice 8 verification)
- Given: the part A, `Car = A`, `doc("first", about=Car)` and `doc("second", about=Car)`
- When: it is read
- Then: one warning naming Car at the second doc; the alias has the documentation `second`

### TC-SRD-097 – Foreign import
- Verifies: REQ-SRD-093
- Note: amendment A-20 (findings of the slice 8 verification); A-90: without the relative import
- Given: `from __future__ import annotations`, `from typing import Literal` and `import os`
- When: it is read
- Then: one warning, at `import os` naming os, and no error

### TC-SRD-098 – Dotted alias target
- Verifies: REQ-SRD-079
- Note: amendment A-20 (findings of the slice 8 verification)
- Given: `Bad = isq.TorqueValue.x`
- When: it is read
- Then: one error naming Bad at its line and no alias

### TC-SWR-058 – Quoted alias and comment names
- Verifies: REQ-SWR-047, REQ-SWR-050
- Note: amendment A-20 (findings of the slice 8 verification)
- Given: a model with a part named part, the alias item of it, a comment named comment and a comment about part
- When: it is written
- Then: the lines `alias 'item' for 'part';`, `comment 'comment' /* Named. */` and `comment about 'part' /* About. */`

### TC-SWR-059 – Comment text form
- Verifies: REQ-SWR-054
- Note: amendment A-20 (findings of the slice 8 verification)
- Given: a one-line comment `x */ y`, a two-line comment with trailing spaces and `*/`, and a one-line comment `a */ b` of an alias
- When: it is written
- Then: `* /` instead of each `*/`, one asterisk line per text line, and no line of the text ends with a space

### TC-SRD-099 – Docstrings of all elements
- Verifies: REQ-SRD-080
- Note: amendment A-21 (finding F-3 of the slice 8 verification, IF-002 v7)
- Given: a module with the unit type `Celsius` (docstring `Degrees.`), the part `Room` with the nested part class `Lamp` (`The lamp.`), the action `Shine` (two lines, `Shines,` and an indented `then stops.`) with the nested action `Glow` (`Gives light.`), and the state machine `Flow` (`The flow.`) with the states `Off` (`Dark.`) and `On` (no docstring)
- When: it is read
- Then: no problem; the documentation is `["Degrees."]`, `["The lamp."]`, `["Shines,", "then stops."]`, `["Gives light."]`, `["The flow."]`, `["Dark."]`, and `On` has none

### TC-SWR-060 – Doc blocks of all elements
- Verifies: REQ-SWR-049
- Note: amendment A-21 (finding F-3 of the slice 8 verification, IF-002 v7)
- Given: a hand-made model whose lines have the unit type, the part, the action and the machine, with the documentation of TC-SRD-099 (the action text `Shines,` / `  then stops.`)
- When: it is written
- Then: `attribute def Celsius :> Real {` with `doc /* Degrees. */` and `}`; the doc block is the first line in the bodies of `action def Shine` (an asterisk block of two lines), `action glow`, `part lamp`, `state def Flow` (before `ref room : Room;`) and `state off`; `state on;` stays without a body; the whole text is the one in the check, which the real pilot accepted

### TC-LIB-034 – Derivation vocabulary
- Verifies: REQ-LIB-034
- Given: `snakeoil` imported with `Requirement`, `Derivation`, `Original`, `Derived`, `usage`, `ref` and `satisfy`
- When: `usage(C)` and `ref(x)` are called, `satisfy(R, by="a.b")` is called with a requirement class, and `Part(sub=Part())` is created
- Then: `usage(C)` is `C`, `ref(x)` is `x`, `satisfy` returns an instance of `R` (a stand-in; it does nothing else), `Part(sub=Part())` gives a part, and mypy accepts `x: Original[R]` and `Derivation(a=b)` with `b` a requirement instance

### TC-LIB-035 – Corpus derivation example passes the checks
- Verifies: REQ-LIB-035
- Given: the shipped original `examples/corpus_derivation.pyoil` copied to a .py file
- When: strict mypy and ruff are run on the copy
- Then: both report no findings

### TC-RDR-016 – The corpus derivation example is read as a whole
- Verifies: REQ-RDR-016
- Given: `examples/corpus_derivation.pyoil`
- When: read_model is run on it
- Then: the part definitions Vehicle, Brakes and Controller; the requirement definitions StopInTime (documentation "The vehicle stops within the allowed distance."), BrakeForce and BrakeResponse; the derivation StopDerivation with the ends stop (original, StopInTime), force and response (derived); the usage vehicle of Vehicle with the usages brakes and controller; the context SafetyCase with the documentation, the reference vehicle, the declarations stop_in_time, brake_force and brake_response with the paths vehicle, vehicle.brakes and vehicle.controller, and one anonymous derivation usage of StopDerivation binding stop to stop_in_time, force to brake_force and response to brake_response; no problem

### TC-SRD-100 – Requirement definition
- Verifies: REQ-SRD-095
- Given: `class StopInTime(Requirement)` with the docstring `The vehicle stops.` at line 5 and `class BrakeForce(Requirement): ...` at line 9
- When: it is read
- Then: two requirement definitions: StopInTime at line 5 with the documentation `["The vehicle stops."]` and BrakeForce at line 9 without documentation; no problem

### TC-SRD-101 – Requirement definition with a member
- Verifies: REQ-SRD-096
- Given: `class StopInTime(Requirement)` at line 5 with the member `subject = Vehicle` at line 6
- When: it is read
- Then: one error at line 5 naming StopInTime and the requirement mark; no requirement definition StopInTime

### TC-SRD-102 – Derivation definition
- Verifies: REQ-SRD-097
- Given: the requirement definitions StopInTime, BrakeForce and BrakeResponse and `class StopDerivation(Derivation)` at line 12 with the members `stop: Original[StopInTime]`, `force: Derived[BrakeForce]` and `response: Derived[BrakeResponse]`
- When: it is read
- Then: the derivation StopDerivation at line 12 with the ends stop (original, StopInTime), force (derived, BrakeForce) and response (derived, BrakeResponse), in this order; no problem

### TC-SRD-103 – Bad derivation definition
- Verifies: REQ-SRD-098
- Given: five derivation classes: D1 with two Derived and no Original, D2 with two Original members and one Derived, D3 with an Original and no Derived, D4 with `stop: Original[Vehicle]` (a part class) and a Derived, D5 with the extra member `x: int`
- When: it is read
- Then: one error naming each of D1 to D5 at the line of its class; none of the five is in the model

### TC-SRD-104 – Part usage
- Verifies: REQ-SRD-099
- Given: the part classes Vehicle, Brakes and Controller, `vehicle = Vehicle(brakes=Brakes(), controller=Controller())` at line 9 and `deep = Vehicle(brakes=Brakes(inner=Controller()))` at line 10
- When: it is read
- Then: the usage vehicle of Vehicle at line 9 with the usages brakes (Brakes) and controller (Controller), and the usage deep of Vehicle at line 10 with brakes holding inner (Controller); no problem

### TC-SRD-105 – Bad part usage
- Verifies: REQ-SRD-100
- Given: the part classes Vehicle and Brakes, `x = Nope()` at line 7, `y = Vehicle(Brakes())` at line 8 and `z = Vehicle(brakes=3)` at line 9
- When: it is read
- Then: one error at each of the lines 7, 8 and 9 naming x, y and z; none of the three is in the model

### TC-SRD-106 – Usage context
- Verifies: REQ-SRD-101
- Given: `@usage class SafetyCase(Part)` at line 14 with the docstring `The satisfaction.`, the reference `vehicle`, the declaration `stop_in_time` and the derivation usage in this order
- When: it is read
- Then: the context SafetyCase at line 14 with the documentation `["The satisfaction."]` and the three members in source order; no problem

### TC-SRD-107 – Reference and satisfy
- Verifies: REQ-SRD-102
- Given: the usage vehicle with the nested usage brakes, `vehicle = ref(vehicle)` at line 16 and `brake_force = satisfy(BrakeForce, by="vehicle.brakes")` at line 17 in a context
- When: it is read
- Then: the reference vehicle at line 16 and the declaration brake_force of BrakeForce at line 17 with the path ["vehicle", "brakes"]; no problem

### TC-SRD-108 – Bad reference or satisfy
- Verifies: REQ-SRD-103
- Given: in contexts, with the usage vehicle (nested usage brakes) at module level: `x = ref(nothing)`, `a = satisfy(BrakeForce, by="vehicle.nothing")`, `b = satisfy(BrakeForce, by="other")`, `c = satisfy(Vehicle, by="vehicle")` (a part class), a second `a = satisfy(BrakeForce, by="vehicle")` in the same context, and as a counter case `d = satisfy(BrakeForce, by="vehicle")` without any reference in its context
- When: it is read
- Then: one error naming the member at its line for each of the first five; the counter case gives no problem (a path may start with a module-level usage)

### TC-SRD-109 – Derivation usage
- Verifies: REQ-SRD-104
- Given: the derivation StopDerivation and in a context the declarations stop_in_time, brake_force and brake_response, the bare call `StopDerivation(response=brake_response, stop=stop_in_time, force=brake_force)` at line 20 and `link = StopDerivation(stop=stop_in_time, force=brake_force, response=brake_force)` at line 21
- When: it is read
- Then: two derivation usages: the first without a name at line 20, the second named link at line 21; both of StopDerivation, with the bindings in the order of the call (the first: response, stop, force); the second binds response to brake_force; no problem

### TC-SRD-110 – Bad derivation usage
- Verifies: REQ-SRD-105
- Given: in a context with the declarations of TC-SRD-109: `Nope(a=b)`, `StopDerivation(stop=stop_in_time, force=brake_force)`, `StopDerivation(stop=stop_in_time, force=brake_force, response=brake_response, extra=brake_force)`, `StopDerivation(stop=stop_in_time, force=brake_force, response=missing)` and `StopDerivation(stop=stop_in_time, force=brake_force, response=3)`
- When: it is read
- Then: one error at the line of each of the five calls naming the usage; none is in the model

### TC-SRD-111 – Unsupported context content
- Verifies: REQ-SRD-106
- Given: a usage context with the declaration brake_force, then `x = 3`, then the declaration brake_response
- When: it is read
- Then: exactly one problem, an error at the line of `x = 3`

### TC-SRD-112 – Taken names of derivation elements
- Verifies: REQ-SRD-107
- Given: `from snakeoil.lib.isq import TorqueValue` at line 6, the part classes Vehicle and Brakes, then `class TorqueValue(Requirement)`, the usage `Vehicle = Brakes()` and the context `@usage class Brakes(Part)`, and as a counter case the usage `vehicle = Vehicle()` (lower case)
- When: it is read
- Then: one error at each of the three later statements naming TorqueValue, Vehicle and Brakes and the line of the first (the import and the two classes); the usage `vehicle` gives no problem

### TC-WRT-011 – The corpus derivation example is written as the golden text
- Verifies: REQ-WRT-011
- Given: the structure model of `examples/corpus_derivation.pyoil`, built by hand with the classes of IF-002 v8 (the reader is not used)
- When: it is written
- Then: the text equals the golden text of TC-TRN-009 byte for byte

### TC-SWR-061 – Requirement definitions
- Verifies: REQ-SWR-055
- Given: the requirement definitions StopInTime with the documentation `The vehicle stops.` and BrakeForce without
- When: it is written
- Then: `requirement def StopInTime {` with `doc /* The vehicle stops. */` and `}`, and `requirement def BrakeForce;`, each after a blank line

### TC-SWR-062 – Derivation definition
- Verifies: REQ-SWR-056
- Given: the derivation StopDerivation with the ends stop (original, StopInTime), force and response (derived, BrakeForce, BrakeResponse)
- When: it is written
- Then: `#derivation connection def StopDerivation {`, the lines `end #original stop : StopInTime;`, `end #derive force : BrakeForce;`, `end #derive response : BrakeResponse;` and `}`

### TC-SWR-063 – Part usage
- Verifies: REQ-SWR-057
- Given: the usage vehicle of Vehicle with the nested usages brakes (Brakes) and controller (Controller), and the usage spare of Brakes without nested usages
- When: it is written
- Then: `part vehicle : Vehicle {` with `part brakes : Brakes;` and `part controller : Controller;` and `}`, and `part spare : Brakes;`

### TC-SWR-064 – Context and reference
- Verifies: REQ-SWR-058
- Given: the context SafetyCase with the documentation `The satisfaction.`, the reference vehicle and nothing else
- When: it is written
- Then: `part safetyCase {`, the line `doc /* The satisfaction. */`, the line `ref :>> vehicle;` and `}`, in this order

### TC-SWR-065 – Satisfy declaration
- Verifies: REQ-SWR-059
- Given: the declarations stop_in_time (StopInTime, vehicle), brake_force (BrakeForce, vehicle.brakes) and brake_response (BrakeResponse, vehicle.controller)
- When: they are written
- Then: `satisfy requirement stopInTime : StopInTime by vehicle;`, `satisfy requirement brakeForce : BrakeForce by vehicle.brakes;` and `satisfy requirement brakeResponse : BrakeResponse by vehicle.controller;`

### TC-SWR-066 – Derivation usage
- Verifies: REQ-SWR-060
- Given: the derivation usage without a name of StopDerivation with the bindings in the order response, stop, force, and the usage link of it with the bindings in the order of the ends
- When: it is written
- Then: `#derivation connection : StopDerivation {` and `#derivation connection link : StopDerivation {`, the first with the end lines of response, stop and force, the second with those of stop, force and response, and `}`

### TC-SWR-067 – Derivation import
- Verifies: REQ-SWR-061
- Given: a model with a derivation definition, a model with only a derivation usage in a context and a model with a requirement definition and no derivation
- When: they are written
- Then: the first two have `private import RequirementDerivation::*;` once, directly after `private import ScalarValues::*;`; the third has no such line

### TC-SWR-068 – Order and collisions
- Verifies: REQ-SWR-062
- Given: a model whose lists hold a context, a part usage, a derivation definition and a requirement definition (the writer gets them by kind, each list in source order), and a second model with the usages Sys1 and sys1
- When: they are written
- Then: the blocks follow after the part definitions in the order requirement definition, derivation definition, usage, context; the second model gives one error naming sys1

### TC-TRN-009 – The corpus derivation example is translated
- Verifies: REQ-STR-035, REQ-STR-036, REQ-STR-037, REQ-STR-038, REQ-STR-039, REQ-STR-040
- Note: the golden text is `specs/snakeoil/staging/slice9/golden/corpus_derivation.sysml` (installed as `tests/helpers/golden/corpus_derivation.sysml`); the package carries the docstring of the module as `doc`; each element block follows a blank line; it was accepted by the real pilot on 2026-12-01
- Given: `examples/corpus_derivation.pyoil`
- When: `translate` is run on it
- Then: the exit code is 0 and the output equals the golden file

### TC-REF-009 – The pilot accepts the derivation example
- Verifies: REQ-REF-009
- Given: the output of TC-TRN-009 written to a file (SMOKE-TRN-007 is the automated check of this scenario)
- When: the real pilot checks it (`snakeoil.refcheck check`)
- Then: the verdict is ACCEPTED, with the requirement definitions, the derivation connection definition, the part usages, the satisfy declarations and the derivation connection usage in the model

### SMOKE-TRN-007 – The pilot accepts the translated corpus derivation example
- Verifies: REQ-REF-009, REQ-WRT-011
- Given: the output of TC-TRN-009 written to a file, and the same text with the derivation usage named `link`
- When: the real pilot checks each (`snakeoil.refcheck check`)
- Then: the verdict is ACCEPTED for each

### TC-SRD-113 – A class without a base is an error
- Verifies: REQ-SRD-108
- Given: after a part class, one of: `class Wheel:` with an attribute, `class Empty: pass`, a class with only a docstring, `class Parentheses():`, `class Keyword(metaclass=type):`, a class with the mistyped decorator `@requirment(id="R-1")`, `@usage class Context:`; and as counter cases a class marked `@requirement`, one marked `@snakeoil.requirement` and a class inside a function
- When: the structure and the requirements are read
- Then: for each of the seven one error at the line of the class, naming it and saying it needs a base class; no error for the counter cases

### TC-TRN-010 – A model with a class without a base is not translated
- Verifies: REQ-SRD-108
- Given: a model file whose only class is `class Wheel:` at line 4
- When: `translate` is run on it with an output file
- Then: exit code 1, nothing on standard output, no output file, and the message names the file, line 4 and Wheel

### TC-REF-010 – The OMG training and derivation examples are accepted
- Verifies: REQ-REF-010
- Given: the ports `package_example`, `comment_example`, `documentation_example`, `part_definition_example`, `generalization_example`, `subsetting_example`, `redefinition_example` and `requirement_derivation_example` in `third_party/omg-ports/` (not committed; a check is skipped if its port is absent)
- When: each is translated and the result is checked by the pilot, and each port copied to a .py file is checked by strict mypy and ruff
- Then: each translation holds the declarations of the example under their names and is ACCEPTED; neither checker reports a finding; the deviations of `docs/deviations.md` are the only differences

### TC-SYN-001 – Only valid Python is accepted
- Verifies: REQ-SYN-001
- Given: a file whose line 1 is `class Lamp(:`
- When: it is translated
- Then: exit code 1, no output, one error with the file, line 1 and the name `syntax`

### TC-SYN-002 – Model code is not executed
- Verifies: REQ-SYN-002
- Given: a model with `os.system("touch ran")` and `open("ran2", "w")` at module level, run in an empty folder
- When: it is translated
- Then: exit code 0
- And: neither `ran` nor `ran2` exists

### TC-SYN-003 – Features without a type annotation are reported
- Verifies: REQ-SYN-003
- Given: three models: a part member `on = 1`; a port function parameter `setpoint` without annotation; a constraint parameter `l` without annotation
- When: each is translated
- Then: exit code 1 and an error at the line of the feature naming `on`, `setpoint` and `l`

### TC-SYN-006 – A state machine is a class with nested states
- Verifies: REQ-SYN-006
- Given: a part Lamp and `class LampFlow(StateMachine)` with `subject = Lamp` and the nested states Off (initial) and On
- When: it is translated
- Then: the text has `state def LampFlow` with `state off;` and `state on;` and `entry; then off;`

### TC-SYN-007 – A declarative port is read
- Verifies: REQ-SYN-007
- Given: the model `lamp.pyoil` (a unit type `Celsius(float)`; a part Sensor with `max_value: attribute[Celsius]`; a part Heater with `sensor: Sensor`, attributes `count` int, `gain` float, `active` bool, `label` str, `power_on: Port[In, bool]` and `@port def status(self, setpoint: Celsius) -> Celsius`)
- When: it is translated
- Then: the text has a port usage `powerOn` whose definition holds `in powerOn : Boolean;`

### TC-SYN-009 – Unit types of the four base types
- Verifies: REQ-SYN-009
- Given: classes derived from int, float, bool and str with the body `pass`, and a part attribute typed by the int one
- When: it is translated
- Then: `attribute def` Count :> Integer, Ratio :> Real, Flag :> Boolean, Tag :> String
- And: the attribute is typed Count

### TC-SYN-010 – A signature port is read
- Verifies: REQ-SYN-010
- Given: the model `lamp.pyoil` (a unit type `Celsius(float)`; a part Sensor with `max_value: attribute[Celsius]`; a part Heater with `sensor: Sensor`, attributes `count` int, `gain` float, `active` bool, `label` str, `power_on: Port[In, bool]` and `@port def status(self, setpoint: Celsius) -> Celsius`)
- When: it is translated
- Then: the definition of the port `status` holds `in setpoint : Celsius;` and `out result : Celsius;`

### TC-STR-001 – One package named after the module
- Verifies: REQ-STR-001
- Given: the model `lamp.pyoil` (a unit type `Celsius(float)`; a part Sensor with `max_value: attribute[Celsius]`; a part Heater with `sensor: Sensor`, attributes `count` int, `gain` float, `active` bool, `label` str, `power_on: Port[In, bool]` and `@port def status(self, setpoint: Celsius) -> Celsius`)
- When: it is translated
- Then: the text has exactly one `package`, `package Lamp {`, and its closing brace is the last line

### TC-STR-002 – The scalar library is imported
- Verifies: REQ-STR-002
- Given: the model `lamp.pyoil` (a unit type `Celsius(float)`; a part Sensor with `max_value: attribute[Celsius]`; a part Heater with `sensor: Sensor`, attributes `count` int, `gain` float, `active` bool, `label` str, `power_on: Port[In, bool]` and `@port def status(self, setpoint: Celsius) -> Celsius`); and the same model with a module docstring
- When: it is translated
- Then: in both texts the first import inside the package is `private import ScalarValues::*;`
- And: without docstring it is the first line inside the package, with docstring only the package's `doc` comes before it

### TC-STR-003 – Scalar types are mapped
- Verifies: REQ-STR-003
- Given: the model `lamp.pyoil` (a unit type `Celsius(float)`; a part Sensor with `max_value: attribute[Celsius]`; a part Heater with `sensor: Sensor`, attributes `count` int, `gain` float, `active` bool, `label` str, `power_on: Port[In, bool]` and `@port def status(self, setpoint: Celsius) -> Celsius`)
- When: it is translated
- Then: `attribute count : Integer;`, `attribute gain : Real;`, `attribute active : Boolean;`, `attribute label : String;`

### TC-STR-004 – Part classes are part definitions
- Verifies: REQ-STR-004
- Given: the model `lamp.pyoil` (a unit type `Celsius(float)`; a part Sensor with `max_value: attribute[Celsius]`; a part Heater with `sensor: Sensor`, attributes `count` int, `gain` float, `active` bool, `label` str, `power_on: Port[In, bool]` and `@port def status(self, setpoint: Celsius) -> Celsius`)
- When: it is translated
- Then: `part def Sensor` and `part def Heater`, and no other part definition

### TC-STR-005 – A member typed by a part is a part usage
- Verifies: REQ-STR-005
- Given: the model `lamp.pyoil` (a unit type `Celsius(float)`; a part Sensor with `max_value: attribute[Celsius]`; a part Heater with `sensor: Sensor`, attributes `count` int, `gain` float, `active` bool, `label` str, `power_on: Port[In, bool]` and `@port def status(self, setpoint: Celsius) -> Celsius`)
- When: it is translated
- Then: `part sensor : Sensor;` inside Heater

### TC-STR-006 – Scalar and unit members are attributes
- Verifies: REQ-STR-006
- Given: the model `lamp.pyoil` (a unit type `Celsius(float)`; a part Sensor with `max_value: attribute[Celsius]`; a part Heater with `sensor: Sensor`, attributes `count` int, `gain` float, `active` bool, `label` str, `power_on: Port[In, bool]` and `@port def status(self, setpoint: Celsius) -> Celsius`)
- When: it is translated
- Then: `attribute maxValue : Celsius;` inside Sensor and `attribute count : Integer;` inside Heater

### TC-STR-007 – Member names in lower camel case, type names unchanged
- Verifies: REQ-STR-007
- Given: the model `lamp.pyoil` (a unit type `Celsius(float)`; a part Sensor with `max_value: attribute[Celsius]`; a part Heater with `sensor: Sensor`, attributes `count` int, `gain` float, `active` bool, `label` str, `power_on: Port[In, bool]` and `@port def status(self, setpoint: Celsius) -> Celsius`)
- When: it is translated
- Then: `max_value` is written `maxValue` and `power_on` is written `powerOn`
- And: Celsius, Sensor and Heater keep their names

### TC-STR-008 – A declarative port
- Verifies: REQ-STR-008
- Given: the model `lamp.pyoil` (a unit type `Celsius(float)`; a part Sensor with `max_value: attribute[Celsius]`; a part Heater with `sensor: Sensor`, attributes `count` int, `gain` float, `active` bool, `label` str, `power_on: Port[In, bool]` and `@port def status(self, setpoint: Celsius) -> Celsius`)
- When: it is translated
- Then: `port def HeaterPowerOnPort` with exactly `in powerOn : Boolean;`
- And: `port powerOn : HeaterPowerOnPort;` inside Heater

### TC-STR-009 – A signature port
- Verifies: REQ-STR-009
- Given: the model `lamp.pyoil` (a unit type `Celsius(float)`; a part Sensor with `max_value: attribute[Celsius]`; a part Heater with `sensor: Sensor`, attributes `count` int, `gain` float, `active` bool, `label` str, `power_on: Port[In, bool]` and `@port def status(self, setpoint: Celsius) -> Celsius`)
- When: it is translated
- Then: `port def HeaterStatusPort` with `in setpoint : Celsius;` then `out result : Celsius;`
- And: `port status : HeaterStatusPort;` inside Heater

### TC-STR-010 – Unit types are attribute definitions
- Verifies: REQ-STR-010
- Given: the model `lamp.pyoil` (a unit type `Celsius(float)`; a part Sensor with `max_value: attribute[Celsius]`; a part Heater with `sensor: Sensor`, attributes `count` int, `gain` float, `active` bool, `label` str, `power_on: Port[In, bool]` and `@port def status(self, setpoint: Celsius) -> Celsius`)
- When: it is translated
- Then: `attribute def Celsius :> Real;`

### TC-DGN-001 – A problem names file, line and element
- Verifies: REQ-DGN-001
- Given: `undef.pyoil` with `level: Brightness` at line 5
- When: it is translated
- Then: exit code 1 and a message with `undef.pyoil`, line 5 and `Brightness`

### TC-DGN-002 – An undefined type is reported
- Verifies: REQ-DGN-002
- Given: the model of TC-DGN-001
- When: it is translated
- Then: the message says that the type `Brightness` is undefined

### TC-DGN-003 – Unsupported constructs are reported
- Verifies: REQ-DGN-003
- Given: models with, one each: a part member without annotation; a class without a base; a top-level statement `y = 5`
- When: each is translated
- Then: a message at the line of the construct for each: an error for the first two, a warning for the third

### TC-DGN-004 – Reserved names are reported
- Verifies: REQ-DGN-004
- Given: a part with the attribute `start` at line 5
- When: it is translated
- Then: exit code 0 and a warning at line 5 naming `start` as used by the SysML libraries

### TC-DGN-005 – No output when there is an error
- Verifies: REQ-DGN-005
- Given: the model of TC-DGN-001
- When: it is translated without -o, and with -o to a path that does not exist
- Then: nothing on standard output
- And: the output file is not created


### TC-DGN-006 – An integer outside the range is an error
- Verifies: REQ-DGN-006
- Given: integers 2147483647, -2147483647, 2147483648, -2147483648 and 10^26 as attribute defaults and in a constraint, a guard and a trigger
- When: the model is read
- Then: the first two are read; each of the others is one error that names the place and the range
- And: a float of 1e300 is read

### TC-DGN-007 – Long names are cut
- Verifies: REQ-DGN-007
- Given: an unsupported statement of 41 characters, one of 40 characters and a hexadecimal literal of 5000 digits in a constraint
- When: the model is read
- Then: the first is named with its first 37 characters and `...`, the second whole, the literal as "a very long number"
### TC-REP-001 – Identical output
- Verifies: REQ-REP-001
- Given: `examples/snake.pyoil` and `examples/thermostat.pyoil`, each copied into two different folders
- When: each copy is translated in its own process, with PYTHONHASHSEED 1 and 2
- Then: the two outputs of each model are equal byte for byte

### TC-REP-002 – Translation needs no network
- Verifies: REQ-REP-002
- Given: `examples/thermostat.pyoil` and a process in which creating a socket raises
- When: it is translated
- Then: exit code 0 and the text equals that of a normal run

### TC-REP-003 – One command per check
- Verifies: REQ-REP-003
- Given: DEV_MODE=local
- When: `./dev --dry-run test`, `lint` and `types` are run
- Then: exit code 0 each, printing `pytest tests`, `ruff check src tests` and `mypy src`

### TC-REP-004 – The container recipe
- Verifies: REQ-REP-004
- Given: `containers/Containerfile` and `requirements-dev.lock`
- When: they are read
- Then: the recipe names Python 3.12 and a Java 21 JDK and installs from the lock
- And: every line of the lock is `name==version` and pytest, ruff and mypy are among them

### TC-REP-005 – The licence of the files
- Verifies: REQ-REP-005
- Given: the files of `src/`, `examples/` and `tools/`, `LICENSE`, `pyproject.toml` and the README
- When: the first lines of each file are read
- Then: every file names `SPDX-License-Identifier: MPL-2.0`
- And: a scan of one file with the line, one with `LGPL-3.0-or-later` and one without any reports the last two
- And: `LICENSE` is the MPL-2.0 text, `pyproject.toml` and the README name MPL-2.0, and no `COPYING` file is left


### TC-ENV-009 – Every package of the lock file has hashes
- Verifies: REQ-ENV-009
- Given: the lock file `requirements-dev.lock` and the Containerfile
- When: both are read
- Then: every requirement is `name==version` followed by `--hash=sha256:` lines with 64 hex digits; pytest, ruff and mypy are listed
- And: the Containerfile installs from the lock file with `--require-hashes`
- And: a lock entry without a hash and one with another hash algorithm are reported

### TC-ENV-010 – The base image is fixed by digest
- Verifies: REQ-ENV-010
- Given: the Containerfile
- When: its `FROM` lines are read
- Then: there is one, it names `temurin:21-jdk-noble` and ends in `@sha256:` and 64 hex digits
- And: a name with a tag only does not match

### TC-CHK-013 – The pilot archive is checked
- Verifies: REQ-CHK-013
- Given: a pin file with the SHA-256 of an archive, and a downloader that serves that archive or another one
- When: the runner prepares the pilot
- Then: the other archive is refused (PilotUnavailable) with both hashes in the message and nothing unpacked
- And: the right archive is unpacked
- And: the committed `tools/pins.toml` has a SHA-256 for the pilot archive

### TC-CHK-014 – The examples archive is checked
- Verifies: REQ-CHK-014
- Given: a pin file with the SHA-256 of a tar, and a downloader that serves that tar compressed at level 1, at level 9, or another tar
- When: the examples are fetched
- Then: both compressions are unpacked and the exit code is 0
- And: the other tar gives exit code 2, a message with both hashes, and no `third_party/omg-examples` folder
- And: the committed `tools/pins.toml` has a SHA-256 for the examples


### TC-CHK-015 – Every container command has the five options
- Verifies: REQ-CHK-015
- Given: a recording engine and a project with a pilot that is not compiled
- When: the runner checks one file
- Then: the compile step and the check each carry `--network none`, `--cap-drop all`, `--security-opt no-new-privileges`, `--read-only` and `--tmpfs /tmp` before the image name
- And: the pilot folder is mounted writable in the compile step and read-only in the check
- And: a command without `--network none` and a check with a writable pilot are reported

### TC-CHK-016 – The real container is closed
- Verifies: REQ-CHK-015
- Given: the real engine and the image of the development environment
- When: a command is started the way the runner starts its commands
- Then: no connection to `1.1.1.1:53` opens, `/` cannot be written and `/tmp` can

### TC-CHK-017 – Names of a translation in the style of the originals
- Verifies: REQ-CHK-017
- Given: texts with names such as `max_safe`, `a__b`, `r1_1`, `a_1`
- When: the names are converted by `tools/model_names.py`
- Then: `max_safe` gives `maxSafe`, `a__b` gives `aB`, `r1_1` stays, `a_1` gives `a1`
- And: a package `my_model` gives `MyModel`; a usage `part Lamp` and its references give `lamp`, a type `: Lamp` and `part def Lamp` stay; `_SnakeGame` gives `snakeGame`
- And: `Heater_Coil_power_on_Port` gives `HeaterCoilPowerOnPort`
- And: the translations of the OMG ports equal their originals after the conversion (TC-REF-010, TC-REF-011, TC-REF-014, TC-REF-023, stage 3)
### TC-REP-006 – The bill of materials matches its sources
- Verifies: REQ-REP-006
- Given: `sbom.cdx.json`, `tools/make_sbom.py`, the lock file, `tools/pins.toml` and the Containerfile
- When: the bill is made again from the sources
- Then: it equals the committed file
- And: every package of the lock file is a component with its version and hashes; the two OMG downloads and the base image are listed
- And: a changed version in the lock file changes the components

### TC-REP-007 – The code standard is a gate of the ladder
- Verifies: REQ-REP-007
- Given: `stages.yaml`, `ruff.toml`, `pyrightconfig.json`, `src` and `tools`
- When: they are read
- Then: the steps format, lint, types, pyright, ty, constants and complexity are there and name src and tools, and complexity has `--max-complexity-allowed 8`
- And: ruff.toml has `max-complexity = 8` and selects C901 and S; pyright includes src and tools; no file has `type: ignore`
- And: a ladder with the limit 12, a ladder without the step `ty` and a file with `type: ignore` are reported
### TC-REF-001 – A file is checked and the verdict reported
- Verifies: REQ-REF-001
- Given: an existing SysML file and a fake runner with the recorded transcripts `accepted_clean` and `rejected_broken`
- When: the file is checked once with each
- Then: the runner gets the file
- And: `ACCEPTED` and exit code 0; `REJECTED`, all 5 messages and exit code 1

### TC-REF-002 – The examples are fetched into an untracked folder
- Verifies: REQ-REF-002
- Given: a temporary root with the pin file and a fake downloader
- When: the examples are fetched
- Then: the example lies under `third_party/omg-examples/<tag>/`
- And: the repository's `.gitignore` excludes `/third_party/`

### TC-REF-003 – The corpus run reports each file
- Verifies: REQ-REF-003
- Given: a list of two existing files and a fake runner answering accepted, then rejected
- When: the corpus is checked
- Then: one verdict line per file with its name, the last line `1 accepted, 1 rejected`, exit code 1

### TC-IFC-001 – Vocabulary: stand-in and real package
- Verifies: IF-001
- Given: the stand-in vocabulary and the package snakeoil
- When: the same checks run against both
- Then: Part, Port, Requirement, StateMachine, implies and always can be imported
- And: a class can derive from Part, Requirement and StateMachine; implies and always can be called

### TC-IFC-003 – SysML text: stand-in and real writer
- Verifies: IF-003
- Given: the stand-in that replays the expected files of the thermostat structure and Snake models, and the real translation of both
- When: the same checks run against both
- Then: the text starts with `package ` or the package's name line and ends with `}` and a line feed, without carriage returns
- And: two requests give the same text, and stand-in and real text are equal

### TC-IFC-005 – Check report: stand-in and real reader of transcripts
- Verifies: IF-005
- Given: the stand-in reports and the reports read from the recorded transcripts `accepted_clean`, `accepted_with_warning`, `rejected_broken`
- When: the same checks run against both
- Then: accepted, accepted, rejected
- And: each message has severity ERROR or WARNING and a text; line and column are both numbers or both empty
- And: a report is accepted exactly if it has no ERROR

### TC-IFC-007 – Behavior model: stand-in and real reader
- Verifies: IF-007
- Given: the stand-in state machines of the Snake example, built from fixed data, and those read from `examples/snake.pyoil`
- When: the same checks run against both
- Then: each machine has a name, a line, a subject that is a part of the model, states with exactly one initial one, and transitions between its own states, in source order
- And: stand-in and real list are equal

### TC-IFC-008 – Fragments: stand-in and real writers
- Verifies: IF-008
- Given: the blocks of the stand-in and the blocks of the requirement writer (thermostat) and the behavior writer (Snake)
- When: each is collected and the two models are written
- Then: every block is a non-empty list of lines indented for the package body, without a package line
- And: each real block is one contiguous piece of the written package, in the order given

### TC-INT-001 – N-0 step 0: walking skeleton, all stand-ins
- Verifies: IF-002, IF-003, IF-005
- Given: stand-ins for vocabulary, structure model, problem sink, SysML text and check report
- When: a model is passed through the chain: structure stand-in, replayed text, recorded check
- Then: the chain ends with an accepted report and no error in the sink

### TC-INT-002 – N-0 step 1: real development environment
- Verifies: REQ-ENV-005
- Given: the chain of step 0 as a script
- When: it is run through `./dev exec` with DEV_MODE=local
- Then: exit code 0 for the working chain, and a non-zero exit code when the script fails

### TC-INT-003 – N-0 step 2: real reference check
- Verifies: IF-003, IF-005
- Given: the replayed SysML text in a file, the real check code and a fake runner with recorded transcripts
- When: the file is checked
- Then: the real report has the same verdict and messages as the report stand-in, for an accepted and a rejected run

### TC-INT-004 – N-0 step 3: real vocabulary
- Verifies: IF-001
- Given: `examples/thermostat_structure.pyoil` and `examples/snake.pyoil` as `.py` copies; the rest as in step 2
- When: strict mypy checks the copies and the chain runs
- Then: no finding, and every name the examples import is provided by the real package
- And: the chain ends accepted

### TC-INT-005 – N-0 step 4: real diagnostics
- Verifies: IF-004
- Given: the chain of step 3 with the real problem sink
- When: a warning and an error are reported into it
- Then: both are listed in order, formatted `file:line:column: kind: message [name]`, and the error flag is set

### TC-INT-006 – N-0 step 5: real reader
- Verifies: IF-002, REQ-SYN-005, REQ-SYN-009
- Given: the real reader on `examples/thermostat_structure.pyoil` and `examples/thermostat.pyoil`, the writer still replayed
- When: they are read
- Then: the structure model equals the structure stand-in
- And: the unit type Celsius and the lambda constraint of REQ-T-002 are in the models, without problems of kind error

### TC-INT-007 – N-0 step 6: the whole translator, no stand-in
- Verifies: IF-003, REQ-TRN-001, REQ-TRN-002, REQ-TRN-003, REQ-RQT-003, REQ-RQT-005, REQ-STR-002, REQ-STR-003, REQ-STR-005, REQ-STR-007, REQ-STR-008, REQ-STR-009, REQ-STR-010, REQ-REF-004, REQ-REF-010
- Given: the examples thermostat, thermostat_structure and snake, a broken model, a missing path and, if present, the OMG ports
- When: each is run through `python -m snakeoil translate` (stage 1) and the outputs are checked by the real pilot (stage 3)
- Then: standard output equals the expected file, and -o writes the same text
- And: exit codes 0, 1 for the broken model and 2 with the path for the missing one
- And: the thermostat text holds the requirement documentation and the `// always` comment
- And: the pilot accepts the outputs and the ports (skipped if absent)

### TC-INT-008 – N-2 step 0: reader skeleton
- Verifies: IF-002, IF-006, IF-007
- Given: the stand-ins of the structure, requirement and behavior models
- When: they are put together for the thermostat and the Snake example
- Then: every requirement subject and every machine subject is a part of the structure model it belongs to

### TC-INT-009 – N-2 step 1: real structure reader
- Verifies: IF-002, REQ-RDR-010
- Given: `examples/thermostat_structure.pyoil`, `examples/snake.pyoil` and a model with a bad construct
- When: they are read and the state machine list is compared apart
- Then: unit types and parts equal the stand-in's
- And: the problem is named after the member concerned

### TC-INT-010 – N-2 step 2: real requirement reader
- Verifies: IF-006
- Given: `examples/thermostat.pyoil` read by the real structure and requirement readers
- When: the requirements are compared
- Then: they equal the requirement stand-in, and every subject is a part the structure reader found

### TC-INT-011 – N-2 step 3: real behavior reader
- Verifies: IF-007
- Given: `examples/snake.pyoil` and a machine whose subject is no part
- When: they are read
- Then: the machines equal the behavior stand-in
- And: one error names the machine and its line

### TC-INT-012 – N-3 step 0: writer skeleton
- Verifies: IF-008
- Given: stand-in blocks for structure, requirements and behavior and the replayed expected text
- When: the blocks are collected in order
- Then: the collected blocks are in the order structure, behavior, requirements, each found in the replayed text

### TC-INT-013 – N-3 step 1: real structure writer
- Verifies: IF-002, IF-003
- Given: the structure stand-in of the thermostat
- When: it is written
- Then: the text equals the expected file of the thermostat structure

### TC-INT-014 – N-3 step 2: real requirement writer
- Verifies: IF-006, IF-008
- Given: the requirement stand-in and its structure model
- When: they are written
- Then: the requirement definitions come after the part definitions, as the blocks of the requirement writer, and each requirement prose gives a warning

### TC-INT-015 – N-3 step 3: real behavior writer
- Verifies: IF-007, IF-008, REQ-WRT-003
- Given: the Snake structure model with the behavior stand-in's machines
- When: it is written (stage 1) and the text is checked by the real pilot (stage 3)
- Then: the text equals the expected file of the Snake model
- And: the pilot accepts it

### TC-SRD-114 – Decorator a class kind does not have is an error
- Verifies: REQ-SRD-109
- Given: `@final` on a part, nested part, unit type, attribute definition, port definition, action, nested action, requirement definition, derivation definition and usage context; `@typing.private` and `@on_entry` on a part; counter cases: a part marked `abstract` and `private`, an attribute definition marked `public`, a usage context
- When: each is read
- Then: for each of the twelve one error at the line of the decorator, naming class and decorator; no problem for the counter cases

### TC-SRD-115 – A class keyword is an error
- Verifies: REQ-SRD-110
- Given: `metaclass=type` on a part, unit type, attribute definition, port definition, requirement definition, derivation definition and usage context; and on an action
- When: each is read
- Then: one error each at the line of the class, naming class and `metaclass`; for the action exactly one error too

### TC-SRD-116 – An extra decorator on a port method is an error
- Verifies: REQ-SRD-111
- Given: a port method marked `@final` and `@port`
- When: it is read
- Then: one error at the line of `@final` naming the method and `final`

### TC-SRD-117 – A class inside a state is an error
- Verifies: REQ-SRD-112
- Given: a state `On` holding `class Dim(State)` and `class Note`
- When: it is read
- Then: two errors, one at each class, naming `On` and the class

### TC-SRD-118 – A machine method without a transition mark is an error
- Verifies: REQ-SRD-113
- Given: machine methods: `switch_on` marked only `@staticmethod`, `go` marked `@transiton(Off, On)`, `wait` async and unmarked
- When: it is read
- Then: one error each at the line of the method, naming it

### TC-SRD-119 – A state method without an action mark is an error
- Verifies: REQ-SRD-114
- Given: state methods: `plain` marked only `@staticmethod`, `enter` marked `@on_entrty`, `move` marked `@transition(Off, On)`
- When: it is read
- Then: one error each at the line of the method, naming it

### TC-SRD-120 – Another statement in a machine body is an error
- Verifies: REQ-SRD-115
- Given: a machine body with `count: int = 1`, `foo = 3`, `import os`, `if True: pass`; counter case: a machine with docstring, subject, `pass`, `...` and a late string
- When: each is read
- Then: four errors at the lines of the statements, naming the machine and the statement; the counter case has one warning (the string) and no error

### TC-SRD-121 – Another statement in a state body is an error
- Verifies: REQ-SRD-116
- Given: a state body with `foo = 3`, `inital = True`, `initial = 1`, `import os`; counter case: states with `initial: bool = True`, `initial = False`, `pass`, `...`
- When: each is read
- Then: four errors at the lines of the statements, naming the state and the statement; no problem for the counter case

### TC-SRD-122 – A decorator on a machine or state class is an error
- Verifies: REQ-SRD-117
- Given: a machine marked `@final` and a state marked `@final`
- When: it is read
- Then: one error at each decorator line, naming the class and `final`

### TC-SRD-123 – An extra decorator on a machine or state method is an error
- Verifies: REQ-SRD-118
- Given: a transition with `@final`, an entry action with `@final`, an exit action with `@transition(Off, On)`; counter case: one method marked `on_entry`, `on_exit` and `staticmethod`
- When: each is read
- Then: one error at each extra decorator, naming method and decorator; no problem for the counter case

### TC-RQR-032 – Another member in a requirement class is an error
- Verifies: REQ-RQR-030
- Given: requirement classes with, one each: a second static method `upper`, `constraint2 = lambda ...`, `x = len("a")`, the misspelled `constrant = lambda ...`, `constraint: object = ...`, `class Extra(Part)`, `import os`; counter cases: docstring with `pass` and `...`; a nested requirement class
- When: the structure and the requirements are read
- Then: one error each at the line of the statement, naming the class and the statement (for `x = len("a")` the error names the value `x`, as REQ-RQR-056 asks); no error for the first counter case; exactly one error for the nested requirement class
- And: the annotated `constraint` gives only one error (the warning that the requirement has no constraint may stand beside it)

### TC-RQR-033 – An extra decorator on a requirement is an error
- Verifies: REQ-RQR-031
- Given: a requirement class marked `@final`; a requirement function that also has `@unsafe`, `@private`, `@abstract` or a second `@requirement`; counter cases: the form `@snakeoil.requirement` alone, and a function with its requirement decorator only
- When: each is read
- Then: one error each at the line of the extra decorator, naming the class or function and the decorator; no error for the counter cases

### TC-RQR-034 – A class keyword on a requirement class is an error
- Verifies: REQ-RQR-032
- Given: a requirement class with `metaclass=type`
- When: it is read
- Then: one error at the line of the class naming it and `metaclass`

### TC-RQR-035 – A late string in a requirement class is a warning
- Verifies: REQ-RQR-033
- Given: a requirement class with a string after its constraint
- When: it is read
- Then: one warning at the line of the string and no error

### TC-RQR-036 – An extra argument of a requirement decorator is an error
- Verifies: REQ-RQR-034
- Given: a requirement class decorated `@requirement(id='X', note='y')`, and a requirement function decorated `@requirement(id='X', foo=1)`
- When: it is read
- Then: one error each, naming the argument `note` or `foo`

### TC-RQR-037 – A wrong form of a constraint method is an error
- Verifies: REQ-RQR-035
- Given: a requirement class with `def constraint(lamp: Lamp, x=1)`, with `-> int`, with `-> None` and with a parameter annotated `int`
- When: it is read
- Then: one error each, naming the method

### TC-TRN-011 – Lost constructs stop the translation
- Verifies: REQ-SRD-112, REQ-SRD-113, REQ-RQR-030
- Given: a model with a requirement class that has a second static method, a state inside a state and a machine method without `@transition`
- When: it is translated with -o
- Then: exit code 1, nothing written, one error for each of the three with file and line

### TC-SRD-124 – The attribute form of a class mark counts as the mark
- Verifies: REQ-SRD-119
- Given: each of `snakeoil.abstract` on a part, `snakeoil.private` on a part and on a port definition, `snakeoil.public` on an attribute definition and `snakeoil.usage` on a usage context, and beside it the same model with the plain mark; misplaced: `snakeoil.private` on a unit type, a nested part, a state machine and a requirement class, `snakeoil.abstract` on a state machine, `snakeoil.usage` on a unit type
- When: both forms are read
- Then: the attribute form gives no problem and the same model as the plain form, with the mark set; each misplaced one gives exactly one error, at the same line as the plain form, naming the class

### TC-SRD-125 – Type parameters, repeated base and port default are errors
- Verifies: REQ-SRD-120
- Given: a class with type parameters, a class that names the same base twice, a part member `Port[...]` with a value
- When: it is read
- Then: one error each, naming the class or member and the construct

### TC-SRD-126 – An assignment target that is not a name is an error
- Verifies: REQ-SRD-121
- Given: a part class with `x, y = 1, 2`, `self.x = 3` and `d['x'] = 3`
- When: it is read
- Then: one error each, naming the target

### TC-SRD-127 – Repeated or mis-annotated initial is an error
- Verifies: REQ-SRD-122
- Given: a state that sets `initial = True` twice, and a state with `initial: int = True`
- When: it is read
- Then: one error each, naming the state

### TC-SRD-128 – A second subject is an error
- Verifies: REQ-SRD-123
- Given: a machine with `subject = Lamp` and a second `subject = Lamp`
- When: it is read
- Then: one error naming the machine

### TC-SRD-129 – Arguments of an entry or exit mark are an error
- Verifies: REQ-SRD-124
- Given: a state with `@on_entry(1)` on one method and `@on_exit(x=2)` on another
- When: it is read
- Then: one error each, naming the method

### TC-SRD-130 – A wrong signature of a guard or an action is an error
- Verifies: REQ-SRD-125
- Given: guards and entry and exit actions with a default value, an extra parameter, a keyword-only parameter, a positional-only parameter, a parameter annotated `int` or `'Lamp'`, and a return annotation `int`; beside them the plain forms with and without annotation and `-> None` for an action
- When: it is read
- Then: one error each for the wrong ones, naming the method at its line; none for the plain forms

### TC-SRD-131 – Part members of a context
- Verifies: REQ-SRD-101
- Given: a class with nested parts, ports, performs, a typed member and a connect with perform, once marked usage and once not
- When: it is read
- Then: the context members equal the members of the part class; no problem

### TC-SRD-132 – Mixed members keep their order
- Verifies: REQ-SRD-101
- Given: a context with a satisfy, a nested part and a reference in this order
- When: it is read
- Then: three members in source order; no problem

### TC-SRD-133 – Taken names in a context
- Verifies: REQ-SRD-126
- Given: a nested part and a satisfy of one name, and a typed member beside a reference of its name
- When: it is read
- Then: one error each, naming the name

### TC-SRD-134 – An example run is an error
- Verifies: REQ-SRD-127
- Given: a model with a part and a state machine, and a top-level function that takes one of them as a parameter
- When: it is read
- Then: one error names the function at its line
- And: a function without a type, with a type outside the model, or with a class of the model only as its result gives no error, only the warning that it has no mark

### TC-SWR-069 – A context is written like a part definition
- Verifies: REQ-SWR-063
- Given: the model of TC-SRD-131, once marked usage and once not
- When: it is translated
- Then: the two texts differ only in `part context {` for `part def Context {`

### TC-SWR-070 – Mixed members are written in order
- Verifies: REQ-SWR-063
- Given: the model of TC-SRD-132
- When: it is translated
- Then: the satisfy line, the nested part and the `ref :>>` line in this order

### TC-SWR-071 – Colliding members of a context
- Verifies: REQ-SWR-064
- Given: a context with the members `max_safe` and `maxSafe`
- When: it is translated
- Then: one error naming both

### TC-TRN-012 – A context is translated
- Verifies: REQ-STR-041
- Given: the model of TC-SRD-131 as a file
- When: it is translated
- Then: exit code 0, nothing reported, `part context {` with `part user {` inside, no `part def Context`

### TC-SWR-072 – Elements keep their order
- Verifies: REQ-SWR-065
- Given: a model that mixes comments, parts, an alias, a requirement, an attribute definition, a state machine and a signature port
- When: it is written
- Then: the elements in the order of the file, the port definition before its part

### TC-SWR-073 – States and transitions keep their order
- Verifies: REQ-SWR-065
- Given: a machine with a state, a transition, a state and a transition
- When: it is written
- Then: the reference and the entry first, then the four in file order

### TC-TRN-013 – Order of the model file
- Verifies: REQ-STR-042
- Given: a model file with comments between its parts
- When: it is written
- Then: exit code 0, the comments and parts in file order

### TC-SWR-074 – A member captures a satisfy path
- Verifies: REQ-SWR-066
- Given: a context member named like the start of a one-step and of a two-step `by` path
- When: it is written
- Then: one error naming the member

### TC-SWR-075 – A member hides a definition or action usage
- Verifies: REQ-SWR-066
- Given: a member named like a requirement definition or an action usage used in its body or below, in a context and a part class
- When: it is written
- Then: one error naming the member

### TC-SWR-076 – Harmless names
- Verifies: REQ-SWR-066
- Given: a `ref` used by a path and a member named like an element not used there
- When: it is written
- Then: no problem

### TC-SWR-077 – Reserved names in a context
- Verifies: REQ-SWR-064
- Given: a member `start` in a part class and in a context
- When: it is written
- Then: one warning each

### TC-SWR-078 – Port method in a context
- Verifies: REQ-SWR-063
- Given: a context with a `@port` method
- When: it is written
- Then: the port definition once, before the context

### TC-SWR-079 – Nested names in a context
- Verifies: REQ-SWR-064
- Given: `max_safe` and `maxSafe` in a nested part of a context
- When: it is written
- Then: one error naming both

### TC-SWR-080 – Subsets in a context
- Verifies: REQ-SRD-101
- Given: a context member with `subsets` of a sibling and of an unknown name
- When: it is written
- Then: the clause written; an error for the unknown name

### TC-REF-011 – Translations equal their references
- Verifies: REQ-REF-011
- Given: the ten corpus and lamp examples and their reference files
- When: the pilot resolves and compares them
- Then: every model equals its reference

### TC-REF-012 – Planted changes are reported
- Verifies: REQ-REF-012
- Given: a model and eight copies, each with one change
- When: the pilot resolves and compares them
- Then: differences for each copy

### TC-REF-013 – Order and layout are no difference
- Verifies: REQ-REF-012
- Given: a model, a reordered and a relaid copy
- When: the pilot resolves and compares them
- Then: no difference

### TC-REF-014 – OMG ports equal their originals
- Verifies: REQ-REF-013
- Given: each port, its fetched original and the rewrite rules (skipped if not fetched)
- When: the pilot resolves and compares them
- Then: no difference

### TC-REF-015 – The Snake game declares the game
- Verifies: REQ-REF-014
- Given: `examples/snake_game.pyoil`
- When: it is translated
- Then: exit 0; board, snake, food, key input, tick, the states, the growth transition and the requirements REQ-SNAKE-001 to 006 are declared; the prose of REQ-SNAKE-001 is warned about

### TC-REF-016 – The pilot accepts the Snake game
- Verifies: REQ-REF-014
- Given: the translation of `examples/snake_game.pyoil`
- When: the pilot checks it
- Then: ACCEPTED

### TC-SWR-081 – Satisfy and derivation members may not hide
- Verifies: REQ-SWR-066
- Given: a satisfy member named like its path or a requirement, a derivation member named like its definition
- When: it is written
- Then: one error each

### TC-SWR-082 – Written and inherited names
- Verifies: REQ-SWR-066
- Given: members named Real, ISQ, like a generated port definition, and an inherited member named like a type
- When: it is written
- Then: one error each

### TC-SWR-083 – Every body
- Verifies: REQ-SWR-066
- Given: such members in a port definition, attribute definition, action, nested part and part usage
- When: it is written
- Then: one error each

### TC-SWR-084 – Perform parameter and port
- Verifies: REQ-SWR-066
- Given: a perform that binds a parameter to a port of the same name
- When: it is written
- Then: one error

### TC-SWR-085 – Names not written hide nothing
- Verifies: REQ-SWR-066
- Given: a member `float` beside a float attribute
- When: it is written
- Then: no error

### TC-SWR-086 – Package, state machine and derivation definition
- Verifies: REQ-SWR-066
- Given: a definition named Real, Integer, Boolean, String or ISQ beside a use of that library type; a transition named like the subject type; an end named like its requirement
- When: it is written
- Then: one error each; no error where the library type is not used

### TC-SWR-087 – Features of the library
- Verifies: REQ-SWR-067
- Given: a usage named start, done, self, subparts, timeSlices or localClock used as the start of a satisfy path or of a perform; the same with parts, items, ports
- When: it is written
- Then: one error naming the usage for the first group; no error for the second

### TC-SWR-088 – Library features in every place
- Verifies: REQ-SWR-067
- Given: for each place of the writer a name that means a feature of the library there (`start`, `self`, `result`, `parts`), and a name that means the model there (`result` in a perform, `actors` as the type of a member, `start` as a subject)
- When: it is written
- Then: one error naming the first; no error for the second; `that` is an error for a ref and none for a perform

### TC-SWR-089 – Names of packages
- Verifies: REQ-SWR-066
- Given: a definition named ScalarValues beside a scalar type; RequirementDerivation, derivation, original or derive beside a derivation; an alias named Real; ISQ beside an alias to an ISQ type or a public import; the same names in a model that does not use the package
- When: it is written
- Then: one error each for the first; none for the second

### TC-SWR-090 – The table equals the pilot
- Verifies: REQ-SWR-067
- Given: the feature names of the kernel and systems libraries of the pinned release, and one probe model for each name and each place
- When: the pilot resolves them
- Then: the names it reads as a feature of the library are the names of the module, place by place

### TC-REF-017 – Changed place or value
- Verifies: REQ-REF-012
- Given: pairs of files that differ in where an element stands, a value or the number of elements
- When: it is compared
- Then: differences for each

### TC-REF-018 – Wrapping is no difference
- Verifies: REQ-REF-012
- Given: a paragraph wrapped at another place
- When: it is compared
- Then: no difference

### TC-REF-019 – Differences the first comparison overlooked
- Verifies: REQ-REF-012
- Given: two unnamed actions of a succession with their documentation swapped; multiplicity bounds `1..2` and `2..1`; a string with layout lines and one without
- When: they are compared
- Then: a difference each

### TC-REF-020 – The same meaning in another form
- Verifies: REQ-REF-012
- Given: `[0..*]` and `[*]`; `[1]` and `[1..1]`; a comment line with and without asterisk or indent
- When: they are compared
- Then: no difference

### TC-REF-021 – Unnamed elements that differ
- Verifies: REQ-REF-012
- Given: `action : A; then action : B;` and the swapped types; unnamed actions with their parameters swapped; the texts `Aa` and `BB` (equal in a 32 bit hash) swapped; a chain `1 then 2 then 1 then 3 then 1` and `1 then 3 then 1 then 2 then 1`
- When: they are compared
- Then: a difference each

### TC-REF-022 – The same meaning inside an unnamed element
- Verifies: REQ-REF-012
- Given: the text of an unnamed action wrapped, with asterisks or trailing blanks; `[1]` and `[1..1]` or `[*]` and `[0..*]` in a part of an unnamed action; unlike unnamed members in another order
- When: they are compared
- Then: no difference

### TC-REF-023 – Ports have the structure of their originals
- Verifies: REQ-REF-015
- Given: each of the nine ports with an original, the fetched original, and the edits of the listed deviations
- When: the pilot resolves the original and the translation and their graphs are compared with the edits
- Then: there is no difference outside the edits and each edit matched its number of places
- And: with any one edit left out the result is not equal

### TC-REF-024 – Planted changes of structure are reported
- Verifies: REQ-REF-016
- Given: a model and eight copies, each with one change: a kind, an attribute, an owner, a typing target, the order of the ends of a connection, a removed member, an added member, a conjugated port made plain
- When: the pilot resolves them and the graphs are compared with the model
- Then: a difference for each copy

### TC-REF-025 – Names and order are no difference
- Verifies: REQ-REF-016
- Given: a model, a copy with every name changed, and a copy with two definitions in the other order
- When: the pilot resolves them and the graphs are compared with the model
- Then: no difference for either copy
- And: the names that differ between matching elements are listed

### TC-CON-001 – A bind statement
- Verifies: REQ-SYN-065, REQ-LIB-041
- Given: the drive: `Motor` with `speed: attribute[float]`, `Gearbox` with `input_speed: attribute[float]`, `Bound` with `motor: Motor = Motor()`, `gearbox: Gearbox = Gearbox()` and `bind(motor.speed, gearbox.input_speed)`
- When: it is translated
- Then: exit code 0 and no message; `Bound` holds one binding of the two speeds

### TC-CON-002 – A value declared from a value
- Verifies: REQ-SYN-066
- Given: the drive, and `Shown` with `motor: Motor = Motor()` and `shown_speed: attribute[float] = motor.speed`
- When: it is translated
- Then: exit code 0 and no message; `shown_speed` is an attribute that equals `motor.speed`

### TC-CON-003 – An end named by the member
- Verifies: REQ-SYN-067, REQ-SRD-133
- Given: a part with `motor: Motor = Motor()` before the `bind`; variants: the member declared after the statement, a `Ref[Motor]` member, a `Many[Motor]` member, and `speed` inherited from a general type of `Motor`
- When: each is read
- Then: the member before the statement and the inherited `speed` give an end with the member name; the three other variants give one error each, naming the end and its line

### TC-CON-004 – An end named by the class
- Verifies: REQ-SYN-068
- Given: the drive with one `motor: Motor` without a value and `bind(Motor.speed, gearbox.input_speed)`
- When: it is translated
- Then: exit code 0 and no message; the binding names `motor`

### TC-CON-005 – An own port as an end
- Verifies: REQ-SYN-069
- Given: `Box` with `reader: Conjugate[P] = P()`, `inner: Inner = Inner()` with `pipe: Conjugate[P]`, and `bind(reader, inner.pipe)`; a variant with `connect(reader, inner.pipe)`; a variant with `bind(own_speed, motor.speed)` for an own attribute
- When: each is translated
- Then: the first gives `bind reader = inner.pipe;`; the two variants end with exit code 1 and an error naming the end

### TC-CON-006 – A value on a part member
- Verifies: REQ-SYN-070
- Given: two models that differ only in `motor: Motor = Motor()` and `motor: Motor`, with no connection
- When: both are translated
- Then: the two results are the same, without a message

### TC-CON-007 – A value on an own port
- Verifies: REQ-SYN-071
- Given: two models that differ only in `reader: Conjugate[P] = P()` and `reader: Conjugate[P]` (also a port without `Conjugate`), with no connection
- When: both are translated
- Then: the two results are the same, without a message

### TC-CON-008 – Connect through a part member
- Verifies: REQ-SYN-072
- Given: `VerificationSkill` defined on its own with port `reader`, used twice as `verifier: VerificationSkill = VerificationSkill()` and `second: ...`; nested part `ExploreSkill` with port `out_code`; `check = connect(ExploreSkill.out_code, verifier.reader)`
- When: it is translated
- Then: exit code 0; the result holds `interface check connect ExploreSkill.out_code to verifier.reader;` and no connection to `second`

### TC-CON-009 – The forms run as Python
- Verifies: REQ-SYN-073, REQ-LIB-042
- Given: the models of TC-CON-001, 002, 005 and 008
- When: each is run by Python
- Then: no exception
- And: `Motor().speed` gives a placeholder that keeps that instance and the name `speed`; `Motor().nothing` raises AttributeError

### TC-CON-010 – The forms pass the checkers
- Verifies: REQ-SYN-074
- Given: the models of TC-CON-001, 002, 005 and 008
- When: ruff, `mypy --strict`, pyright and ty check them
- Then: no finding

### TC-CON-011 – A binding in the result
- Verifies: REQ-STR-044, REQ-SRD-131, REQ-SWR-068
- Given: the drive of TC-CON-001, with a second `bind` of two ports after the first
- When: it is translated
- Then: `part def Bound` holds `bind motor.speed = gearbox.input_speed;` and then the second `bind`, in source order, names as written
- And: the pilot accepts the result with 0 errors and 0 warnings (stage 3)

### TC-CON-012 – A bound attribute in the result
- Verifies: REQ-STR-045, REQ-SRD-132, REQ-SWR-069
- Given: the model of TC-CON-002
- When: it is translated
- Then: `part def Shown` holds `attribute shown_speed : Real = motor.speed;`
- And: the pilot accepts the result with 0 errors and 0 warnings (stage 3)

### TC-CON-013 – An end given by class is written by the member
- Verifies: REQ-STR-046
- Given: `bind(Motor.speed, Gearbox.input_speed)`, `shown_speed: attribute[float] = Motor.speed` and `connect(ExploreSkill.out_code, VerificationSkill.reader)`, each class held by one member
- When: it is translated
- Then: the result names `motor.speed`, `gearbox.input_speed` and `verifier.reader`; `ExploreSkill`, a nested part, keeps its name

### TC-CON-014 – An end that does not exist
- Verifies: REQ-DGN-031
- Given: the drive with `bind(motor.sped, gearbox.input_speed)`; variants with `engine.speed`, an unknown own port, and a value `= motor.sped`
- When: each is translated
- Then: the run ends with exit code 1, writes no output, and reports one error naming the end and its line

### TC-CON-015 – A class held by two members
- Verifies: REQ-DGN-032
- Given: `left: Motor = Motor()`, `right: Motor = Motor()` and `bind(Motor.speed, gearbox.input_speed)`
- When: it is translated
- Then: the run ends with exit code 1, writes no output, and reports one error at that line naming `left` and `right`

### TC-CON-016 – A part member without a value
- Verifies: REQ-DGN-033
- Given: `motor: Motor` without a value, named by `bind(motor.speed, ...)`; variants: named by a declared value and by `connect`
- When: each is translated
- Then: the run ends with exit code 1, writes no output, and reports one error at the line of the use that contains `motor: Motor = Motor()`

### TC-CON-017 – An own port without a value
- Verifies: REQ-DGN-034
- Given: `reader: Conjugate[P]` without a value and `bind(reader, inner.pipe)`
- When: it is translated
- Then: the run ends with exit code 1, writes no output, and reports one error at that line that contains `reader: Conjugate[P] = P()`

### TC-CON-018 – Value types that do not fit
- Verifies: REQ-DGN-035
- Given: bindings and declared values of: `str` with `float`; two unit types `Speed(float)` and `Mass(float)`; `int` with `float` bound; `Speed` with `float` bound; an `int` value into `float`; a `float` value into `int`
- When: each is translated
- Then: for `str`/`float`, `Speed`/`Mass` and `float` into `int` the run ends with exit code 1, writes no output, and reports one error naming both types
- And: the three other cases end with exit code 0 and no message

### TC-CON-019 – Port definitions that are unrelated
- Verifies: REQ-DGN-036
- Given: ports of the definitions `P` and `Q`, both with one `Port[Out, float]`, joined by `bind`
- When: it is translated
- Then: the run ends with exit code 1, writes no output, and reports one error at that line naming `P` and `Q`

### TC-CON-020 – Opposite directions
- Verifies: REQ-DGN-037
- Given: `reader: Conjugate[P] = P()` bound to `inner.pipe: P`; the reverse conjugation as a second case
- When: each is translated
- Then: the run ends with exit code 1, writes no output, and reports one error at that line naming `reader` and `inner.pipe`

### TC-CON-021 – A value bound to a port
- Verifies: REQ-DGN-038
- Given: `bind(motor.speed, inner.pipe)`, and the reverse order
- When: each is translated
- Then: the run ends with exit code 1, writes no output, and reports one error at that line naming both ends

### TC-CON-022 – A malformed bind
- Verifies: REQ-DGN-039
- Given: `x = bind(a, b)`; `bind(a)`; `bind(a, b, c)`; a `bind` at the top level of the file
- When: each is translated
- Then: the run ends with exit code 1, writes no output, and reports one error naming the statement and its line

### TC-CON-023 – A wrong value of a member
- Verifies: REQ-DGN-040
- Given: `motor: Motor = Gearbox()`; `motor: Motor = Motor(x=Gearbox())`; `p: P = Q()`
- When: each is translated
- Then: the run ends with exit code 1, writes no output, and reports one error at the line of the member naming it
- And: `subsets("name")` and `redefines(Class.member)` as values stay without an error

### TC-CON-024 – A binding of an end with itself
- Verifies: REQ-SRD-134
- Given: `bind(motor.speed, motor.speed)`
- When: it is translated
- Then: exit code 0, one warning naming the end and its line, and the binding is in the result

### TC-CON-025 – Statements of the OMG example
- Verifies: REQ-STR-044, REQ-SYN-072, REQ-DGN-044
- Given: the statements of `validation/02-Parts Interconnection/2a-Parts Interconnection.sysml` (release 2026-09.1) that this goal can write: `bind fuelCmdPort = engine.fuelCmdPort;`, `bind shaftPort_d = differential.shaftPort_d;`, and the ends `engine.drivePwrPort to transmission.clutchPort` and `transmission.shaftPort_a to rearAxleAssembly.shaftPort_d`; a model with the parts and ports these need, under the names of the original
- When: it is translated
- Then: both `bind` lines stand in the result as in the original, and both `interface` lines join the same two ends in the same order; the run ends with exit code 0 and reports exactly two warnings, one for each interface, naming its two definitions
- And: each of the four statements is found in the fetched original; the names of the interfaces and their definitions are not compared, and the statements of `Derivation Constraints` are not covered (formulas, see HR-012)

### TC-CON-026 – An own port without a definition
- Verifies: REQ-DGN-042
- Given: `own: Port[In, float]` and `bind(own, inner.pipe)`; the same with an own `@port` method
- When: each is translated
- Then: the run ends with exit code 1, writes no output, and reports one error at that line that names `own` and `PortDef`

### TC-CON-027 – Direct ports of parts inside
- Verifies: REQ-DGN-036
- Given: a class `A` with `r: Port[In, float]`, `q: Port[In, float]` and `s: Port[Out, str]`, and two members `a` and `b` of `A`
- When: `bind(a.r, b.r)`, `bind(a.r, b.q)` and `bind(a.r, b.s)` are translated, each in a model of its own
- Then: the first ends with exit code 0 and no message; the two others end with exit code 1, write no output, and report one error naming both ends

### TC-CON-028 – Two ports of the same direction
- Verifies: REQ-DGN-043
- Given: a definition `P`; parts with ports `P` and `Conjugate[P]`; three models: `connect` of two ports `P`, of two ports `Conjugate[P]`, and of one of each
- When: each is translated
- Then: the first two end with exit code 1, write no output, and report one error at that line naming both ends; the third ends with exit code 0 and no message

### TC-CON-029 – Ports of different definitions
- Verifies: REQ-DGN-044
- Given: definitions `P` and `Q`; `connect` of a port `P` and a port `Q`, and of a port `P` and a port `Conjugate[Q]`
- When: each is translated
- Then: each ends with exit code 0, holds the interface, and reports one warning at that line naming both ends, `P` and `Q`

### TC-CON-030 – The inherited member Python finds
- Verifies: REQ-SRD-133
- Given: `K` with an attribute `x`, `L` with a port `x`, and a `connect` of `a.x` with a fitting port; one model with `class A(K, L)`, one with `class A(L, K)`
- When: each is translated
- Then: the first ends with exit code 1, writes no output, and reports an error at the line of the `connect` naming `a.x`; the second ends with exit code 0, holds the interface, and reports only the warning of REQ-DGN-045

### TC-CON-031 – Relations and a formula
- Verifies: REQ-SYN-076, REQ-SYN-077, REQ-SYN-078, REQ-LIB-043, REQ-SRD-135, REQ-SRD-136, REQ-SWR-070, REQ-SWR-071
- Given: the example of A-88: a formula at a declaration, a named and an unnamed relation, and a method under `@assert_constraint`
- When: it is translated, run in Python and read by the four tools
- Then: the four statements in source order, exit code 0, no message and no report

### TC-CON-032 – Members of general classes
- Verifies: REQ-SRD-137
- Given: a relation and a formula over members of a general class and of an inherited part
- When: it is translated
- Then: exit code 0 and both statements written

### TC-CON-033 – A wrong member in a formula
- Verifies: REQ-DGN-046
- Given: one model each with an unknown member, a path that ends at a part, and a path through a port
- When: each is translated
- Then: one error at that line naming the member, and no output

### TC-CON-034 – Types that do not fit
- Verifies: REQ-DGN-047
- Given: one model that compares a text with a number, and one that declares a `float` from a text
- When: each is translated
- Then: one error at that line naming both, and no output

### TC-CON-035 – A value from itself
- Verifies: REQ-DGN-048
- Given: an attribute `total` whose formula names `total`
- When: it is translated
- Then: one error at that line naming `total`

### TC-CON-036 – Another place or shape
- Verifies: REQ-DGN-049
- Given: one model each: at module level, in a requirement, two arguments, no lambda, `Expression` as an argument of `bind`
- When: each is translated
- Then: one error at that line, and no output

### TC-CON-037 – The overlay stops
- Verifies: REQ-DGN-050
- Given: building code that calls `assert_constraint`, and building code that calls `Expression`
- When: the overlay runs
- Then: it stops at that line naming the call, and writes no file

### TC-CON-038 – The statements of the OMG example
- Verifies: REQ-STR-047
- Given: `vehicle1` and `vehicle2` of `Derivation Constraints`, found in the fetched file, and the same written in the language
- When: the model is translated and the pilot checks the result
- Then: both statements as in the original with `Real` for `MassValue`; the pilot reports no error and no warning

### TC-CON-039 – Kinds that do not fit
- Verifies: REQ-DGN-047
- Given: one model each with a number as relation, a text as relation, a text plus a number, a number as condition, branches of two kinds, and `always` in an `Expression`, each beside the model without the fault
- When: each is translated
- Then: one error at the line of the relation or the attribute and no output; the model without the fault translates without a message

### TC-CON-040 – The docstring of a relation
- Verifies: REQ-SRD-080, REQ-SWR-049
- Given: a method under `@assert_constraint` with a docstring
- When: it is translated and the pilot checks the result
- Then: the `doc` inside the constraint before the formula, no message; the pilot reports no error and no warning

### TC-DGN-051 – Relations that say nothing
- Verifies: REQ-DGN-051
- Given: a relation that is `True`, one that is `False`, and an `assert False` in the longer form
- When: each is translated
- Then: the first: one error naming the relation and no output; the others: exit code 0 and one warning naming it

### TC-SYN-043 – Requirement as a function
- Verifies: REQ-SYN-043
- Given: `@requirement(id="R1") def positive(c: Clock) -> bool: return c.limit > 0.0`
- When: it is translated
- Then: exit 0 and `requirement def <'R1'> positive` with `subject c : Clock;` and one `require constraint` holding `c.limit > 0.0`

### TC-SYN-044 – Constraint method with self
- Verifies: REQ-SYN-044
- Given: a requirement class with `def constraint(self, c: Clock) -> bool: return c.limit > 0.0` and no `subject`
- When: it is translated
- Then: `subject c : Clock;` and the block `c.limit > 0.0`

### TC-SYN-045 – Values of a requirement
- Verifies: REQ-SYN-045
- Given: a requirement class with `longest = 60.0` whose constraint returns `c.elapsed <= self.longest`
- When: it is translated
- Then: `attribute longest : Real default = 60.0;` and the block `c.elapsed <= longest`

### TC-SYN-046 – Version of a requirement
- Verifies: REQ-SYN-046
- Given: class `Long` (id R1, `longest = 60.0`) and `class Short(Long)` (id R2, `longest = 5.0`)
- When: it is translated
- Then: `requirement def <'R2'> Short :> Long` with `attribute :>> longest default = 5.0;`
- And: it writes no subject and no `require constraint`

### TC-SYN-047 – Assert as a demand
- Verifies: REQ-SYN-047
- Given: a constraint with `assert c.limit > 0.0` and then `return True`
- When: it is translated
- Then: one `require constraint` holding `c.limit > 0.0`
- And: with `assert` under `if c.ringing` and another under `else`, the first holds where `c.ringing` and the second where `not c.ringing`

### TC-SYN-048 – Conditional expression
- Verifies: REQ-SYN-048
- Given: a constraint `return c.elapsed < c.limit if c.ringing else c.elapsed >= 0.0`
- When: it is translated
- Then: the block `if c.ringing ? c.elapsed < c.limit else c.elapsed >= 0.0`

### TC-SYN-049 – Named values in a constraint function
- Verifies: REQ-SYN-049
- Given: a constraint with `late: bool = c.elapsed > c.limit` and then `assert not late`
- When: it is translated
- Then: the block `not (c.elapsed > c.limit)`
- And: the name `late` is not in the result

### TC-SYN-050 – Always is understood
- Verifies: REQ-SYN-050
- Given: the same condition once as `p` and once as `always(p)`
- When: it is translated
- Then: the two blocks are equal
- And: only the second has `// always` above it

### TC-SYN-075 – Inherited members in constraints and guards
- Verifies: REQ-SYN-075
- Given: a class `G` with `mass: attribute[float]` and a class `A(G)`; one model with a constraint `a.mass < 1.0`, one with a guard that returns `a.mass < 1.0`, and one with a constraint on `a.weight`, which no class declares
- When: each is translated
- Then: the first two end with exit code 0; the constraint holds `a.mass < 1.0`, the guard the same condition on the subject reference of the machine; the third ends with exit code 1, writes no output, and reports one error at that line naming `weight`

### TC-SYN-061 – Name and prose of a requirement function
- Verifies: REQ-SYN-061
- Given: a requirement function `limit_is_positive` with the docstring `The limit is above zero.`
- When: it is translated
- Then: the definition has the name `limit_is_positive` and `doc /* The limit is above zero. */`
- And: a warning says the prose is not verified

### TC-SYN-062 – Unsafe mark
- Verifies: REQ-SYN-062
- Given: a top-level function `third` decorated with `unsafe` next to a part and a requirement
- When: it is translated
- Then: one warning naming `third` and its line, saying unsafe code remains
- And: `third` is not in the result, and the exit code is 0
- And: calling `third(3.0)` in Python returns what the body returns

### TC-SYN-063 – Constant expression as a value
- Verifies: REQ-SYN-063
- Given: values `one_day: float = 24 * 60 * 60` and `strict = 1 < 2 and not False`
- When: it is translated
- Then: `default = 86400.0` with type `Real` and `default = true` with type `Boolean`

### TC-RQT-006 – One constraint for each assert
- Verifies: REQ-RQT-006
- Given: a constraint with `assert c.limit > 0.0`, `assert c.elapsed >= 0.0` and `return True`
- When: it is translated
- Then: two `require constraint` blocks, in source order, one condition each
- And: a condition marked `always` has `// always` directly above its own block

### TC-RQT-007 – Conditional expression in SysML
- Verifies: REQ-RQT-007
- Given: `assert c.elapsed >= 0.0 if c.limit > 0.0 else c.ringing`
- When: it is translated
- Then: the block `if c.limit > 0.0 ? c.elapsed >= 0.0 else c.ringing`
- And: a conditional that is an operand of another operator, as under `not`, is in parentheses

### TC-RQT-008 – Values and versions in SysML
- Verifies: REQ-RQT-008
- Given: `Long` with `longest = 60.0`, `Short(Long)` with `longest = 5.0` and a new `pause = 2.0`
- When: it is translated
- Then: `Short :> Long` with `attribute :>> longest default = 5.0;` and `attribute pause : Real default = 2.0;`
- And: the pilot accepts the result

### TC-DGN-008 – Missing return True
- Verifies: REQ-DGN-008
- Given: requirement class `NoEnding` whose constraint ends with an `assert`
- When: it is translated
- Then: one error naming `NoEnding` and the line of the constraint function
- And: exit code 1 and nothing is written

### TC-DGN-009 – Other statement in a constraint function
- Verifies: REQ-DGN-009
- Given: a constraint with a `for` loop, and one that assigns the local name `late` twice
- When: it is translated
- Then: one error each, naming the statement and its line
- And: nothing is written

### TC-DGN-010 – Constraint that demands nothing
- Verifies: REQ-DGN-010
- Given: a constraint that is only `return True`, and one with `assert (c.ringing, c.ringing)`
- When: it is translated
- Then: one error each, naming the line
- And: nothing is written

### TC-DGN-011 – Two different subjects
- Verifies: REQ-DGN-011
- Given: `subject = Clock` and a constraint parameter annotated `Lamp`; `subject = Lamp` in a version of a requirement on `Clock`; counter case: `subject = Clock` in that version
- When: it is translated
- Then: one error each for the first two, naming `Clock` and `Lamp`; no problem for the counter case
- And: nothing is written after an error

### TC-DGN-012 – Unknown value of a requirement
- Verifies: REQ-DGN-012
- Given: a value `longest` and a constraint using `self.longets`
- When: it is translated
- Then: one error naming `longets` and its line
- And: nothing is written

### TC-DGN-017 – Requirement that can be False by its text
- Verifies: REQ-DGN-017
- Given: `return c.limit > 0.0 if c.ringing else False`, and `return c.limit > 0.0`; a written False beside an error of the same requirement, and beside an error of another one
- When: it is translated
- Then: a warning naming the first requirement and its line, none for the second
- And: the exit code is 0
- And: the error alone in the first case, the warning and the error in the second

### TC-DGN-018 – Version without an id
- Verifies: REQ-DGN-018
- Given: `class Short(Long)` without a `requirement` decorator
- When: it is translated
- Then: one error naming `Short`
- And: nothing is written

### TC-DGN-019 – Version with a constraint of its own
- Verifies: REQ-DGN-019
- Given: a version that defines `constraint`
- When: it is translated
- Then: one error naming the class and the line
- And: nothing is written

### TC-DGN-020 – Function without a mark
- Verifies: REQ-DGN-020
- Given: a top-level function `half` without a mark
- When: it is translated
- Then: one warning naming `half` and its line, saying it is left out
- And: the exit code is 0

### TC-DGN-021 – Assert with a message
- Verifies: REQ-DGN-021
- Given: `assert c.limit > 0.0, "limit"`
- When: it is translated
- Then: one error naming the line
- And: nothing is written

### TC-DGN-022 – Value that is not constant
- Verifies: REQ-DGN-022
- Given: each of the values `base * 2`, `math.sqrt(2.0)`, `2 ** 10`, `1 / 0`, `-True`, `1 or 2` and `not 5`
- When: it is translated
- Then: one error each, naming the value and its line
- And: nothing is written

### TC-DGN-023 – Value named like the parameter
- Verifies: REQ-DGN-023
- Given: a value `c = 3.0` in a requirement whose constraint takes `c: Clock`, and in a version of it
- When: it is translated
- Then: one error each, naming `c` and the line
- And: nothing is written

### TC-DGN-024 – Value of another type in a version
- Verifies: REQ-DGN-024
- Given: a base with `count = 3` and `longest = 60.0`; a version with `count = 4.5`, one with `count = True`, one with `longest = 5`
- When: it is translated
- Then: an error naming `count` and its line for the first two
- And: the third is accepted and writes `default = 5.0`

### TC-DGN-025 – Value given twice
- Verifies: REQ-DGN-025
- Given: `x = 1.0` and `x = 2.0` in one requirement, and the same in a version
- When: it is translated
- Then: one error each, naming `x` and the line of the second one
- And: nothing is written

### TC-DGN-026 – New value in a version
- Verifies: REQ-DGN-026
- Given: a base with `longest = 60.0`; a version with `longets = 5.0`, and one with `longest = 5.0`; a new value beside an error in the same version, and beside an error of another requirement
- When: it is translated
- Then: one warning naming `longets` and its line, none for `longest`
- And: the exit code is 0 and the result is written
- And: the error alone in the first case, the warning and the error in the second

### TC-DGN-027 – Version with a further base
- Verifies: REQ-DGN-027
- Given: `class Short(Long, Second)`, with `Second` another requirement, `class Short(Long, Part)` and `class Short(Long, Undefined)`
- When: it is translated
- Then: one error each, naming `Short` and the further base
- And: nothing is written

### TC-DGN-028 – Local name that is not used
- Verifies: REQ-DGN-028
- Given: a local name `late` that nothing reads: in a constraint method, before a single return, in a requirement function, and one that reads another local name; counter cases: `late` asserted, as the condition of an `if`, read through another name, returned, and inside `always(...)`
- When: it is translated
- Then: one warning naming `late` and its line; no message for the counter cases
- And: the exit code is 0 and the result is written

### TC-DGN-029 – Constraint that is too large
- Verifies: REQ-DGN-029
- Given: local names that each use the one before twice, 14 of them, in a constraint method and in a requirement function; 60 of them; asserts with 10001 parts; a lambda with 12 nested chained comparisons; counter cases: 13 such names (8193 parts) and asserts with exactly 10000 parts
- When: it is translated
- Then: one error at the constraint naming the requirement, the limit 10000, `--max-parts` and `limits`, and nothing is written; no message for the counter cases
- And: the case with 60 names ends within 20 s

### TC-TRN-019 – Part limit as an option
- Verifies: REQ-TRN-009
- Given: a constraint of 16385 parts; the limits 16385 and 16384 as option, in the file, and both together; the same constraint in an imported file, with the limit raised in one of the two files
- When: it is translated
- Then: written with 16385, with 16384 an error naming it; the option goes before the file; only the limit of the file with the constraint counts

### TC-TRN-020 – Recursion limit
- Verifies: REQ-TRN-010, REQ-TRN-011
- Given: 400 local names that each add 1 to the one before; the recursion limit 20000 as option, in the file, and against 1000 in the other; the 400 names and a sum of 1000 terms in an imported file, and the names in a named file that imports another; a sum of 1000 terms with the recursion limit 20000 in the same file
- When: it is translated
- Then: without a limit exit code 2 and a message naming the file, the limit, the option and `limits`; with 20000 it is written with its 399 additions; the option goes before the file
- And: after the call Python has its old recursion limit
- And: the message names the file with the names; for the imported one also the named file as the place for `limits`
- And: the sum is written without a message

### TC-TRN-021 – Limit of the parser
- Verifies: REQ-TRN-012
- Given: a sum of 200000 terms, and a number with 200000 signs; counter cases: 201 nested parentheses and 100 levels of indentation
- When: each is translated with `--recursion-limit 20000`
- Then: exit code 2 and a message that names the file and the parser of Python, but no option
- And: the counter cases are syntax errors with a line, exit code 1

### TC-TRN-022 – Bad limit
- Verifies: REQ-TRN-013
- Given: each option without a value and with a value that is no whole number, `--max-parts 0`, `--recursion-limit 999`, and `--max-parts` twice; counter case: `--max-parts 3 --recursion-limit 1000` for a constraint of 3 parts; 2147483647 and 2147483648 for both options
- When: a valid model is translated
- Then: exit code 2 and the usage with both options; the counter case is written
- And: 2147483647 is accepted, 2147483648 gives the usage

### TC-SYN-064 – Limits in the file
- Verifies: REQ-SYN-064
- Given: a model with `so.limits(...)` below its imports: each setting alone, both, and the imported name `limits`
- When: it is translated
- Then: no message, and the same result as without the call

### TC-DGN-030 – Wrong call of limits
- Verifies: REQ-DGN-030
- Given: a call of `limits` a second time and below a definition; without an argument, without a keyword, with an unknown keyword, 0 parts, recursion 999, a bool, a float and an expression; a setting twice; a value of 2147483648; counter cases: a call that sets 1 part inside an `if`, in an assignment, in a function, in a part and in a constraint
- When: each is translated
- Then: one error at the line of the call that names `limits` and what is wrong with it, and nothing is written
- And: for these too one error at the line of the call
- And: a counter case gives the one message of its place, none of `limits`, and no limit

### TC-DGN-041 – Requirement that the overlay cannot write
- Verifies: REQ-DGN-041
- Given: a requirement function, with and without code that builds a part; a method `constraint` with a value, and a version of it; counter cases: a class with a lambda, and a requirement function in an imported file
- When: the overlay makes the plain model
- Then: one error that names the class or function and its line, exit code 1, and no file; the counter cases are written

### TC-DGN-045 – One name from two general types
- Verifies: REQ-DGN-045
- Given: classes `K` and `L`, each with an attribute `x`; `class A(K, L)`; and the same model with `x` also declared in `A`
- When: each is translated
- Then: both end with exit code 0; the first reports exactly one warning, at the line of `class A`, naming `A`, `x`, `K` and `L`; the second reports no message

### TC-LIB-040 – Limits in the library
- Verifies: REQ-LIB-040
- Given: calls with each setting and with both; `max_part=20000`, `recursion="5000"` and `20000` without a keyword
- When: strict mypy checks them
- Then: no complaint about the first three; an error at the line of each of the others
- And: Python runs the call without an error

### TC-IFC-009 – Requirement model interface
- Verifies: IF-006
- Given: a model with a requirement of two asserts (one `always`), a value, and a version of it
- When: the real requirement reader reads it
- Then: `conditions` holds two `Condition` in source order with their `always` and line, `values` one `RequirementValue`, and `base` the name of the base
- And: a requirement of the old form has empty `conditions` and `values` and `base` None

### TC-RQR-055 – Form of a requirement function
- Verifies: REQ-RQR-055
- Given: requirement functions with two parameters, with a default, with `-> int`, and with a type parameter `[T]`
- When: they are read
- Then: one error each, naming the function

### TC-RQR-057 – Float values
- Verifies: REQ-RQR-057
- Given: `longest: float = 60`, and `longest = 5` in a version of it
- When: they are read
- Then: both values are the float 60.0 and 5.0

### TC-WRT-015 – Demand forms in SysML
- Verifies: REQ-WRT-015
- Given: a model with two conditions, a conditional inside `not`, values and a version of a version
- When: it is translated
- Then: the pilot accepts the result

### TC-RQW-024 – Value name of the library
- Verifies: REQ-RQW-024
- Given: a requirement with the value `portions = 1`
- When: it is written
- Then: one error naming `portions`

### TC-LIB-038 – Demand forms pass the checks
- Verifies: REQ-LIB-038
- Given: a model file using the forms of SYN-043 to SYN-046
- When: strict mypy and ruff check it
- Then: neither reports a finding
- And: `requirement` and `unsafe` return the function they mark

### TC-LIB-039 – Misspelt name found by the type check
- Verifies: REQ-LIB-039
- Given: a requirement function and a method that use `c.limt` for `c.limit`
- When: strict mypy checks the file
- Then: it reports `limt` at both lines

### TC-IMP-001 – Import by name
- Verifies: REQ-IMP-001
- Given: `engine.pyoil` with the class `Engine`, `car.pyoil` with `from engine import Engine` and `motor: Engine` in `Car`
- When: `car.pyoil` is translated
- Then: exit code 0 and `part motor : Engine;` in the result of the car

### TC-IMP-002 – The four kinds
- Verifies: REQ-IMP-002
- Given: `parts.pyoil` with a part class, an attribute definition, a port definition and a unit type, and a model that imports and uses each
- When: the model is translated
- Then: exit code 0, no message, and each use is in the result

### TC-IMP-003 – The origin is visible
- Verifies: REQ-IMP-003
- Given: a model that imports `Engine` and `Kilowatt` from `engine`
- When: it is translated
- Then: the result has exactly one line `private import engine::Engine;` and one line `private import engine::Kilowatt;`

### TC-IMP-004 – No copies
- Verifies: REQ-IMP-004
- Given: the example pair (`examples/import_pair/singly`)
- When: `car.pyoil` is translated with `-o`
- Then: `part def Engine` is in `engine.sysml` once and in `car.sysml` not at all

### TC-IMP-005 – Results of all files
- Verifies: REQ-IMP-005
- Given: `car` imports `gearbox`, `gearbox` imports `engine`; the folder `out` holds an old `engine.sysml`
- When: `car.pyoil` is translated with `-o out/vehicle.sysml`
- Then: `out` holds `vehicle.sysml`, `gearbox.sysml` and a new `engine.sysml`, and nothing else

### TC-IMP-006 – Without an output file
- Verifies: REQ-IMP-006
- Given: the example pair (`examples/import_pair/singly`)
- When: `car.pyoil` is translated without `-o`
- Then: the standard output holds only `package car`, the error output has a note naming `engine.pyoil`, and no file is written

### TC-IMP-007 – Only the folder of the model
- Verifies: REQ-IMP-007
- Given: `car.pyoil` imports `engine`; the only `engine.pyoil` lies in the folder `elsewhere` below it and is no valid Python; the command runs once in the folder of the car and once in `elsewhere`
- When: `car.pyoil` is translated
- Then: both runs report that `engine.pyoil` was not found, and none reports a syntax error

### TC-IMP-008 – Missing file
- Verifies: REQ-IMP-008
- Given: `car.pyoil` with `from engine import Engine` in line 3 and no `engine.pyoil`; the same model with `import os` instead
- When: each is translated
- Then: the first: exit code 1 and an error at line 3 naming `engine.pyoil`; the second: exit code 0 and a warning naming `os`

### TC-IMP-009 – Missing name
- Verifies: REQ-IMP-009
- Given: `engine.pyoil` with `Engine`, a class `Valve` inside it and an action `Start`; one model each that imports `Motor`, `Valve` and `Start`
- When: each is translated
- Then: one error at the line of the import naming the module and the name
- And: the message for `Motor` lists `Engine`, the one for `Valve` names the class `Engine`, the one for `Start` says that this kind cannot be imported

### TC-IMP-010 – Cycles
- Verifies: REQ-IMP-010
- Given: a cycle of `car` and `engine`; a cycle of three files; a file that imports itself
- When: each is translated
- Then: exit code 1, and one error names every file of the cycle with the line of its import

### TC-IMP-011 – No module name
- Verifies: REQ-IMP-011
- Given: one model with `from my-engine import Engine` beside a file `my-engine.pyoil`, one with `from class import Engine`
- When: each is translated
- Then: an error at that line naming `my-engine` or `class`, and the allowed characters

### TC-IMP-012 – One name from two modules
- Verifies: REQ-IMP-012
- Given: `cars.pyoil` and `boats.pyoil`, both with a class `Engine`; one model imports `Engine` from both, another imports it twice from `cars`
- When: each is translated
- Then: the first: exit code 1 and an error at the second import naming `Engine`, `cars` and `boats`; the second: exit code 0

### TC-IMP-013 – Name of a module used again
- Verifies: REQ-IMP-013
- Given: `from engine import Engine`, and in one model `engine = Engine()`, in another `class engine(Part)`, in a third a requirement function `engine`, in a fourth a requirement with the id `engine`
- When: each is translated
- Then: an error at the line of the usage, the class or the requirement naming `engine`

### TC-IMP-014 – Forms that come later
- Verifies: REQ-IMP-014
- Given: one model each with `from engine import *`, `from engine import Engine as E`, `from parts.engine import Engine` and `from .engine import Engine`
- When: each is translated
- Then: exit code 1 and an error at that line with the words `not supported yet`

### TC-IMP-015 – The chain
- Verifies: REQ-IMP-015
- Given: `car` imports `gearbox` in line 2, `gearbox` imports `engine` in line 4; `engine.pyoil` has in one set a missing import and in the other an attribute of an unknown type
- When: `car.pyoil` is translated
- Then: the error names `engine.pyoil` and its line, and the messages name `gearbox.pyoil` line 4 and `car.pyoil` line 2

### TC-IMP-016 – Nothing is written
- Verifies: REQ-IMP-016
- Given: a correct `engine.pyoil` with a faulty `car.pyoil`; a correct `car.pyoil` with a faulty `engine.pyoil`; the output folder holds an old `car.sysml`
- When: each is translated with `-o`
- Then: exit code 1, no new file, and the old `car.sysml` is unchanged

### TC-IMP-017 – Own class beside an import
- Verifies: REQ-IMP-017
- Given: `from engine import Engine`, and a class `Engine` in the same file, once above and once below its use; the same import with a requirement function `Engine`, and with a requirement with the id `Engine`
- When: each is translated
- Then: one error at the line of the class or the requirement naming `Engine` and `engine`

### TC-IMP-018 – Wrong redefinition
- Verifies: REQ-IMP-018
- Given: the three files of FB-01: `X` derives from `B` of `right`, whose `Base` has no `eng`; `redefines(Base.eng)` names the `Base` of `left`
- When: `top.pyoil` is translated
- Then: exit code 1 and an error at the line of `eng` naming it, no output

### TC-IMP-019 – Valid redefinition
- Verifies: REQ-IMP-019
- Given: `left` with `Root` (member `eng`) and a class `Mid`; `right` with another `Mid(Root)` and `B(Mid)`; `top` imports `Root`, `Mid` and `B` and has `redefines(Root.eng)` in `X(B)`
- When: `top.pyoil` is translated
- Then: exit code 0 and `redefines eng` in `X`

### TC-IMP-020 – Paths through parts
- Verifies: REQ-IMP-020
- Given: `cars` with `Engine` (`power`) and `Car`, `boats` with `Engine` (`mass`) and `Boat`; models with `c.engine.power` and with `c.engine.mass`, each in a constraint and in a guard, each with both orders of the imports
- When: each is translated
- Then: `power`: exit code 0 and the path in the result; `mass`: exit code 1 and an error at its line naming `mass`

### TC-IMP-021 – A file imported twice
- Verifies: REQ-IMP-021
- Given: `car` imports `gearbox` and `engine`, `gearbox` imports `engine`; the speeds of the engine and of the gearbox have the unit type `Rpm` of `engine`, and the car binds them
- When: `car.pyoil` is translated with `-o`
- Then: exit code 0, no message about types, and one `engine.sysml`

### TC-IMP-022 – Two folders
- Verifies: REQ-IMP-022
- Given: copies of the example pair in `a` and in `other place`
- When: both are translated, once from inside the folder and once with the full path
- Then: all results of the same name are equal byte for byte

### TC-IMP-023 – Order of the check
- Verifies: REQ-IMP-023
- Given: the three results of `car`, `gearbox` and `engine`, given in every order; a stand-in for the pilot that records its input
- When: they are checked together
- Then: one session, and every file comes after those it imports

### TC-IMP-024 – A verdict for each file
- Verifies: REQ-IMP-024
- Given: a stand-in for the pilot that accepts `engine.sysml` and rejects `car.sysml`
- When: both are checked together
- Then: one line `ACCEPTED` for `engine.sysml` and one `REJECTED` for `car.sysml`, and the exit code of a rejected file

### TC-IMP-025 – Host and container
- Verifies: REQ-IMP-022
- Given: the example pair
- When: it is translated on the host and in the development container
- Then: all results are equal byte for byte

### TC-IMP-026 – The real pilot
- Verifies: REQ-IMP-003, REQ-IMP-019, REQ-IMP-023
- Given: the example pair and the three files of TC-IMP-019, each with a golden file written by hand
- When: they are translated and checked together by the pilot
- Then: every result equals its golden file, and the pilot accepts each file without an error
- And: `car.sysml` checked alone is rejected

### TC-IMP-027 – A name that is not imported
- Verifies: REQ-IMP-025
- Given: `cars.pyoil` with `Engine` and `Car`; one model each that has only `from cars import Car` and uses `Engine` as the parameter of a requirement function, as the subject of a requirement class, as the subject of a state machine, as the type of a member and as a base class; the same five models with `from cars import Car, Engine`
- When: each is translated
- Then: the first five: exit code 1, one error at the line of the use naming `Engine`, no output; the other five: exit code 0
- And: a model with only `from cars import Car` and the path `c.engine.power` is translated without an error

### TC-IMP-028 – Dotted module of Python
- Verifies: REQ-IMP-026
- Given: one model each with `import os.path` and `from collections.abc import Sequence`, in line 3
- When: each is translated
- Then: exit code 1, one error at line 3 that names the module and the overlay, and no result file

### TC-STR-048 – A member declared again
- Verifies: REQ-STR-048
- Given: a general part with an attribute, a part and a conjugable port; a derived part declaring each again (a smaller value, a derived part class, the port conjugated)
- When: it is translated and checked with the pilot
- Then: exit code 0, no message; the three members of the derived part begin `attribute :>> `, `part :>> `, `port :>> `; the pilot accepts it without a warning

### TC-STR-049 – Declared again over two general types
- Verifies: REQ-STR-049
- Given: classes `A` and `B`, each with `m: attribute[float]`, and `class L(A, B)` declaring `m` again
- When: it is translated and checked with the pilot
- Then: exit code 0; `part def L` holds `attribute :>> A::m, B::m : Real default = 3.0;`; no warning from the translator or the pilot

### TC-STR-050 – A plain value is a default
- Verifies: REQ-STR-050
- Given: in one file a class with a number and a bound end; in a second file a subclass declaring the number again
- When: each file is translated and both results are checked together with the pilot
- Then: the number is written `default =`, the bound end `=`; the pilot accepts both without a warning

### TC-STR-051 – The old name below a class that renamed it
- Verifies: REQ-STR-048
- Given: the three models of TC-SWR-092 and the models of TC-SWR-093, TC-SWR-094 and TC-SWR-095 (the two files together)
- When: each is translated and the result is checked with the pilot, the two files together
- Then: exit code 0; the pilot accepts each without an error or a warning

### TC-DGN-052 – A replacement of another kind
- Verifies: REQ-DGN-052
- Given: an attribute declared again as a port
- When: translated
- Then: exit code 1, no output, one error at the line of the new member naming the class, the member and the general class

### TC-DGN-053 – A type that does not fit
- Verifies: REQ-DGN-053
- Given: one model each: a part with an unrelated class; a `float` attribute declared `str`; a port with another definition; a `float` declared `int` (which fits)
- When: each is translated
- Then: the first three end with exit code 1, no output, one error naming the member and both types; the fourth ends with exit code 0 and no message

### TC-DGN-054 – Replacing a formula
- Verifies: REQ-DGN-054
- Given: a general part with an attribute bound to a part's value, and one with a formula; each declared again
- When: each is translated
- Then: exit code 1, no output, one error at the line naming the member and the general class

### TC-DGN-055 – A relation with an inherited name
- Verifies: REQ-DGN-055
- Given: a named relation in the general part and a relation of the same name in the derived one
- When: translated
- Then: exit code 0; both relations are in the text; exactly one warning at the line of the second, naming it

### TC-SRD-138 – What is replaced
- Verifies: REQ-SRD-138
- Given: `class G(Part)` with `x: attribute[float]` and `class L(G)` with `x` again
- When: the file is read
- Then: the member of `L` records `G`, the member of `G` records nothing, no message

### TC-SWR-091 – Write a redefinition
- Verifies: REQ-SWR-072
- Given: a part with a member that replaces one general type and one that replaces two
- When: the model is written
- Then: the lines are `attribute :>> x : Real;` and `attribute :>> A::y, B::y : Real;`

### TC-SWR-092 – The declaring class is named
- Verifies: REQ-SRD-138, REQ-SWR-072, REQ-SWR-043
- Given: `class G(Part)` with `e: E`, `class L(G)` with `h: F = redefines(G.e)`, and `class N(L)`: with `e: F` in the same file; with `e: F` in a second file that imports only `F` and `L` from `cars`; with `y: F = redefines(L.e)` in the same file
- When: each is translated
- Then: exit code 0 and no message; `part def N` holds `part :>> G::e : F;`, `part :>> cars::G::e : F;` and `part y : F redefines G::e;`

### TC-SWR-093 – A mark above the class that renamed the member
- Verifies: REQ-SWR-043
- Given: `class Car(Part)` with `engine: E`, `class Sport(Car)` with `v8: F = redefines(Car.engine)`, and `class X(Sport)` with `y: F = redefines(Car.engine)`: in one file; `Car` and `Sport` in `cars.pyoil` and `X` in a second file that imports only `F` and `Sport` (the mark is `redefines(Sport.engine)`); the same, but the file of `X` also imports `Car` and names it in the mark
- When: each is translated
- Then: exit code 0 and no message; `part def X` holds `part y : F redefines Car::engine;` in one file, and `part y : F redefines cars::Car::engine;` in two files, whether or not `X` imports `Car`

### TC-EFF-001 – A step of a part
- Verifies: REQ-EFF-001
- Given: the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`) and in `Pomodoro` `@effect def close(self) -> None` that sets `self.rounds = 0`
- When: it is translated
- Then: exit code 0 and `action close` stands inside `part def Pomodoro`, with `assign rounds := 0;` in it

### TC-EFF-002 – A step of a machine, written with self
- Verifies: REQ-EFF-002
- Given: the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`) and `class Session(StateMachine)` with `subject = Pomodoro` and `@effect def close(self, p: Pomodoro)` that sets `p.rounds = 0`
- When: it is translated
- Then: exit code 0; `action close` stands inside `state def Session` with the line `inout ref part p : Pomodoro;`, and no `action def close` is written

### TC-EFF-003 – A step of a machine, written as a static method
- Verifies: REQ-EFF-003
- Given: the model of TC-EFF-002 with `@staticmethod @effect def close(p: Pomodoro)`
- When: it is translated
- Then: exit code 0 and the text of `state def Session` equals the one of TC-EFF-002

### TC-EFF-004 – Values of a machine
- Verifies: REQ-EFF-004
- Given: the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`) and a `Session` machine with `count: attribute[int] = 0` and a step `@effect def tick(self, p: Pomodoro)` with `self.count += 1`
- When: it is translated
- Then: exit code 0; `state def Session` holds `attribute count : Integer default := 0;` and `action tick` holds `assign count := count + 1;`

### TC-EFF-005 – The order of the changes
- Verifies: REQ-EFF-005
- Given: the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`) and a step that sets `self.current.status = Status.CLOSED` and then `self.current = None`; then the same step with the two lines swapped
- When: each is translated
- Then: each result holds the two `assign` lines in the order of its source, and the two results differ

### TC-EFF-006 – What a step does not mention
- Verifies: REQ-EFF-006
- Given: the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`) and a step that assigns only `self.rounds`
- When: it is translated
- Then: `action` of the step holds exactly one `assign`, and neither `title`, `status` nor `current` is named in it

### TC-EFF-007 – Start value of an attribute
- Verifies: REQ-EFF-007
- Given: the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`)
- When: it is translated
- Then: `attribute rounds : Integer default := 0;` and `attribute status : Status default := Status::OPEN;` are in the result, and the text `default =` is not

### TC-EFF-008 – An attribute without a value that a step changes
- Verifies: REQ-EFF-008
- Given: a part with `limit: attribute[int]` and a step that sets `self.limit = 5`
- When: it is translated
- Then: exit code 0; `attribute limit : Integer;` has no `default` and the step holds `assign limit := 5;`

### TC-EFF-009 – A precondition of a step
- Verifies: REQ-EFF-009
- Given: the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`) and the step `close` with `assert self.current is not None` before its changes
- When: it is translated
- Then: exit code 0; the first element of `action close` is `action needs { assert constraint { current != null } }`

### TC-EFF-010 – Several preconditions
- Verifies: REQ-EFF-010
- Given: a step with `assert self.rounds >= 0` and `assert self.rounds < 10` before its changes
- When: it is translated, and the result is checked with the pilot
- Then: one `action needs` holds both `assert constraint` elements in this order, and the pilot reports 0 errors (prototype test open: round 09 tried one)

### TC-EFF-011 – A step without a precondition
- Verifies: REQ-EFF-011
- Given: a step with no `assert`
- When: it is translated
- Then: `needs` is not in the result

### TC-EFF-012 – A precondition is no guard
- Verifies: REQ-EFF-012
- Given: the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`), a machine `Session` with a transition, and a step with `assert self.rounds > 0`
- When: it is translated
- Then: the condition `rounds > 0` is in the result once, inside the step, and not in any transition

### TC-EFF-013 – What a precondition may contain
- Verifies: REQ-EFF-013
- Given: one step per form: a comparison, `and`, `or`, `not`, `is None`, `is Status.OPEN`, `if a: assert b`
- When: each is translated
- Then: exit code 0 for each, and the result holds the condition of the form

### TC-EFF-014 – A precondition of another form
- Verifies: REQ-EFF-014
- Given: a step with `assert self.title.upper() == "A"`, translated with `-o out.sysml`
- When: it is translated
- Then: exit code not 0; the message names the file, the line and the form (a call); `out.sysml` is not written

### TC-EFF-015 – A precondition after a change
- Verifies: REQ-EFF-015
- Given: a step that sets `self.rounds = 0` and then has `assert self.rounds == 0`, translated with `-o out.sysml`
- When: it is translated
- Then: exit code not 0; the message names the file and the line of the `assert`; `out.sysml` is not written

### TC-EFF-016 – A call of a step
- Verifies: REQ-EFF-016
- Given: a part with `@effect def set(self, time: int)` and `@effect def go(self, time: int)` that calls `self.set(time)`
- When: it is translated
- Then: exit code 0 and `action go` holds a line that starts `then perform action` and contains `references` and `set`

### TC-EFF-017 – The arguments of a call
- Verifies: REQ-EFF-017
- Given: the model of TC-EFF-016
- When: it is translated
- Then: the line of the call holds `in time = go::time;`

### TC-EFF-018 – The place of a call
- Verifies: REQ-EFF-018
- Given: a step `go` that sets `self.rounds = 1`, then `if self.rounds > 0:` calls `self.set(3)`, then sets `self.rounds = 2`
- When: it is translated and checked with the pilot
- Then: the call stands inside the `if` branch, between the two `assign` lines, and the pilot reports 0 errors (prototype test open: round 09 tried no call in an `if`)

### TC-EFF-019 – The precondition of a called step
- Verifies: REQ-EFF-019
- Given: a step `set` with an `assert`, and a step `go` without one that calls `set`
- When: it is translated
- Then: `action go` holds no `needs`; `needs` stands once, in `action set`

### TC-EFF-020 – A circle of calls
- Verifies: REQ-EFF-020
- Given: three models: `a` calls `a`; `a` calls `b` and `b` calls `a`; `a` calls `b`, `b` calls `c`, `c` calls `a`; translated with `-o`
- When: each is translated
- Then: each: exit code not 0; the message names every step of the circle, the file and the line; no file is written

### TC-EFF-021 – A call of something else
- Verifies: REQ-EFF-021
- Given: two steps, one that calls `len(self.title)` and one that calls a helper function of the model; translated with `-o`
- When: each is translated
- Then: each: exit code not 0; the message names the call, the file and the line, and a goal or the overlay; no file is written

### TC-EFF-022 – Reading a calculated value
- Verifies: REQ-EFF-022
- Given: a part with a `@property remaining` and a step with `assert self.remaining > 0`
- When: it is translated
- Then: exit code 0; the result holds `remaining > 0` and no `perform`

### TC-EFF-023 – A fixed choice with text values
- Verifies: REQ-EFF-023
- Given: `class Status(Enum)` with `OPEN = "active"` and `CLOSED = "inactive"`
- When: it is translated and checked with the pilot
- Then: `enum def Status :> String {` holds `enum OPEN = "active";` and `enum CLOSED = "inactive";` in this order; the pilot reports 0 errors

### TC-EFF-024 – A fixed choice with whole numbers
- Verifies: REQ-EFF-024
- Given: `class Level(IntEnum)` with `LOW = 1` and `HIGH = 2`
- When: it is translated and checked with the pilot
- Then: `enum def Level :> Integer {` holds `enum LOW = 1;` and `enum HIGH = 2;`; the pilot reports 0 errors

### TC-EFF-025 – A fixed choice with auto
- Verifies: REQ-EFF-025
- Given: `class Mode(Enum)` with `A = auto()` and `B = auto()`
- When: it is translated
- Then: `enum def Mode {` holds `enum A;` and `enum B;`, and no `:>` and no value

### TC-EFF-026 – Kinds of fixed choice
- Verifies: REQ-EFF-026
- Given: one model each with `Enum`, `StrEnum` and `IntEnum`
- When: each is translated
- Then: exit code 0 and one `enum def` for each

### TC-EFF-027 – The docstring of a fixed choice
- Verifies: REQ-EFF-027
- Given: a `Status` with a docstring `"""State of a task."""`
- When: it is translated
- Then: `enum def Status` holds `doc /* State of a task. */`

### TC-EFF-028 – A kind of Enum that is refused
- Verifies: REQ-EFF-028
- Given: three models: a `Flag`, an `IntFlag`, and an `Enum` with a method; translated with `-o`
- When: each is translated
- Then: each: exit code not 0; the message names the file, the line and the form; no file is written

### TC-EFF-029 – Values that are refused
- Verifies: REQ-EFF-029
- Given: three models: an `Enum` with a text and a number, one with `B = A.value + 1`, one with two members of value 1; translated with `-o`
- When: each is translated
- Then: each: exit code not 0; the message names the file, the line and the member; no file is written

### TC-EFF-030 – A member as a start value
- Verifies: REQ-EFF-030
- Given: the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`) with `status: attribute[Status] = Status.CLOSED`
- When: it is translated
- Then: `attribute status : Status default := Status::CLOSED;`

### TC-EFF-031 – A start value of the wrong kind
- Verifies: REQ-EFF-031
- Given: a part with `status: attribute[Status] = 42`, and one with a member of another `Enum`; translated with `-o`
- When: each is translated
- Then: each: exit code not 0; the message names the file and the line; no file is written

### TC-EFF-032 – Comparison with a member
- Verifies: REQ-EFF-032
- Given: two steps, one with `assert self.status is Status.OPEN`, one with `assert self.status == Status.OPEN`
- When: each is translated
- Then: both results hold `status == Status::OPEN` and no other comparison

### TC-EFF-033 – A getter
- Verifies: REQ-EFF-033
- Given: a part with `limit` and `rounds` and `@property def remaining(self) -> int: return self.limit - self.rounds`
- When: it is translated and checked with the pilot
- Then: `attribute remaining : Integer = limit - rounds;` (with `=`, not `:=`); the pilot reports 0 errors

### TC-EFF-034 – The type of a getter
- Verifies: REQ-EFF-034
- Given: a `@property` without a return type, translated with `-o`
- When: it is translated
- Then: exit code not 0; the message names the file, the line and the method; no file is written

### TC-EFF-035 – What a getter may contain
- Verifies: REQ-EFF-035
- Given: a getter with a docstring and `return self.limit if self.limit > 0 else 1`
- When: it is translated
- Then: exit code 0 and the conditional expression is in the attribute

### TC-EFF-036 – A getter of another form
- Verifies: REQ-EFF-036
- Given: three getters: with a local variable, with a `for` loop, with two `return` statements; translated with `-o`
- When: each is translated
- Then: each: exit code not 0; the message names the file, the line and the form; no file is written

### TC-EFF-037 – A step changes a calculated value
- Verifies: REQ-EFF-037
- Given: three steps: one assigns to a `@property`, one to a calculated attribute, one to a bound end; translated with `-o`
- When: each is translated
- Then: each: exit code not 0; the message names the file, the line and the value; no file is written

### TC-EFF-038 – A kind of data without a counterpart
- Verifies: REQ-EFF-038
- Given: a part with `table: attribute[dict[str, int]]`, translated with `-o`
- When: it is translated
- Then: exit code not 0; the message names the file, the line, the kind and the overlay; no file is written

### TC-EFF-039 – The marks of a function
- Verifies: REQ-EFF-039
- Given: one model with a method of each mark in the place where it belongs: `@effect`, `@property`, `@port`, `@assert_constraint` in a part; `@transition`, `@on_entry`, `@on_exit` in a machine
- When: it is translated
- Then: exit code 0 and no message that a function is not read

### TC-EFF-040 – A function without a mark
- Verifies: REQ-EFF-040
- Given: three models: an unmarked method in a part, in a state, in a machine; translated with `-o`
- When: each is translated
- Then: each: exit code not 0; the message names the file, the line and the function; no file is written

### TC-EFF-041 – Changes that a step may make
- Verifies: REQ-EFF-041
- Given: the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`) and a step with `self.rounds += 1`, `self.rounds -= 1`, `self.rounds *= 2`, `self.current = None` and `self.current.status = Status.CLOSED`
- When: it is translated
- Then: exit code 0 and one `assign` for each change

### TC-EFF-042 – Other forms that a step may use
- Verifies: REQ-EFF-042
- Given: a step with a docstring, an `assert`, `if`/`elif`/`else`, a call of an `@effect` step and `pass`
- When: it is translated
- Then: exit code 0 and each form is in the result (`pass` writes nothing)

### TC-EFF-043 – A form that a step may not use
- Verifies: REQ-EFF-043
- Given: one step each with `for`, `while`, a local variable, `try`, `with`, `return 1`, `del`, `lambda`, a comprehension and an assignment to a parameter; translated with `-o`
- When: each is translated
- Then: each: exit code not 0; the message names the file, the line and the form; no file is written

### TC-EFF-044 – The kind of an assigned value
- Verifies: REQ-EFF-044
- Given: the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`) and a step with a member to `status`, a whole number to a decimal value, `None` to `current` and a `Task` to `current`
- When: it is translated
- Then: exit code 0 for all four

### TC-EFF-045 – A value of the wrong kind
- Verifies: REQ-EFF-045
- Given: the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`) and four steps: a text to `rounds`, a member of another `Enum` to `status`, `None` to a value that cannot be missing, a `Pomodoro` to `current`; translated with `-o`
- When: each is translated
- Then: each: exit code not 0; the message names the file, the line, the value and the kind that is needed; no file is written

### TC-EFF-046 – A fixed choice as parameter
- Verifies: REQ-EFF-046
- Given: the pomodoro model (`Status` with OPEN and CLOSED, `Task` with `title` and `status`, `Pomodoro` with `current: Task | None = None` and `rounds: attribute[int] = 0`) and a step `def mark(self, s: Status)` that sets `self.current.status = s`
- When: it is translated
- Then: exit code 0 and `action mark` holds `in attribute s : Status;`

### TC-EFF-047 – The forms of a step in the pilot
- Verifies: REQ-EFF-001, REQ-EFF-016, REQ-EFF-017, REQ-EFF-023, REQ-EFF-033 (measure HR-035)
- Given: the models `close_method`, `close_function` and `close_machine` of `prototype/effect`, one with a call, a start value redefined by a subclass, a fixed choice with texts and with numbers, and a getter
- When: each is translated, compared with its golden file, and checked with the pilot; the names are resolved with the dump of the pilot
- Then: each result equals its golden file; the pilot reports 0 errors; every checked name resolves to the element named in the check (HR-035)

### TC-EFF-048 – The faults of a step
- Verifies: REQ-EFF-014, REQ-EFF-040, REQ-EFF-043 (measure HR-036)
- Given: one model per fault of HR-034 (the cases of TC-EFF-014, 015, 020, 021, 028, 029, 031, 034, 036, 037, 040, 043, 045), and one fault in an imported file
- When: each is translated
- Then: each: exit code not 0; the message names file and line; no output file (HR-036)

### TC-SWR-094 – A mark whose plain name would reach another member
- Verifies: REQ-SWR-043
- Given: `class Car(Part)` with `engine: E`, `class Sport(Car)` with `v8: F = redefines(Car.engine)`, `class Truck(Part)` with `engine: attribute[float]`, and `class X`: `X(Sport, Truck)` with `y: F = redefines(Sport.engine)`; `X(Truck, Sport)` the same; `X(Truck, Car)` with `Car` not renamed and `y: F = redefines(Car.engine)`; `Car`, `Sport` and `Truck` in `cars.pyoil` and `X(Sport, Truck)` in a second file that imports `F`, `Sport` and `Truck`; and `X(Sport, Van)` with `Van(Car)` and `y: F = redefines(Car.engine)`
- When: each is translated
- Then: exit code 0; the translator warns that `X` inherits `engine` twice, except in the diamond where there is no message; `part def X` holds `part y : F redefines Car::engine;` in the first three, `part y : F redefines cars::Car::engine;` over two files, and `part y : F redefines engine;` in the diamond

### TC-SWR-095 – A class that renamed one declaration, and a class hidden by a member
- Verifies: REQ-SWR-043
- Given: `Car` with `engine: E`, `Truck` with `engine: attribute[float]`, `Van(Car)`, `X(Truck, Car)` with `y: F = redefines(Car.engine)` and `Z(X, Van)` with `w: F = redefines(Car.engine)`; the same with `Sport(Car)` renaming `engine`, `X(Sport, Truck)`, `redefines(Sport.engine)` and `Z(X, Car)`; with `Mid(X)` between `X` and `Z`; with `Car`, `Truck`, `Van` and `X` in `cars.pyoil` and `Z` in a second file that imports four; and `Truck` with a member `Car: E` and `X(Car, Truck)` or `X(Truck, Car)` with `y: F = redefines(Car.engine)`; and `Car` in `cars.pyoil` with a member `cars: F` in `Truck`
- When: each is translated
- Then: exit code 0, every message a warning; `part def Z` holds `part w : F redefines Car::engine;` (over two files `redefines cars::Car::engine;`), `part def X` keeps `part y : F redefines Car::engine;`, and in the hidden models `part y : F redefines $::m::Car::engine;` (with `Car` in another file `redefines $::cars::Car::engine;`)
