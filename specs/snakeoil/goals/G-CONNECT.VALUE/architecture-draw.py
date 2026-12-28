"""Draw `architecture-a.pyoil` and `architecture-b.pyoil` from their translation (needs `dot`).

Usage, from the repository root: PYTHONPATH=src python3 <this file>. It translates each model and
writes the picture next to it. It reads only the flat form used here: parts with ports and
connections between them. A part is put in the reader's or writer's box by the node number in
its text. Orange: the text of the part says NEW; yellow: CHANGED; white: unchanged.
"""

import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PART = re.compile(r"part (\w+) \{\s*doc /\* (N-[\d.]+)\. (.*?) \*/(.*?)\}", re.S)
PORT = re.compile(r"port (\w+) : ~?\w+;")
LINK = re.compile(r"interface \w+ connect (\w+)\.(\w+) to (\w+)\.\w+;")
BOXES = {"N-2": "N-2 reader", "N-3": "N-3 writer"}


def node(name: str, number: str, text: str) -> str:
    colour = "#ffcc80" if text.startswith("NEW") else "#fff3b0" if "CHANGED" in text or "To check" in text else "#ffffff"
    words = re.sub(r"(.{1,30})(\s+|$)", r"\1\\n", text.replace('"', "'"))
    return f'{name} [label="{number}  {name}\\n\\n{words}" style="filled,rounded" fillcolor="{colour}"];'


def draw(variant: str) -> None:
    model = HERE / f"architecture-{variant}.pyoil"
    with tempfile.TemporaryDirectory() as folder:
        out = Path(folder) / "a.sysml"
        subprocess.run([sys.executable, "-m", "snakeoil", "translate", str(model), "-o", str(out)], check=True)
        text = out.read_text()
    parts = PART.findall(text)
    dot = ["digraph A {", "rankdir=LR; nodesep=0.35; ranksep=1.1; fontname=Helvetica;",
           "node [shape=box fontname=Helvetica fontsize=10]; edge [fontname=Helvetica fontsize=9];"]
    for key, label in BOXES.items():
        dot += [f'subgraph cluster_{key[-1]} {{ label="{label}"; color="#4a6fa5"; style=rounded;']
        dot += [node(n, k, t) for n, k, t, _ in parts if k.startswith(key)]
        dot += ["}"]
    dot += [node(n, k, t) for n, k, t, _ in parts if not k.startswith(tuple(BOXES))]
    dot += [f'{a} -> {b} [label="{port}" color="{"#999999" if port == "problems" else "#1b5e20"}"];'
            for a, port, b in LINK.findall(text)]
    target = HERE / f"architecture-{variant}.png"
    subprocess.run(["dot", "-Tpng", "-Gdpi=120", "-o", str(target)], input="\n".join([*dot, "}"]), text=True, check=True)
    print(target.name, len(parts), "parts", len(LINK.findall(text)), "connections")


for variant in ("a", "b"):
    draw(variant)
