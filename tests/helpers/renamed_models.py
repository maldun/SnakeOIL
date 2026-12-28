"""Models of a name declared again below a class that renamed it (A-96, A-97, A-98).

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

# A-98: another class with a member of the same name, unrelated to the class of the mark.
# `Truck.engine` is an attribute, so the plain name is the wrong member for the mark.
TRUCK_HEAD = "from snakeoil import Part, attribute, redefines\n\n\n"
TRUCK = "class Truck(Part):\n    engine: attribute[float]\n\n\n"
VAN = "class Van(Car):\n    pass\n\n\n"
MIXED_HEAD = TRUCK_HEAD + ENGINES + ABOVE_CLASSES + "\n\n" + TRUCK
MIXED_LINE = "        part y : F redefines Car::engine;"

# One file: `Sport` renamed `engine`, `Truck` has its own
MIXED = MIXED_HEAD + "class X(Sport, Truck):\n    y: F = redefines(Sport.engine)\n"
# The same with the general types the other way round
MIXED_REVERSED = (
    MIXED_HEAD + "class X(Truck, Sport):\n    y: F = redefines(Sport.engine)\n"
)
# No renaming: `Car` and `Truck` both declare `engine`, the mark names `Car`
MIXED_PLAIN = (
    TRUCK_HEAD
    + ENGINES
    + "class Car(Part):\n    engine: E\n\n\n"
    + TRUCK
    + "class X(Truck, Car):\n    y: F = redefines(Car.engine)\n"
)
# The warning of the translator that goes with these models (the check looks for it)
MIXED_WARNING = "inherits 'engine'"

# Two files: `cars` holds `Car`, `Sport` and `Truck`; the model imports `F`, `Sport`, `Truck`
CARS_MIXED = MIXED_HEAD.rstrip("\n") + "\n"
MIXED_TWO_FILES = (
    "from cars import F, Sport, Truck\nfrom snakeoil import redefines\n\n\n"
    "class X(Sport, Truck):\n    y: F = redefines(Sport.engine)\n"
)
MIXED_TWO_FILES_LINE = "        part y : F redefines cars::Car::engine;"

# One file: a diamond. `Van(Car)` still hands `engine` down, so the plain name is right
DIAMOND = (
    TRUCK_HEAD
    + ENGINES
    + ABOVE_CLASSES
    + "\n\n"
    + VAN
    + "class X(Sport, Van):\n    y: F = redefines(Car.engine)\n"
)
DIAMOND_LINE = "        part y : F redefines engine;"
