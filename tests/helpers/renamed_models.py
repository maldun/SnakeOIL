"""Models of a name declared again below a class that renamed it (A-96, A-97).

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

# A-97: a mark that names the class that declares the member, above the class that renamed it.
# `Sport` redefines `engine` of `Car` under the name `v8`, so `X` sees no `engine`.
ABOVE_CLASSES = (
    "class Car(Part):\n    engine: E\n\n\n"
    "class Sport(Car):\n    v8: F = redefines(Car.engine)\n"
)

# One file
ABOVE = (
    HEAD
    + ENGINES
    + ABOVE_CLASSES
    + "\n\nclass X(Sport):\n    y: F = redefines(Car.engine)\n"
)
ABOVE_LINE = "        part y : F redefines Car::engine;"

# Two files: `cars` holds `Car` and `Sport`, the model imports only `F` and `Sport`
CARS_ABOVE = HEAD + ENGINES + ABOVE_CLASSES
ABOVE_TWO_FILES = (
    "from cars import F, Sport\nfrom snakeoil import redefines\n\n\n"
    "class X(Sport):\n    y: F = redefines(Sport.engine)\n"
)
ABOVE_TWO_FILES_LINE = "        part y : F redefines cars::Car::engine;"

# Two files: the model also imports `Car` and names it in the mark
ABOVE_IMPORTED = (
    "from cars import Car, F, Sport\nfrom snakeoil import redefines\n\n\n"
    "class X(Sport):\n    y: F = redefines(Car.engine)\n"
)
ABOVE_IMPORTED_LINE = "        part y : F redefines cars::Car::engine;"
