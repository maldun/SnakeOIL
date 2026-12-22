# Throwaway experiment: a theorem written in SnakeOIL, proved in Lean (2026-12-22)

No code is taken over into `src`. Findings: `ideas/formal-checks-goal-notes.md`, last section.

| File | What |
|---|---|
| `newton_theorems.pyoil` | Formula and two theorems (does not translate) |
| `gen.py` | Writes the Lean statements and puts the proofs behind them |
| `proofs.txt` | The proofs, written by the agent |
| `newton_convergence.lean` | Both theorems and the convergence after n steps; that last statement is written by hand |
| `newton_class.pyoil` | Second form: formula, sequence and theorems in one class (idea of maldun) |
| `gen_class.py`, `proofs_class.txt` | The same for the class; here "after n steps" is generated too |
| `run_class.py` | Runs the theorems as ordinary Python for the first steps, with fractions and with floats |

From the root of the repository, no output but the list of assumptions means proved:
`lean specs/snakeoil/prototype/theorem/newton_convergence.lean`
