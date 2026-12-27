# Idea notes: claims about rounded numbers (G-CHECK.NEWTON, R-19)

2026-12-27, written by the agent on a question of maldun. Throwaway, not part of round 08. Nothing is decided.

## What was proved
`stays_above` of Newton's square root, with rounding, for every number of steps: `x*x >= a * (1 - u)^3`.
The exact claim `x*x >= a` is false with rounding.

| File | Prover | Rounding | Taken for granted | Check again |
|---|---|---|---|---|
| `rounding_newton.lean` | Lean 4.15, Mathlib | any rule with relative error at most `u` | Lean's three usual axioms | `lean` with Mathlib in `LEAN_PATH` |
| `rounding_newton.v` | Rocq 9.3.1, Flocq | the same, then shown for 53 bits, to nearest even (`u = 2^-53`) | the three usual axioms of the reals and `classic` | `rocq c` on a copy in a folder of its own |

## Limits
- No limit on the exponent: overflow and underflow are left out. Flocq has a format with underflow (FLT); it needs
  assumptions on the size of the inputs.
- The step is written by hand in both files, not generated from the model, and not run through the check of round 08.
- The Rocq check of the trials accepts three axioms only, so it would refuse `classic`.
- The program Gappa is not installed here.

## Not proved, only reasoned
| Claim | With rounding |
|---|---|
| `converges` | the error shrinks only down to a floor of a few `u * a`; the claim needs that term |
| `result_is_good` | should hold with a slightly wider tolerance, since the test is rounded too |
| `arrives` | should need `tol` several times larger than `u`; the table fails at `1e-17` |

## From Lean to Rocq
The Rocq proof of the general rule was written after the Lean one (one observation, one short claim, same writer).
The plan of the proof carried over step by step: the lower value `b = a (1 - u)`, the exact step `m` from it, `m (1 - u)`
below the rounded step, the mean inequality, the chain of inequalities, the induction. The tactic lines did not: they
were written anew. The one failure was in the part that is new in Rocq (the bound of Flocq).

- Neither prover can use the other's theorem. Each statement is proved again; taking it as an axiom would be refused.
- So the statements of both should come from one source, the model, as `gen.py` does for the exact claims.
- Not tried: whether a weaker model does better in the second prover when it is given the first proof.
- Exact proof first, then relax: each equality of a step becomes a bound with `(1 - u)`, and the claim gets the factor.

## Questions for a goal
- What does the author write for a claim under rounding, and is it another claim than the exact one?
- Does the library bring the rounding rule, as it brings the iteration?
