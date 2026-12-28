"""Models of a name declared again below a class that renamed it (A-96).

`L` redefines the member `e` of `G` under the name `h`, so in SysML `L` hands down no
`e`. The expected lines are written by hand from the requirement texts; the pilot
accepted these forms before the translator could write them.
"""

ENGINES = "class E(Part): ...\n\n\nclass F(E): ...\n\n\n"
GENERALS = "class G(Part):\n    e: E\n\n\nclass L(G):\n    h: F = redefines(G.e)\n\n\n"
HEAD = "from snakeoil import Part, redefines\n\n\n"

# One file: `N` declares the old name again
SAME_FILE = HEAD + ENGINES + GENERALS + "class N(L):\n    e: F\n"
SAME_FILE_LINE = "        part :>> G::e : F;"

# Two files: `cars` holds `G` and `L`, the model imports only `F` and `L`
CARS = HEAD + ENGINES + GENERALS.rstrip("\n") + "\n"
TWO_FILES = "from cars import F, L\n\n\nclass N(L):\n    e: F\n"
TWO_FILES_LINE = "        part :>> cars::G::e : F;"

# One file: a mark names the class that hands down the name no longer (A-94)
MARK = HEAD + ENGINES + GENERALS + "class N(L):\n    y: F = redefines(L.e)\n"
MARK_LINE = "        part y : F redefines G::e;"
