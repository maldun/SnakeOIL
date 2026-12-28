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

# A-99, F-13: a class that renamed one of two `engine` still hands the other one down.
# `X(Truck, Car)` redefines the member of `Car`; the `engine` of `Truck` comes down below it.
CAR = "class Car(Part):\n    engine: E\n\n\n"
SPORT = "class Sport(Car):\n    v8: F = redefines(Car.engine)\n\n\n"
ONCE_HEAD = TRUCK_HEAD + ENGINES + CAR + TRUCK + VAN
ONCE_X = "class X(Truck, Car):\n    y: F = redefines(Car.engine)\n\n\n"
ONCE_LINE = "        part w : F redefines Car::engine;"
ONCE_LINE_X = "        part y : F redefines Car::engine;"

# One file: `Van(Car)` hands down the `engine` of `Car`, `X` that of `Truck`
ONCE = ONCE_HEAD + ONCE_X + "class Z(X, Van):\n    w: F = redefines(Car.engine)\n"
# `Sport` renamed `engine`, `X(Sport, Truck)` keeps the one of `Truck`; `Z(X, Car)`
ONCE_SPORT = (
    TRUCK_HEAD
    + ENGINES
    + CAR
    + SPORT
    + TRUCK
    + "class X(Sport, Truck):\n    y: F = redefines(Sport.engine)\n\n\n"
    + "class Z(X, Car):\n    w: F = redefines(Car.engine)\n"
)
# A class without members between `X` and `Z`
ONCE_BETWEEN = (
    ONCE_HEAD
    + ONCE_X
    + "class Mid(X):\n    pass\n\n\n"
    + "class Z(Mid, Van):\n    w: F = redefines(Car.engine)\n"
)
# Two files: `cars` holds everything up to `X`, the model has `Z`
CARS_ONCE = ONCE_HEAD + ONCE_X.rstrip("\n") + "\n"
ONCE_TWO_FILES = (
    "from cars import Car, F, Van, X\nfrom snakeoil import redefines\n\n\n"
    "class Z(X, Van):\n    w: F = redefines(Car.engine)\n"
)
ONCE_TWO_FILES_LINE = "        part w : F redefines cars::Car::engine;"

# A-99, F-14: a member named like the class hides it in `Car::engine`.
# The name is written from the root of the namespace.
HIDDEN_TRUCK = "class Truck(Part):\n    engine: attribute[float]\n    Car: E\n\n\n"
HIDDEN = (
    TRUCK_HEAD
    + ENGINES
    + CAR
    + HIDDEN_TRUCK
    + "class X(Car, Truck):\n    y: F = redefines(Car.engine)\n"
)
HIDDEN_REVERSED = HIDDEN.replace("X(Car, Truck)", "X(Truck, Car)")
HIDDEN_LINE = "        part y : F redefines $::m::Car::engine;"

# Two files: `Car` is in `cars`, and a member of `Truck` is named `cars`
CARS_HIDDEN = TRUCK_HEAD + ENGINES + CAR.rstrip("\n") + "\n"
HIDDEN_TWO_FILES = (
    "from cars import Car, F\nfrom snakeoil import Part, attribute, redefines\n\n\n"
    "class Truck(Part):\n    engine: attribute[float]\n    cars: F\n\n\n"
    "class X(Car, Truck):\n    y: F = redefines(Car.engine)\n"
)
HIDDEN_TWO_FILES_LINE = "        part y : F redefines $::cars::Car::engine;"
