#!/usr/bin/env python3
"""A-57 / A-58: the text edits of the specification (run by install-a57.sh from the repository root).

Each edit is an exact replacement that must match once; an edit that is already applied is skipped,
so the script is safe to run twice. Nothing is changed in a file if one of its edits fails.
Status lines are not touched: the amendments, signed by maldun, are the approval.
"""

import re
import sys

SP = "specs/snakeoil/"
N21 = SP + "nodes/N-3-writer/nodes/N-3.1-structure-writer/requirements.md"
N22 = SP + "nodes/N-3-writer/nodes/N-3.2-requirement-writer/requirements.md"
N23 = SP + "nodes/N-3-writer/nodes/N-3.3-behavior-writer/requirements.md"
R21 = SP + "nodes/N-2-reader/nodes/N-2.1-structure-reader/requirements.md"
R22 = SP + "nodes/N-2-reader/nodes/N-2.2-requirement-reader/requirements.md"
N5 = SP + "nodes/N-5-reference-check/requirements.md"
TOP = SP + "requirements.md"
TS = SP + "test-spec.md"
DEV = "docs/deviations.md"
HIST = "A-57 and A-58 proposed 2026-12-21 (maldun signed A-57)"


def load(path: str) -> str:
    with open(path, encoding="utf-8") as f:
        return f.read()


def block_bounds(text: str, rid: str) -> tuple[int, int]:
    start = text.find(f"### {rid} ")
    if start < 0:
        sys.exit(f"{rid}: block not found")
    nxt = text.find("\n### ", start + 5)
    return start, len(text) if nxt < 0 else nxt


def set_field(text: str, rid: str, field: str, value: str) -> str:
    a, b = block_bounds(text, rid)
    block = text[a:b]
    pat = re.compile(rf"^- {field}: .*$", re.M)
    if not pat.search(block):
        sys.exit(f"{rid}: field {field} not found")
    new = pat.sub(lambda _m: f"- {field}: {value}", block, count=1)
    return text[:a] + new + text[b:]


def requirement(text: str, rid: str, title: str | None, fields: dict[str, str]) -> str:
    a, b = block_bounds(text, rid)
    if HIST in text[a:b]:
        return text  # already applied
    if title is not None:
        head = re.compile(rf"^### {re.escape(rid)} – .*$", re.M)
        text = head.sub(lambda _m: f"### {rid} – {title}", text, count=1)
    for field, value in fields.items():
        text = set_field(text, rid, field, value)
    a, b = block_bounds(text, rid)
    block = text[a:b]
    if "- History: " in block:
        block = re.sub(r"^(- History: .*)$", lambda m: f"{m[1]}; {HIST}", block, count=1, flags=re.M)
    else:
        sys.exit(f"{rid}: no History line")
    return text[:a] + block + text[b:]


def replace(text: str, old: str, new: str, what: str) -> str:
    if text.count(old) == 1:
        return text.replace(old, new)
    if text.count(new) >= 1 and old not in text:
        return text  # already applied
    sys.exit(f"{what}: anchor found {text.count(old)} times; nothing changed in this file")


def save(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print("patched", path)


def edit_file(path: str, apply) -> None:
    text = load(path)
    new = apply(text)
    if new != text:
        save(path, new)


# ---- top level ------------------------------------------------------------------------------
def top(t: str) -> str:
    return requirement(t, "REQ-STR-007", "Names as written", {
        "Text": "The SnakeOILSystem shall write member names and type names exactly as they are in the model.",
        "Rationale": "A-57: no conversion of names; `max_safe` stays `max_safe`, so a SysML text can be turned back into the same model. The comparison with the OMG originals converts the names (REQ-CHK-017).",
    })


# ---- structure writer -----------------------------------------------------------------------
def structure_writer(t: str) -> str:
    t = requirement(t, "REQ-SWR-001", None, {
        "Text": "The StructureWriter shall name the package after the model module as it is written.",
        "Rationale": "Example: module `thermostat_structure` gives `package thermostat_structure`.",
    })
    t = requirement(t, "REQ-SWR-007", None, {
        "Text": "The StructureWriter shall write member names as they are in the model.",
        "Rationale": "REQ-STR-007. Example: `max_safe` stays `max_safe`.",
    })
    t = requirement(t, "REQ-SWR-008", None, {
        "Rationale": "REQ-STR-008. The owner is the part, followed by the names of the nested parts around the port; owner, nested parts and port name are joined with underscores and end in `_Port` (A-57). Example: port power_on of Heater gives `port def Heater_power_on_Port { in power_on : Boolean; }` and `port power_on : Heater_power_on_Port;`; the same port in the nested part Coil of Heater gives `port def Heater_Coil_power_on_Port`. The same rule holds for signature ports (REQ-SWR-009).",
    })
    t = requirement(t, "REQ-SWR-014", "Names are not converted", {
        "Text": "The StructureWriter shall write every name exactly as it is in the model: it shall neither remove nor add an underscore and shall not change the case of a letter.",
        "Rationale": "A-57 replaces the camel case rule (F-5, A-22). Examples: `max_safe`, `a__b`, `_x`, `x_`, `r1_1` and `a_1` stay as they are. The old conversion lives on in the comparison with the originals (REQ-CHK-017).",
    })
    t = requirement(t, "REQ-SWR-015", None, {
        "Rationale": "Found by the slice 2 verification (F-6); since A-57 names are not converted, so only a name that is used twice collides. Example: error naming `max_safe` for two members `max_safe`.",
    })
    t = requirement(t, "REQ-SWR-019", None, {
        "Text": "The StructureWriter shall write a nested part as `part name { ... }` with its members inside, one indentation step deeper, and its name as written.",
        "Rationale": "Example: `ReflectingSource` gives `part ReflectingSource {` (A-58: the translator derives no name; the comparison lowers the first letter).",
    })
    t = requirement(t, "REQ-SWR-022", None, {
        "Rationale": "The nested name is written as it is (REQ-SWR-019, A-58). Example: `action SendOnOffCmd {`.",
    })
    t = requirement(t, "REQ-SWR-025", None, {
        "Text": "The StructureWriter shall write an action usage as `action name : Type;` with its name as written.",
        "Rationale": "Example: `illuminate_region` gives `action illuminate_region : IlluminateRegion;`.",
    })
    t = requirement(t, "REQ-SWR-029", None, {
        "Text": "If two members of one action (parameters, nested actions or flows), two action usages, or an action usage and a definition of the package, get the same name, then the StructureWriter shall report an error naming both.",
        "Rationale": "Applies the collision rule of REQ-SWR-015 to the members of an action and to action usages; the members of one action share one namespace, and the action usages share the package namespace with the definitions (A-13). Example: the usage `glow` and the attribute definition `glow`.",
    })
    t = requirement(t, "REQ-SWR-037", None, {
        "Text": "The StructureWriter shall write each member of an attribute definition as an attribute usage with its name as written and its type inside the attribute definition.",
        "Rationale": "Example: `attribute def VehicleStatus { attribute gear_setting : Integer; }`.",
    })
    t = requirement(t, "REQ-SWR-042", None, {
        "Text": "The StructureWriter shall write the subsetted member of a part usage as the keyword subsets and its name as written after the type.",
    })
    t = requirement(t, "REQ-SWR-043", None, {
        "Text": "The StructureWriter shall write the redefined member of a part usage as the keyword redefines and its name as written after the type.",
        "Rationale": "Example: `part small_eng : SmallEngine redefines eng;`.",
    })
    return t


def requirement_writer(t: str) -> str:
    return requirement(t, "REQ-RQW-011", None, {
        "Text": "The RequirementWriter shall write an attribute path as the parameter name followed by the member names as written, separated by dots.",
        "Rationale": "Example: `t.max_safe`, `t.sensor.limit`.",
    })


def behavior_writer(t: str) -> str:
    t = requirement(t, "REQ-SWR-030", None, {
        "Text": "The BehaviorWriter shall write each state machine as a state definition with the name of the class, containing the reference `ref _<Part> : <Part>;` named with a leading underscore and the class name of the subject.",
        "Rationale": "REQ-BEH-001, REQ-BEH-006 (A-16, A-58). Example: `state def GameFlow { ref _SnakeGame : SnakeGame; ... }`. Pilot spike 2026-11-28; the pilot accepts the name with the underscore (A-58, dry run).",
    })
    t = requirement(t, "REQ-SWR-035", None, {
        "Text": "If two members of one state machine (states, transitions, the subject reference), or a state definition and another definition of the package, get the same name, then the BehaviorWriter shall report an error naming both, and a name that is a reserved word shall be written as in REQ-SWR-013 and give the warning of REQ-SWR-012.",
    })
    t = requirement(t, "REQ-SWR-036", "Subject reference", {
        "Text": "The BehaviorWriter shall name the reference to the subject of a machine with a leading underscore and the class name of the subject.",
        "Rationale": "A-58. The pilot rejects a reference with the name of its type (`ref gadget : gadget;`, F-1 of slice 6, A-17); the underscore means that this never happens, so the error case of A-17 is gone. Example: `class gadget(Part)` gives `ref _gadget : gadget;`.",
    })
    return t


# ---- readers ----------------------------------------------------------------------------------
def structure_reader(t: str) -> str:
    return requirement(t, "REQ-SRD-030", None, {
        "Rationale": "Example: `SendOnOffCmd` inside `IlluminateRegion`; the usage name is the class name as written (A-58).",
    })


def requirement_reader(t: str) -> str:
    return requirement(t, "REQ-RQR-020", None, {
        "Text": "When a requirement has no constraint, the RequirementReader shall name its subject parameter after the subject part as written, with the suffix _unconstrained.",
        "Rationale": "Owner decision 2026-11-19 (F-8): a reader of the SysML text must see that no constraint was given; a bare `t` says nothing. A-58: the name of the part stays as written. Example: subject `Thermostat` gives `Thermostat_unconstrained`.",
    })


# ---- the comparison with the originals (new requirement, N-5) ---------------------------------
CMP_TEXT = (
    "When the ReferenceCheck compares the translation of a port with its OMG original, it shall first convert the names of the translation into the style of the original: "
    "an underscore between two letters or digits, unless both are digits, is removed and the next character capitalized; the package name starts with a capital; "
    "a usage that is declared with a capital first letter gets a lower-case first letter, in its declaration and in its references, but not where a name stands for a type; "
    "one leading underscore is removed."
)


def nodes5(t: str) -> str:
    if "### REQ-CHK-017" in t:
        return t
    block = (
        "### REQ-CHK-017 – Names of a translation in the style of the originals\n"
        "- Level: high   Subject: ReferenceCheck\n"
        "- Group: Check the corpus\n"
        f"- Text: {CMP_TEXT}\n"
        "- Rationale: A-57, A-58: the translator writes names as they are (`max_safe`, `part Lamp`), the OMG originals use camel case and small first letters (`maxSafe`, `part lamp`). The conversion is the rule of the withdrawn camel case conversion, now in `tools/model_names.py`, and the only place that knows the style of the originals. Example: `flashlight.pyoil` still equals the OMG `Flashlight.sysml` after the conversion.\n"
        "- Parent: REQ-REF-013\n"
        "- Priority: Must\n"
        "- Verification method: Test\n"
        "- Acceptance criterion: the scenario of the check passes with the stated values\n"
        "- Verified by: TC-CHK-017\n"
        "- Status: Draft\n"
        "- History: A-57 and A-58 proposed 2026-12-21\n\n"
    )
    t = replace(t, "## Assumptions\n", block + "## Assumptions\n", "N-5 blocks")
    t = re.sub(r"^(\| 3 \| Check the corpus \| [^|]* \| [^|]*?)( \|)$", lambda m: f"{m[1]}, REQ-CHK-017{m[2]}", t, count=1, flags=re.M)
    row = "| REQ-CHK-015 | high | REQ-REF-001 | ReferenceCheck | – | – | TC-CHK-015, TC-CHK-016 | Draft |"
    return replace(t, row, row + "\n| REQ-CHK-017 | high | REF-013 | ReferenceCheck | – | – | TC-CHK-017 | Draft |".replace("REF-013", "REQ-REF-013"), "N-5 matrix")


# ---- test spec --------------------------------------------------------------------------------
def test_spec(t: str) -> str:
    pairs = [
        ("| TC-SWR-007 | REQ-SWR-007 | unit | member max_safe | maxSafe | exact (stage 1) |",
         "| TC-SWR-007 | REQ-SWR-007 | unit | member max_safe | max_safe | exact (stage 1) |"),
        ("| TC-SWR-014 | REQ-SWR-014 | unit | 1 | thirteen member names | camel case rule | exact (stage 1) |",
         "| TC-SWR-014 | REQ-SWR-014 | unit | 1 | thirteen member names | the same names, not converted | exact (stage 1) |"),
        ("| TC-RQW-011 | REQ-RQW-011 | unit | 1 | `t.maxSafe`, `t.sensor.limitX` | as in the scenario | exact (stage 1) |",
         "| TC-RQW-011 | REQ-RQW-011 | unit | 1 | `t.max_safe`, `t.sensor.limit_x` | as in the scenario | exact (stage 1) |"),
        ("| TC-SWR-040 | REQ-SWR-036 | unit | 1 | a machine on the part `gadget` (lower camel case), and one on the part `do` | one error naming the machine and the subject; no text is presented as valid | exact (stage 1) |",
         "| TC-SWR-040 | REQ-SWR-036 | unit | 1 | a machine on the part `gadget`, on the part `Gadget` and on the part `do` | no error; `ref _gadget : gadget;`, `ref _Gadget : Gadget;` and `ref _do : 'do';` | exact (stage 1) |"),
        ("| TC-SWR-071 | REQ-SWR-064 | component | 1 | a context with the members `max_safe` and `maxSafe` | one error naming both | exact (stage 1) |",
         "| TC-SWR-071 | REQ-SWR-064 | component | 1 | a context with the members `max_safe` and `maxSafe` | no error, both written | exact (stage 1) |"),
        ("| TC-SWR-079 | REQ-SWR-064 | component | 1 | `max_safe` and `maxSafe` in a nested part of a context | one error naming both | exact (stage 1) |",
         "| TC-SWR-079 | REQ-SWR-064 | component | 1 | `max_safe` and `maxSafe` in a nested part of a context | no error | exact (stage 1) |"),
        ("| TC-SYN-007 | REQ-SYN-007 | component | 1 | A declarative port is read: lamp.pyoil | the text has a port usage `powerOn` whose definition holds `in powerOn : Boolean;` | exact (stage 1) |",
         "| TC-SYN-007 | REQ-SYN-007 | component | 1 | A declarative port is read: lamp.pyoil | the text has a port usage `power_on` whose definition holds `in power_on : Boolean;` | exact (stage 1) |"),
        ("| TC-STR-007 | REQ-STR-007 | component | 1 | Member names in lower camel case, type names unchanged: lamp.pyoil | `max_value` is written `maxValue` and `power_on` is written `powerOn`; Celsius, Sensor and Heater keep their names | exact (stage 1) |",
         "| TC-STR-007 | REQ-STR-007 | component | 1 | Member and type names are written as they are: lamp.pyoil | `max_value` stays `max_value` and `power_on` stays `power_on`; Celsius, Sensor and Heater keep their names | exact (stage 1) |"),
        ("| TC-STR-008 | REQ-STR-008 | component | 1 | A declarative port: lamp.pyoil | `port def HeaterPowerOnPort` with exactly `in powerOn : Boolean;`; `port powerOn : HeaterPowerOnPort;` inside Heater | exact (stage 1) |",
         "| TC-STR-008 | REQ-STR-008 | component | 1 | A declarative port: lamp.pyoil | `port def Heater_power_on_Port` with exactly `in power_on : Boolean;`; `port power_on : Heater_power_on_Port;` inside Heater | exact (stage 1) |"),
        ("| TC-RQR-020 | REQ-RQR-020 | unit | 1 | a requirement without constraint has a parameter named after the part and _unconstrained | as in the scenario | exact (stage 1) |",
         "| TC-RQR-020 | REQ-RQR-020 | unit | 1 | a requirement without constraint has a parameter named after the part as written and _unconstrained | as in the scenario | exact (stage 1) |"),
        ("- Then: its parameter is `t_unconstrained`; for a part named Thermostat it would be `thermostat_unconstrained`",
         "- Then: its parameter is `T_unconstrained`; for a part named Thermostat it would be `Thermostat_unconstrained`"),
        ("### TC-SWR-007 – MaxSafe\n- Verifies: REQ-SWR-007\n- Given: A part with the member max_safe and one with already camel-cased name Speed.\n- When: It is written.\n- Then: `max_safe` is written `maxSafe`; type names are unchanged.",
         "### TC-SWR-007 – Member names as written\n- Verifies: REQ-SWR-007\n- Given: A part with the member max_safe and one with the name Speed.\n- When: It is written.\n- Then: `max_safe` is written `max_safe` and `Speed` is written `Speed`; type names are unchanged."),
        ("- Then: The text has `port def HeaterPowerOnPort {` with `in powerOn : Boolean;` and the usage `port powerOn : HeaterPowerOnPort;`; the port definition comes before `part def Heater`.",
         "- Then: The text has `port def Heater_power_on_Port {` with `in power_on : Boolean;` and the usage `port power_on : Heater_power_on_Port;`; the port definition comes before `part def Heater`."),
        ("### TC-SWR-014 – Camel case rule\n- Verifies: REQ-SWR-014",
         "### TC-SWR-014 – Names are not converted\n- Verifies: REQ-SWR-014"),
        ("- Then: The SysML names are maxSafe, aB, _x, _, x_, __x__, my2nd, plain, r1_1, a1__2, v1_2_3, x1Y and a1.",
         "- Then: The SysML names are max_safe, a__b, _x, _, x_, __x__, my_2nd, plain, r1_1, a1__2, v1_2_3, x1_y and a_1."),
        ("### TC-SWR-015 – One error each naming both\n",
         "### TC-SWR-015 – One error each naming the name\n"),
        ("- Given: (1) members max_safe and maxSafe in one part; (2) ports p_q and pQ in one part; (3) a signature port with a parameter result and an output; (4) a part HPowerPort and a part H with a port power.\n- When: Each model is written.\n- Then: Each gives exactly one error, naming both names (for (3) the name result, for (4) the name HPowerPort).",
         "- Given: (1) the member max_safe twice in one part; (2) the port p_q twice in one part; (3) a signature port with a parameter result and an output; (4) a part H_power_Port and a part H with a port power.\n- When: Each model is written.\n- Then: Each gives exactly one error, naming the name (for (3) the name result, for (4) the name H_power_Port)."),
        ("### TC-RQW-011 – `t.maxSafe`, `t.sensor.limitX`\n- Verifies: REQ-RQW-011\n- Given: paths with underscores\n- When: they are written\n- Then: the members are in lower camel case, separated by dots",
         "### TC-RQW-011 – `t.max_safe`, `t.sensor.limit_x`\n- Verifies: REQ-RQW-011\n- Given: paths with underscores\n- When: they are written\n- Then: the members are as written, separated by dots"),
        ("### TC-SWR-040 – A subject named like its reference is an error\n- Verifies: REQ-SWR-036\n- Given: the part `gadget` and the machine M at line 3 with subject gadget, and the same with the part `do`\n- When: it is written\n- Then: one error naming M at line 3 and the subject; no text is presented as valid",
         "### TC-SWR-040 – The subject reference has a leading underscore\n- Verifies: REQ-SWR-036\n- Given: the part `gadget`, the part `Gadget` and the part `do`, each with a machine on it\n- When: it is written\n- Then: no error; the references are `ref _gadget : gadget;`, `ref _Gadget : Gadget;` and `ref _do : 'do';`"),
    ]
    for old, new in pairs:
        t = replace(t, old, new, old[:60])
    return t


def test_spec_new(t: str) -> str:
    if "TC-CHK-017" in t:
        return t
    row = "| TC-CHK-016 |"
    rows = [line for line in t.split("\n") if line.startswith(row)]
    if len(rows) != 1:
        sys.exit("TC-CHK-016 row not found once")
    t = t.replace(rows[0], rows[0] + "\n| TC-CHK-017 | REQ-CHK-017 | unit | 1 | texts with names as written | the names are converted; `_SnakeGame`, `Lamp` as a usage and its references give the style of the originals; types, comments and strings are kept | exact (stage 1) |", 1)
    start = t.index("### TC-CHK-016 –")
    nxt = t.find("\n### ", start + 5)
    section = (
        "\n### TC-CHK-017 – Names of a translation in the style of the originals\n"
        "- Verifies: REQ-CHK-017\n"
        "- Given: texts with names such as `max_safe`, `a__b`, `r1_1`, `a_1`\n"
        "- When: the names are converted by `tools/model_names.py`\n"
        "- Then: `max_safe` gives `maxSafe`, `a__b` gives `aB`, `r1_1` stays, `a_1` gives `a1`\n"
        "- And: a package `my_model` gives `MyModel`; a usage `part Lamp` and its references give `lamp`, a type `: Lamp` and `part def Lamp` stay; `_SnakeGame` gives `snakeGame`\n"
        "- And: `Heater_Coil_power_on_Port` gives `HeaterCoilPowerOnPort`\n"
        "- And: the translations of the OMG ports equal their originals after the conversion (TC-REF-010, TC-REF-011, TC-REF-014, TC-REF-023, stage 3)\n"
    )
    return t[:nxt] + "\n" + section.rstrip("\n") + t[nxt:]


# ---- deviations ------------------------------------------------------------------------------
def deviations(t: str) -> str:
    lines = t.split("\n")
    out = []
    for line in lines:
        if line.startswith("| D-2 |") and "REQ-SWR-014" in line:
            line = "| D-2 | (removed by A-57: names are written as they are; the comparison with the originals converts them, REQ-CHK-017) | | |"
        if line.startswith("| D-4 |") and "FlashlightStructure" in line:
            line = line.replace("(`flashlight_structure` gives `FlashlightStructure`)", "(`flashlight_structure` gives `package flashlight_structure`)")
        out.append(line)
    return "\n".join(out)


def architecture(t: str) -> str:
    if "reqChk017Node" in t:
        return t
    anchor = "    satisfy reqChk015Node by system.referenceCheck;\n"
    link = (
        "    requirement reqChk017Node : Spec_snakeoil_nodes_N_5_reference_check::requirements::ReqChk017;\n"
        "    satisfy reqChk017Node by system.referenceCheck;\n"
    )
    return replace(t, anchor, anchor + link, "architecture.sysml")


def test_requirements(t: str, text: str) -> str:
    if "TR-A57-001" in t:
        return t
    pat = re.compile(r"^(\| \d+ \| Known answers \| [^|]* \| )([^|]*?)( \|)$", re.M)
    if not pat.search(t):
        sys.exit("test-requirements.md: group row 'Known answers' not found")
    t = pat.sub(lambda m: f"{m[1]}{m[2]}, TR-A57-001{m[3]}", t, count=1)
    return t.rstrip("\n") + "\n\n" + text.strip("\n") + "\n"


def main() -> None:
    edit_file(TOP, top)
    edit_file(N21, structure_writer)
    edit_file(N22, requirement_writer)
    edit_file(N23, behavior_writer)
    edit_file(R21, structure_reader)
    edit_file(R22, requirement_reader)
    edit_file(N5, nodes5)
    edit_file(TS, lambda t: test_spec_new(test_spec(t)))
    edit_file(DEV, deviations)
    edit_file(SP + "architecture.sysml", architecture)
    text = load(SP.replace("specs/snakeoil/", "specs/snakeoil/staging/a57/") + "test-requirements-a57.txt")
    edit_file(SP + "test-requirements.md", lambda t: test_requirements(t, text))


if __name__ == "__main__":
    main()
