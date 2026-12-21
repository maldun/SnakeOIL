"""A-30: existing checks that expect the grouping by kind. `--check` changes nothing."""

import sys
from pathlib import Path

W = "tests/acceptance/writer/"
SHINE = """    action def Shine {
        doc /*
         * Shines,
         *   then stops.
         */
        action glow {
            doc /* Gives light. */
        }
    }
"""
ROOM = """    part def Room {
        part lamp {
            doc /* The lamp. */
        }
    }
"""

CHANGES: dict[str, list[tuple[str, str]]] = {
    # TC-SWR-060: the part of line 3 comes before the action of line 6
    W + "test_write_structure_a21.py": [
        (SHINE + "\n" + ROOM, ROOM + "\n" + SHINE),
    ],
    # TC-SWR-022 and the line numbers of the hand-made lamp model (TC-WRT-006)
    W + "test_write_structure_slice4.py": [
        ('        "Room",\n        14,\n', '        "Room",\n        32,\n'),
        ('                "Request", 8, doc=', '                "Request", 12, doc='),
        ('AttributeType("Glow", 12, doc=', 'AttributeType("Glow", 16, doc='),
        (
            '                [PortDecl("request", "out", "Request", 17)],\n                16,\n',
            '                [PortDecl("request", "out", "Request", 21)],\n                20,\n',
        ),
        (
            '                [PortDecl("glow", "out", "Glow", 21)],\n                20,\n',
            '                [PortDecl("glow", "out", "Glow", 27)],\n                26,\n',
        ),
        (
            "def test_tc_swr_022_definitions_come_before_the_parts() -> None:",
            "def test_tc_swr_022_definitions_keep_the_order_of_their_lines() -> None:",
        ),
        (
            '    """TC-SWR-022: attribute and port definitions are written before the part definitions.\n',
            '    """TC-SWR-022: part, attribute and port definitions are written in the order of their lines.\n',
        ),
        (
            "    Example: `attribute def Request;`, then `port def RequestPort`, then `part def Room`.\n",
            "    Example: `part def Room`, then `attribute def Request;`, then `port def RequestPort`.\n",
        ),
        (
            "    # Then the order in the text is attribute definition, port definition, part\n"
            "    order = [\n"
            '        text.index("attribute def Request;"),\n'
            '        text.index("port def RequestPort"),\n'
            '        text.index("part def Room"),\n'
            "    ]\n",
            "    # Then the order in the text is part, attribute definition, port definition\n"
            "    order = [\n"
            '        text.index("part def Room"),\n'
            '        text.index("attribute def Request;"),\n'
            '        text.index("port def RequestPort"),\n'
            "    ]\n",
        ),
    ],
    # TC-SWR-030
    W + "test_write_structure_slice5.py": [
        (
            "def test_tc_swr_030_the_order_of_definitions_is_fixed() -> None:",
            "def test_tc_swr_030_definitions_and_usages_keep_their_order() -> None:",
        ),
        (
            '    """TC-SWR-030: port definitions, action definition, its usage, then part definitions.\n',
            '    """TC-SWR-030: part, action definition, its usage and port definition keep their order.\n',
        ),
        (
            "    Example: the source order is part, usage, action, port definition.\n",
            "    Example: the source order is part, action, usage, port definition.\n",
        ),
        ("    # Given a model whose source order is different\n", "    # Given a model with the four in mixed kinds\n"),
        (
            '        action_defs=[ActionDef("IlluminateRegion", 5, [])],\n'
            '        action_usages=[ActionUsage("illuminate_region", "IlluminateRegion", 3)],\n',
            '        action_defs=[ActionDef("IlluminateRegion", 3, [])],\n'
            '        action_usages=[ActionUsage("illuminate_region", "IlluminateRegion", 5)],\n',
        ),
        (
            "    # Then the order is fixed\n"
            "    marks = [\n"
            '        "port def OnOffCmdPort",\n'
            '        "action def IlluminateRegion",\n'
            '        "action illuminateRegion : IlluminateRegion;",\n'
            '        "part def Context",\n'
            "    ]\n",
            "    # Then the order is that of the lines\n"
            "    marks = [\n"
            '        "part def Context",\n'
            '        "action def IlluminateRegion",\n'
            '        "action illuminateRegion : IlluminateRegion;",\n'
            '        "port def OnOffCmdPort",\n'
            "    ]\n",
        ),
    ],
    # TC-SWR-038
    W + "test_write_structure_slice6.py": [
        (
            "def test_tc_swr_038_state_definitions_come_after_the_parts() -> None:",
            "def test_tc_swr_038_state_definitions_keep_their_place() -> None:",
        ),
        (
            '    """TC-SWR-038: the order of definitions puts state definitions after the part definitions.\n',
            '    """TC-SWR-038: a state definition is written at the place of its line.\n',
        ),
        (
            "    Example: `port def KeyPort` before `part def SnakeGame` before `state def GameFlow`.\n",
            "    Example: `state def GameFlow` before `part def SnakeGame` before `port def KeyPort`.\n",
        ),
        (
            "    # Then the order is fixed\n"
            "    assert (\n"
            '        text.index("port def KeyPort")\n'
            '        < text.index("part def SnakeGame")\n'
            '        < text.index("state def GameFlow")\n',
            "    # Then the order is that of the lines\n"
            "    assert (\n"
            '        text.index("state def GameFlow")\n'
            '        < text.index("part def SnakeGame")\n'
            '        < text.index("port def KeyPort")\n',
        ),
    ],
    # TC-SWR-066
    W + "test_write_structure_slice9.py": [
        (
            "def test_tc_swr_066_derivation_usages_follow_the_order_of_the_ends() -> None:",
            "def test_tc_swr_066_derivation_usages_keep_the_order_of_their_bindings() -> None:",
        ),
        ("with the ends in definition order.\n", "with the ends in the order given.\n"),
        (
            "    # Then both heads and, for each, the three end lines in the order of the definition\n",
            "    # Then both heads and, for each, the three end lines in the order of its bindings\n",
        ),
        (
            '    assert "        #derivation connection : StopDerivation {\\n" + ends in text\n',
            "    first = (\n"
            '        "            end response ::> brakeResponse;\\n"\n'
            '        "            end stop ::> stopInTime;\\n"\n'
            '        "            end force ::> brakeForce;\\n"\n'
            '        "        }\\n"\n'
            "    )\n"
            '    assert "        #derivation connection : StopDerivation {\\n" + first in text\n',
        ),
    ],
    # TC-SRD-109
    "tests/acceptance/reader/test_read_structure_slice9.py": [
        ("ends in the order of the definition.\n", "ends in the order of the call.\n"),
        (
            "    # Then two derivation usages with the bindings in the order of the definition\n",
            "    # Then two derivation usages with the bindings in the order of the call\n",
        ),
        (
            '                ("stop", "stop_in_time"),\n'
            '                ("force", "brake_force"),\n'
            '                ("response", "brake_response"),\n'
            "            ],\n"
            '            line_of(source, "    StopDerivation(response=brake_response"),\n',
            '                ("response", "brake_response"),\n'
            '                ("stop", "stop_in_time"),\n'
            '                ("force", "brake_force"),\n'
            "            ],\n"
            '            line_of(source, "    StopDerivation(response=brake_response"),\n',
        ),
    ],
}

check = "--check" in sys.argv
done: dict[Path, str] = {}
for name, changes in CHANGES.items():
    path = Path(name)
    text = path.read_text()
    for old, new in changes:
        if new in text and old not in text:
            continue
        if text.count(old) != 1:
            sys.exit(f"{path} is not as expected ({old[:60]!r}); nothing changed")
        text = text.replace(old, new)
    done[path] = text
for path, text in done.items():
    if not check and path.read_text() != text:
        path.write_text(text)
        print("patched", path)
