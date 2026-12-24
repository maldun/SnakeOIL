# Throwaway experiment: a dedicated iteration, and Lean against Rocq (2026-12-23)

Explore of G-CHECK.NEWTON, idea of maldun. No code is taken over into `src`. Follows `prototype/newton/`.
Findings: `goals/G-CHECK.NEWTON/explore-findings.md`, sections 6 and 7.

| File | What |
|---|---|
| `newton_for.pyoil`, `newton_while.pyoil` | The same method; the procedure once with `for`, once with `iter` and `next` (do not translate) |
| `stub/` | Stand-in library: `Iteration` with `__iter__` and `__next__` |
| `gen.py` | Reads the class and writes definitions and claims for Lean or Rocq |
| `lean/`, `rocq/` | `Iteration`: the library, proved once. `Proof`: the four claims, one file for both loops |
| `check.py` | The interface: `check(prover, model, proof)` answers for each claim "proved" or why not |
| `attack.py` | Planted faults and dishonest proofs, the same for both provers |
| `try_floats.py` | Runs the claims exact and with floats; compares the two loops |
| `sysml/` | The SysML form by hand; `compare.py` compares it with the Python model in the pilot (about 80 s), `run.sh` evaluates single expressions |

Run here: `python3 check.py lean newton_for.pyoil lean/Proof.lean`, `python3 check.py rocq newton_while.pyoil rocq/Proof.v`,
`python3 attack.py lean`, `python3 attack.py rocq`, `python3.12 try_floats.py`. Needs `lean`, `rocq` with its standard library, `bwrap`.
`python3.12 sysml/compare.py` needs `podman` with the image `snakeoil-dev` and the pilot in `third_party/`.
