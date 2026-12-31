# Notes: what SnakeOIL can learn from related work

2026-12-31, written by the agent after the search for `docs/related-work.md`; maldun asked for the note. **Ideas only:** no
requirements, no decisions, and no goal has taken them up. The order is the agent's proposal. The sources were read as
documentation or abstracts, no tool was tried; look at the source again before planning with it. Numbers in brackets
are the sources in `docs/related-work.md`.

| # | Idea | Seen in | Goal it could belong to |
|---|---|---|---|
| 1 | A check answers proved, broken or **undecided with a reason**; a recorded proof goes stale when what it relied on changes | Sysprose [5] | G-CHECK (OC-4), G-CHECK.NEWTON (OC-3) |
| 2 | A contradiction names the **smallest set of rules** that conflict | Sysprose [5], OpenSysML [6] | G-CHECK (OC-1) |
| 3 | **Tests generated from the model** for the program that an agent builds | Allium [12], FizzBee [14], Quint [13] | G-BEHAVIOR.REPLAY, used by G-BEHAVIOR.RUNS and G-SNAKE |
| 4 | The **order of convergence is tested on two grids** | Guo et al. [21] | G-CHECK.NEWTON or a goal of its own for numerics |
| 5 | **Guidance for the agent** is marked, apart from binding rules and explanation | Sysprose [5] (`#prompt`, `#prose`) | none yet; the language itself (FR-4) |
| 6 | **Gaps are found**, not only contradictions: inputs for which no rule says what happens | Kiro [15] | G-CHECK, later G-BEHAVIOR.EVENT |
| 7 | The experiment "model or prompt" also **compares formats** | Canedo [4] | G-BEHAVIOR.SELF |

## Remarks
1. NEWTON already refuses a proof made for an earlier version of the formula (OC-3). New here: "undecided" as an answer
   of its own, and staleness by the part of the model that the proof read, so that an unrelated change keeps the proof.
2. OC-1 of G-CHECK speaks of two rules. Three rules can conflict although each pair fits together. An SMT solver such as z3
   can give an unsat core as a start; it is not always the smallest set.
3. An example run (REPLAY) states what goes in and what is expected, so it could be written as a test for any language. This
   would be evidence for the row "Build" of the vision in `README.md`.
4. A step between "only stated" and "proved in Lean": run the method on a coarse and a fine grid and compare the order
   with the claimed one. In the paper the check rejected no correct solver and accepted 0.5 % of the faulty ones, for one
   kind of problem. Newton's method has no grid; there the counterpart is the error from step to step.
5. Today a docstring is both explanation and hint for the agent. Open: whether this needs a form of its own, and what it
   becomes in SysML.
6. Example: an event in a state for which the model has no transition. The alarm clock states such cases by hand
   (`already_running`, `nothing_to_close`).
7. In the study the format hardly mattered for strong models and clearly for weaker ones; formats close to code helped most.
   This supports the hope for smaller models in the motivation, but it did not test SnakeOIL. A third way (the same
   content as structured prose) would show whether SnakeOIL or structure alone makes the difference.

## Candidates for layers of the language
Taken over on 2026-12-31 from `docs/positioning.md` (branch `goal/connect.link`), which is now part of `docs/related-work.md`:
- **Assurance cases** (Resolute [39]): a form in which the evidence of a requirement argues its claim.
- **Convergence checks with manufactured solutions:** a kind of check with an expected order and a tolerance, traced to a
  numerical requirement (compare idea 4).
- **Refinement in the style of Event-B:** a model is refined towards code, with a proof obligation per step.
- **Bounds on rounding errors** for the formulas of a model (Daisy [48], FPTaylor [22]): an analysis of `Expression` and of
  the bodies of constraints.

Open question from the same note, for an Explore: does "independent of the programming language" mean that SnakeOIL generates
implementations, or only that agents use it as their specification? The README of 2026-12-31 describes the second.

## Not to copy (view of the agent)
In Allium the language model writes the specification and people review it. SnakeOIL is meant to be written by the person,
because writing it helps to think (motivation in `README.md`).
