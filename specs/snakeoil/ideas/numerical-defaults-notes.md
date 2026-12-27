# Idea notes: default questions for numerical algorithms

2026-12-27. Idea of maldun; details are proposals of the agent. Nothing is decided, nothing is tried.

## The idea (maldun)
For a numerical algorithm there are basic statements that should be answered: Does the algorithm converge? Is the result
the one we ask for? Does a solution exist? Is it unique? A mechanism asks these by default; other statements can be added later.

## The problem has to be stated apart from the method
Today the class says how to calculate, and each claim spells out "correct" in its own way. With the problem stated once,
SnakeOIL can write the default claims itself. The names are made up.

```python
class NewtonRoot(so.NumericalMethod):
    def admissible(self, x: float) -> bool:  # where to look
        return x > 0

    def solves(self, x: float) -> bool:  # what we ask for
        return x * x == self.a
```

| Default question | Generated claim | Square root example |
|---|---|---|
| Does a solution exist? | some admissible `x` solves it | needs real numbers |
| Is it unique? | any two such `x` are equal | only because `x > 0` |
| Does the method converge? | the guesses approach the solution | an error bound is proved, not yet a limit |
| Is the result correct? | what is returned is within `tol` of solving it | `result_is_good` |
| Does it stop with a result? (added by the agent) | enough steps give a result | `arrives` |

## Points to settle
- **Real numbers.** The proofs so far use fractions, and no fraction squares to 2. Existence, uniqueness and limits are
  claims about real numbers (Mathlib has them; round 08 did not use them).
- **Measure of "correct".** A small `x^2 - a` is not the same as being near the root. The author chooses what `tol` means.
- **Unanswered questions.** Proposal: each default question is reported as proved, not proved, or set aside with a written
  reason; silence never looks like success. "Set aside" relaxes the decision of maldun for G-CHECK.NEWTON that every claim
  needs a proof.
- **Rounding.** Each question gets a second answer ("converges" becomes "gets within a floor"), see `rounding-notes.md`.
- **Later statements** (speed of convergence, sensitivity to the input) stay the author's own `@so.theorem` methods.

## Where it goes
Proposal: a goal of its own under G-CHECK, after NEWTON. Test the design with a second method where existence is not
obvious, such as bisection or a fixed-point iteration.
