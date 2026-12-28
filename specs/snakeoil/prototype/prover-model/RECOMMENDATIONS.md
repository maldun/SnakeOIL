# Which model should write the proofs?

Draft for users of SnakeOIL, 2026-12-23. Based on one example (Newton's square root, six tasks) with Lean 4.36 and
Mathlib v4.36.0. The tests of the open models were stopped before the end; their part is preliminary. `python3 summary.py` prints the numbers.

## You may not need a model
| You want to | You need |
|---|---|
| Check a model whose proofs are there, change it and see the proof refused | Lean only. No model, no graphics card, for our example no Mathlib |
| Have new proofs written | A model, and Mathlib (about 8 GB on disk) |

Whoever writes a proof is never trusted. The check decides, so a weak model costs time but not correctness.

## Recommendation
| Situation | Use | Measured |
|---|---|---|
| Best result | Claude Sonnet 5.6 | 24 of 24 proved with the first answer, about 15 s each |
| Same service, smaller model | Claude Haiku 5.5 | 21 of 24 with the first answer, all 24 after one correction, about 17 s each |
| Everything on your own machine | **OProver-8B, Kimina-Prover-Distill-8B or Goedel-Prover-V2-8B, with Lean 4.15**, for short proofs. Preliminary | The two tasks about one step, four attempts each: each of the three 8 of 8, 7 with the first answer, about a minute each. With Lean 4.36 OProver proved 7 of 8, only 4 with the first answer. Longer claims: hardly tested, one accepted (`stays_above`, Goedel, Lean 4.15) |
| Not on its own | Goedel-Code-Prover-8B | 0 of 8 on the same tasks. It is made for a search program, which was not used here |

Known obstacle for open models: they learnt an older Lean (OProver: 4.15, by its paper). They use lemmas that are gone, and
tactics that behave differently today. Goedel-Prover-V2-8B: the same three
first answers were all refused with Lean 4.36 and all proved with Lean 4.15. Giving it the old names back was not enough. Telling OProver in the feedback which
name replaced a missing one did not help either (6 of 8 with, 7 of 8 without ; `renamed.json`, 13,189 names; about 23,500 of 189,600 lemmas of 4.15 are gone today; collected from Mathlib's own notes by `renamed.py`). So open models need the older Lean.

For Rocq no open model made for proofs was found. Claude (Opus) wrote the Rocq proofs of the example.

## Try it yourself
A writer is any command that reads the task from standard input and prints its answer; it gets the number of the attempt
as last argument. Two are in `writers/`.

    python3 control.py                                                      # first: does the check work here?
    python3 trial.py mymodel "python3 writers/ollama.py MODEL" 1 3 1        # 1 attempt per task, up to 3 rounds, 1 at a time
    python3 trial.py mymodel "python3 writers/ollama.py MODEL" 4 3 1 converges   # one task only, 4 attempts
    python3 trial.py haiku2 "writers/claude.sh haiku" 1 3 2                 # Claude Code
    LEAN=4.15 python3 trial.py mymodel-old "python3 writers/ollama.py MODEL" 1 3 1    # judge with Lean 4.15
    HINTS=1 python3 trial.py mymodel-hints "python3 writers/ollama.py MODEL" 1 3 1    # tell the successor of a missing name
    python3 summary.py

- Tasks from easy to hard: `one_step_above`, `one_step_shrinks`, `stays_above`, `converges`, `result_is_good`, `arrives`.
- Answers, proofs and verdicts are in `results/NAME/`. An answer once given is not asked for again; use a new name for a new trial.
- Give each model the wording and the system message of its model card (`TASK_STYLE`, `SYSTEM`, see `run_all.sh`). With the
  wrong ones Goedel-Code-Prover went round in circles.
- If every attempt fails with the same message, suspect the test before the model.
- An answer that repeats itself without end is stopped and counts as failed.
- One attempt says little: models answer differently each time.
- An upload to Ollama may lack the chat format of its model. `writers/ollama.py` notices an empty one and uses that of Qwen.
- Memory: an 8B model needs about 11 GB on the graphics card in the 8-bit version with a context of 20,000 tokens, 12 GB with the 30,000 used now.

## Limits of these numbers
One well-known example, tasks cut into pieces by us, and the earlier claims given as known. The Claude models had no tools;
with Lean at hand they could correct themselves. Success on other methods may be much lower.
