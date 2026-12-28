# Idea: formulas that stay formulas

Not planned, no goal yet.

- With A-71 a requirement value is a finished number: SysML shows `48.0`, not "80 % of `longest`".
- Wish of maldun (2026-12-23): an expression class, for example on the model of SymPy or SageMath symbols, to define formulas cleanly.
- Open for Explore: a type of SnakeOIL's own that the reader reads from the source, or SymPy objects that only the overlay can run; a new dependency in the second case; how a formula is written in SysML and accepted by the pilot; what a version inherits (the formula, not the number).

## Further forms of `Expression` (maldun, 2026-12-27, chat; recorded by the agent)
Variant 3 of G-CONNECT.VALUE takes only `Expression(lambda g: ...)`. The other two forms maldun named are ideas, not planned:
- **A formula as a string:** `Expression("total = chassis + motor.speed")`. Open: ordinary editors and type checkers do not look inside the string, so a wrong name shows only at translation.
- **Symbols, as in SymPy:** `x = Expression("x")`, `y = Expression("y")`, `total = x + y`. Open: how a symbol is tied to an attribute, and how the translator follows it through assignments (read from the source, or run by the overlay).

