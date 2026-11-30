"""A-21: adds `doc` to the hand-made models and field lists of the protected tests (IF-002 v7).

Every substitution must match exactly once, else nothing is written. Run from the repository root.
"""

import sys
from pathlib import Path

CELSIUS = 'doc=["Temperature in degrees Celsius."]'
PATCHES = {
    "tests/acceptance/contract/test_if_002_slice4.py": [
        (
            'field_names(NestedPart) == ["name", "line", "members"]',
            'field_names(NestedPart) == ["name", "line", "members", "doc"]',
        ),
    ],
    "tests/acceptance/contract/test_if_002_slice5.py": [
        (
            'field_names(NestedAction) == ["name", "line", "members"]',
            'field_names(NestedAction) == ["name", "line", "members", "doc"]',
        ),
        (
            'field_names(ActionDef) == ["name", "line", "members"]',
            'field_names(ActionDef) == ["name", "line", "members", "doc"]',
        ),
    ],
    "tests/acceptance/contract/test_if_002_slice6.py": [
        (
            'field_names(StateDef) == ["name", "initial", "actions", "line"]',
            'field_names(StateDef) == ["name", "initial", "actions", "line", "doc"]',
        ),
        (
            '        "transitions",\n        "line",\n    ]',
            '        "transitions",\n        "line",\n        "doc",\n    ]',
        ),
    ],
    "tests/helpers/mocks/if_002_structure_model.py": [
        ('UnitType("Celsius", "float", 7)', f'UnitType("Celsius", "float", 7, {CELSIUS})'),
    ],
    "tests/helpers/mocks/thermostat_model.py": [
        ('UnitType("Celsius", "float", 17)', f'UnitType("Celsius", "float", 17, {CELSIUS})'),
    ],
    "tests/acceptance/writer/test_write_structure_slice5.py": [
        (
            '            ActionFlow("glow_flow", (("Radiate", "glow"), ("Receive", "glow")), 60),\n'
            "        ],\n    )\n",
            '            ActionFlow("glow_flow", (("Radiate", "glow"), ("Receive", "glow")), 60),\n'
            '        ],\n        doc=["Switch on, shine, and light the wall."],\n    )\n',
        ),
    ],
    "tests/acceptance/writer/test_write_structure_slice6.py": [
        (
            '            TransitionDef("crash", "Running", "Over", HIT, None, 40),\n'
            "        ],\n        20,\n    )\n",
            '            TransitionDef("crash", "Running", "Over", HIT, None, 40),\n'
            "        ],\n        20,\n"
            '        doc=[\n            "Idle until space is pressed, running until the snake hits a wall or itself."\n        ],\n'
            "    )\n",
        ),
    ],
}

texts = {}
for path, pairs in PATCHES.items():
    text = Path(path).read_text(encoding="utf-8")
    for old, new in pairs:
        if new in text:
            continue  # already patched
        if text.count(old) != 1:
            sys.exit(f"{path}: expected exactly one {old!r}; nothing changed")
        text = text.replace(old, new)
    texts[path] = text
for path, text in texts.items():
    Path(path).write_text(text, encoding="utf-8")
print("patched:", ", ".join(texts))
