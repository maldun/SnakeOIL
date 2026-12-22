# Notes: how an algorithm can be described

2026-12-22, written by the agent from a question of maldun. General notes on the language, no requirements and no
decisions; no goal has taken this up yet.

**Not an input for G-BEHAVIOR.MINISIM.** maldun wants to explore that goal in a fresh context. Do not read this file
into it and do not propose these forms there unless maldun asks.

## Three layers
| Layer | Question | SysML |
|---|---|---|
| 1. Promise | What must be true of the result? | A requirement whose subject is the calculation, with `assume constraint` and `require constraint` |
| 2. Formula | What is calculated in one step? | `calc def`, a pure function |
| 3. Procedure | How often, and when does it stop? | `action def` with `while` and `assign` |
| Way out | Code nobody checks | `rep language "Python" /* ... */` |

How much to prescribe: only the promise, if any method will do; promise and formula, if the method matters (two methods
give different numbers for the same step size); all three, if every program has to calculate the same step by step.

## Tried with the pilot (by hand, example: square root by Newton's method)
| Form | Result |
|---|---|
| `calc def NextGuess { in a : Real; in x : Real; return : Real = (x + a / x) / 2.0; }` | accepted |
| `calc def` that calls itself, with `if ... ? ... else ...` | accepted |
| `action def` with `then while <condition> { assign x := NextGuess(a, x); then assign steps := steps + 1; }` | accepted |
| `requirement def` with `subject c : Root; assume constraint { ... } require constraint { ... }` | accepted |
| `assume constraint` and `require constraint` inside a `calc def` | refused: they only stand in a requirement |
| `rep language "Python"` in an `action def` | accepted, nobody looks inside |

Accepted says nothing about the meaning; a person who knows SysML has to read these forms. `:=` for a value that
changes, as found in `prototype/effect/`.

## Sketch in the language (does not translate)
The example as a file: `newton-sketch.pyoil` (formula, procedure and promise).

## What a numerical algorithm has to say as well
- When it stops, and what happens if it has not got there after the largest number of steps.
- The allowed deviation: never "equal", always "within"; larger than the method's own error.
- The kind of number. A proof calculates with exact numbers, a program with rounded ones: a proof does not replace a
  test against a known answer.

## Proving that it is correct (tried 2026-12-22 on the same example)
| Question | Tool | Tried |
|---|---|---|
| Does one step keep a rule, with exact numbers? | z3 | Proved: the guess stays positive; after one step `x*x >= a`; from there each step cuts the error `x*x - a` to a quarter or less. A planted wrong claim (a fifth) was refused |
| Does the method come close to the true answer, for every input and step size? | Lean 4, for real analysis with its library Mathlib | Only the central equation `(y*y - a) * 4*x*x = (x*x - a)^2`, proved over fractions by Lean 4.36 without Mathlib; a wrong version was refused |
| Does it still hold with rounded numbers? | Gappa, or Rocq with Flocq | Not tried, not installed |
| Does the finished program do it? | Tests against known answers | Run as Python, see below |

**Exact numbers hide a real fault.** With `tol = 1e-9` and `a = 2e10` the sketch never gets there: it stops after 50
steps with the tolerance missed, because neighbouring floats lie too far apart. Calculated almost exactly it needs 22
steps. So the tolerance has to fit the size of the numbers (relative, not absolute), and no proof with exact numbers
shows this.

## Open questions
| Question | Note |
|---|---|
| Is a plain function with one `return` a formula (`calc def`), a shared rule function (REQ-SYN-059), or a helper? | All three look the same in Python; the overlay puts the text of a shared rule in place of its call |
| `while` in an `@effect` | The prototype EFFECT refuses it. Whether it ends cannot be checked in general; a largest number of steps would settle it |
| Which mathematical functions are allowed (`abs`, `sqrt`, `sin`) | SysML has library functions; a function from a Python module needs a promise (FR-26) |
| Units in arithmetic | Not settled |
