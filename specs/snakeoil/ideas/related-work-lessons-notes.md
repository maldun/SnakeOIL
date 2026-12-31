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

## Border between the language and skills (maldun, 2026-12-31)
Guarantees are not directly part of the language, because what to guarantee depends on the user. They belong to skills, in
another repository; the core is independent of them. Said about co-simulation. The agent's reading for this note: the core lets
the author *state* a requirement and carries it into the result; *which* guarantees are needed and *how* they are checked is a
matter of skills. So ideas 4, K2, K4 and K5 and most of the "candidates for layers" below are input for skills first, and for the
language only where a form is missing to state something.

Made precise by maldun on the same day:
- **A theorem is part of the language.** The language is there to specify things, and a theorem specifies *what* to prove.
- **Simple basic examples are fine within the language, as examples,** like the one with Newton's method.

Still open, for the Plan of G-CHECK.NEWTON: whether the verifier for claims (the part that runs the prover, see its `goal.md`)
is in the core, comes with the example, or belongs to a skill.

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

## KeYmaera X: control and physics in one model
2026-12-31, from a question of maldun. **From general knowledge of the agent**, only the homepage was looked at ([44] in
`docs/related-work.md`): check the details before planning with them. In the order of value the agent sees.

| # | Idea | Goal it could belong to |
|---|---|---|
| K1 | **Left open on purpose:** a value may be anything within limits; what is proved holds for every choice within them | G-BEHAVIOR ("marked as open"), G-CHECK |
| K2 | **Control and physics take turns, with a maximum time T** between two decisions; the proof shows which T is safe | none yet; co-simulation (`docs/roadmap.md`, "Later") |
| K3 | **Continuous behavior inside a state:** differential equations, and a condition that holds while the system stays there | none yet |
| K4 | **Proof without solving:** an invariant (such as "the energy never grows") is shown from the equation itself | G-CHECK, a goal for numerics |
| K5 | **Monitors from the proof** (ModelPlex): a check derived from the model notices when the real system leaves it | G-BEHAVIOR.RUNS, G-SNAKE |

- K1: the agent that builds the program chooses within the limits, and the proof stays valid. Compare the tolerances as
  inequalities in `user-interface-notes.md`.
- K2: the step between two exchanges of a co-simulation plays a similar role to T. A possible start for stating what a
  coupling must guarantee.
- K3: invented syntax, not tried and not checked with mypy:
  ```python
  class Heating(State):
      def flow(self, r: Room) -> None:
          der(r.temp) == r.power - r.loss * (r.temp - r.outside)

      def stays_while(self, r: Room) -> bool:
          return r.temp <= 22.0
  ```
  Look first at the folder "State Space Representation" of the OMG examples (`research.md`): SysML v2 may have a counterpart.
- K4: the same invariant can be a test for the numerical solution. The proof is about the exact solution; a numerical
  method may break the invariant, and this is what the test would show.

**What it does not solve:** it calculates with exact real numbers, so discretization and rounding stay open; ordinary
differential equations only, no partial ones; larger proofs need work by hand and can get very slow.

**View of the agent:** learn from the concepts, do not rebuild the prover. K1 and K2 need the least (ranges instead of fixed
values, a maximum step as a requirement). An export of small models to KeYmaera X could be tried like z3 and Lean before.

## Not to copy (view of the agent)
In Allium the language model writes the specification and people review it. SnakeOIL is meant to be written by the person,
because writing it helps to think (motivation in `README.md`).
