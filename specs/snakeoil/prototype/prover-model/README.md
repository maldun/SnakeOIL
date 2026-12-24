# Throwaway experiment: which model can write the proofs? (2026-12-23)

Explore of G-CHECK.NEWTON. Six tasks: two about one step, then the four claims, each with the earlier ones given.

| File | What |
|---|---|
| `trial.py` | Asks a writer, takes only its proof, lets the check of `../iteration/` judge. After a refusal the writer gets the reason |
| `writers/` | A writer is any command: task on stdin, answer on stdout. Here for Ollama and Claude Code |
| `control.py` | Has to pass first: good proofs accepted, cheats refused |
| `renamed.py`, `renamed.json`, `names.lean` | Which lemma was replaced by which, collected from Mathlib's own notes |
| `lean415/` | My definitions, proofs and judge for Lean 4.15 (`LEAN=4.15`) |
| `attack415.py` | The 17 faults of `../iteration/attack.py` against Lean 4.15 |
| `run_all.sh` | Tests all open candidates with Lean 4.15; with a name also Lean 4.36, without and with hints |
| `summary.py` | Prints the table |
| `RECOMMENDATIONS.md` | Draft for users: what to use, and how to try a model |
| `results/` | All answers, proofs and verdicts |
| `SKILL.md` | Draft: how a model finds its way from the `.pyoil` file |

Needs Mathlib v4.36.0 in `third_party/mathlib` of the main folder (ignored by git); for `LEAN=4.15` also `third_party/lean-4.15.0` and `third_party/mathlib-4.15.0`.
Example: `python3 trial.py haiku "writers/claude.sh haiku" 4 3 3` (4 attempts, up to 3 rounds each, 3 at a time).
The first check after a restart is slow when Mathlib lies on a hard disk. `PROVER_LIBS=FOLDER` takes a copy of `third_party` on a faster disk; needed are all files of the folders `build/lib` below `mathlib*/.lake`, and `lean-4.15.0` (about 11 GB). Lean 4.36 does not work with the `.olean` files alone.
