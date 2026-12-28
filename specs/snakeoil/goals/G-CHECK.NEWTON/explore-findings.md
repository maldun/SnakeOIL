# Explore findings: G-CHECK.NEWTON

2026-12-23, written by the agent. Section 4 has the decisions of maldun.
Experiment: `prototype/newton/` (throwaway, Lean 4.36 without Mathlib, z3 5.4.1).

## Summary
- **It works.** The square root by Newton's method stands in one class; its four claims are proved, two of them about the
  procedure. Changed models and bad proofs were refused.
- **Form (decided 2026-12-24):** a dedicated iteration, idea of maldun. It is a member with a name
  (`self.guesses`), used with `for` or with `iter` and `next`. Sections 6 and 8. It replaces forms A and B of section 1.
- **Prover:** Lean 4.15 with Mathlib (decided 2026-12-24, section 12), Rocq second, both behind one interface. z3 checks the assumptions (decided). Section 7.
- **SysML:** the iteration has a SysML form, written by hand. It calculates the same as the Python model (section 11).
- **Not done:** the translator reads none of this.

**Decided by maldun on 2026-12-24**
| # | Question | Answer |
|---|---|---|
| 1 | Is the form with a member `guesses` right? | yes |
| 2 | Which prover first? | Lean 4.15 with its Mathlib (section 12); Rocq is the second |
| 3 | What is the output called in SysML, where `result` is taken? | the author gives it a name (section 11) |
| 4 | Who tests the four claims with open models? | MIACode |

**Gate of Explore:** `tls-addendum-model-checking.md`, approved and merged on 2026-12-24. **Open:** the prototype, `prototype/rounds/08/run.md`.

## 1. How a proof reaches the procedure
| Form | How | Extra proof | Needs EFFECT |
|---|---|---|---|
| A. The procedure walks through the sequence | `for x in islice(self.guesses(), self.max_steps + 1): if self.good_enough(x): break`, then `else: return None` | none for the link: both use the same `guesses` | no: nothing is changed, so it can be a calculation in SysML |
| B. The procedure has a loop of its own | `while ...: x = ...; steps += 1` | one more for each loop, that it equals the sequence (about 15 lines here) | yes |

Both were proved, and the pilot accepts a hand-written SysML form of each. maldun chose neither; see section 6.
The proof still ends at the model. That a program built from it does the same is a matter of tests.

## 2. What was tried
| Outcome | Result |
|---|---|
| OC-1 one place | Inputs are fields marked `Input`, the result is what `result` returns. `mypy --strict` and pyright accept it with a stand-in library. SysML only by hand |
| OC-2 proved | Four claims: `stays_above`, `converges`, and two about the procedure: `result_is_good` (a result has the wanted accuracy) and `arrives` (enough steps give a result) |
| OC-3 refused | 9 changes of the model and 11 bad proofs, all refused |
| OC-4 assumptions | With `a > 0` and `a < 0` **all four claims count as proved**. z3 notices it; for the real assumptions it gives an example that meets them |
| OC-5 floats | See section 3 |
| OC-6 not reached | `for ... else` returns `None`, and the type forces the reader to deal with it. The generator refuses a guess in its place |

A proof has to pass all of these, because each one alone let something through:
1. The claim is written by the tool, never by the proof file.
2. The proof is compiled in a box without network and home folder; the claims are read-only there.
3. The compiled proof is replayed in the kernel (`leanchecker`). Without it a proof made with the kernel check
   switched off was called proved.
4. The claim is the generated one, and nothing beyond Lean's three usual axioms is taken for granted.
5. The assumptions can be met (z3).

## 3. Floats
| Number | What fails |
|---|---|
| 2 and 3 | `stays_above` at step 5: rounding puts the guess just below the root |
| 3 | also `result_is_good`, for the same reason |
| 20 000 000 000 | `converges` at step 44: the error stops shrinking |
| 20 000 000 000, accuracy 1e-17 | `arrives`: no result although the steps should be enough |

- **The accuracy test must look at both sides.** `x*x - a <= tol*a` is enough for exact numbers. With floats the
  difference can become negative, and for 2 and 3 a result was returned for an accuracy of 1e-17 that it does not have
  (OC-6). `abs`, or two comparisons, avoids it. The sketch still has the one-sided test.
- Because the accuracy is relative, 20 000 000 000 now gets a result at 1e-9.

## 4. Decisions (maldun, in the question dialog, 2026-12-23)
| # | Question | Answer |
|---|---|---|
| 1 | Form A or B for the procedure? | **Neither** (maldun): A looks unusual, B repeats the formula. Idea of maldun: a dedicated iterator, used with `for` or with `iter` and `next`. Tried, section 6 |
| 2 | Which prover? | z3 checks the assumptions. The proofs go through an **interface to a prover**, not tied to one. Which prover comes first depends on a spike between Lean 4 and Rocq |
| 3 | Names | `VerifiedSystem`, `Input`, `@theorem` |
| 4 | May a claim be only stated? | Not in this goal: every claim needs a proof |

What follows from them (proposals of the agent):
- **Interface to a prover.** In: the definitions and claims in a neutral form, and the proof file. Out, for each claim:
  proved or not, the reason, what was taken for granted, exact or rounded numbers. Points 1 to 4 of section 2 become
  demands on every prover behind it, and `attack.py` the start of a common test.
- **Spike.** The same four claims and the same attacks in Rocq. Compare: length of the proofs, how the statements read,
  how points 3 and 4 are done there, what each offers for rounding. Done, section 7.
- **Scope of the goal.** Changed at maldun's request: FR-28 is in only partly, FR-21 is out.

On the prover: z3 answered the three step questions put to it (`stays_above`, `converges`, the core of `arrives`) at once and
without a hand-written proof, and gave a counterexample for the wrong `5**n`. But the step from "one step" to "all steps" was made by hand,
and nothing checks its answer a second time, which FR-28 asks for. It could help to find proofs.

## 5. Limits
- The generator knows this one class. That it reads Python correctly is trusted, not proved.
- `max_steps` becomes a natural number. That is only right because `max_steps >= 0` is assumed; a real tool has to check it.
- `float` becomes an exact fraction. The accuracy is about `root * root`; the root itself would need real numbers (Mathlib).
- The pilot accepts the SysML forms; whether they mean the same has to be read by a person. An input named `start`
  gives a warning there (a name of every action), so it is `first_guess` now.
- The box needs `bwrap`, so Linux. The rules of G-OVERLAY.RULES were not reused.

## 6. A dedicated iteration (idea of maldun, 2026-12-23; experiment `prototype/iteration/`)
The iteration is a member with a name. It says how it begins, what one step is and after how many steps it ends:

```python
@property
def guesses(self) -> so.Iteration[float]:
    return so.Iteration(first=self.first_guess, step=self.next_guess, max_steps=self.max_steps)
```

The library supplies `__iter__` and `__next__` and starts anew with each loop. The author changes no variable, so EFFECT
is not needed. The first version made the class itself the iteration (`for x in self`); maldun found that cryptic.

```python
for x in self.guesses:                guesses = iter(self.guesses)
    if self.good_enough(x):           x = next(guesses, None)
        return x                      while x is not None and not self.good_enough(x):
return None                               x = next(guesses, None)
                                      return x
```

| Question | Result |
|---|---|
| Do both loops do the same? | Proved **once for every iteration** (`while_is_for`), in Lean and in Rocq. The author of a method proves nothing for it; one proof file serves both loops |
| Type checkers | `mypy --strict`, pyright and ruff accept both |
| As Python | The claims run as they stand, because the iteration ends. Both loops agree in 414 runs |
| Typical mistakes | `next` forgotten in the loop, `next(guesses)` without `None`, a guess returned at the end: refused |
| `max_steps + 1` | Gone from the model; the library counts the first guess |
| Accuracy test | Now looks at both sides; for 2 and 3 the wrong result at 1e-17 of section 3 is gone |

- A claim now holds for `n <= max_steps`. Since `max_steps` is an input without an upper bound, that is still every number of steps.
- The library in Python and its meaning for the prover are written separately. That they agree is trusted (and tested by the runs).
- A class may have several iterations, each with its name (not tried with more than one).
- Limits: only these two loop forms are read. The SysML form is in section 11.
- Why not write `__next__` by hand: it has to change a variable of the object, so it needs EFFECT, and two loops over one object disturb each other.
- A generator also works with `next`, but it hides beginning and step in a loop that the tool has to recognize.

## 7. Lean 4 against Rocq (spike, same claims, same faults)
`check.py` is a first form of the interface: model and proof go in, "proved" or the reason comes out for each claim.
Both provers: both controls accepted, all 17 faults refused.

| | Lean 4.36, without Mathlib | Rocq 9.3.1, standard library |
|---|---|---|
| Proof of the four claims | 83 lines, 649 words | 54 lines, 477 words |
| Library `Iteration` | 77 lines (`next` as a function of its own) | about 55 lines (`next` written into the loop) |
| One check, all steps | 3.6 s | 6.3 s |
| Numbers | Exact fractions; real numbers need Mathlib | Real numbers included |
| About the root itself | Not possible without Mathlib | Proved in addition: the result lies between the root and `(1 + tol)` times the root |
| Taken for granted | Lean's three usual axioms | Three usual axioms of the real numbers |
| Kernel check switched off | Not visible in the axioms; only the second check finds it | Named by `Print Assumptions` |
| Rounding | FloatSpec, a port of Flocq, in development; not tried | Flocq is installed, Gappa is available; not tried |

The proofs were written by the agent, the Rocq one after the Lean one, so the effort is not measured fairly.
**Which one suits language models, weaker ones above all?** (question of maldun; web search of 2026-12-23, nothing tried here)
- Lean has small open models trained for proofs: Goedel-Prover-V2-8B solves about 83 to 85 % of miniF2F in 32 attempts
  (figures of its makers, https://arxiv.org/pdf/2508.03613). No such model was found for Rocq.
- Six general open models on 100 Rocq theorems: 21 successes in all, on 15 theorems
  (https://www.roboticscenter.ai/research/papers/can-open-weight-llms-produce-kernel-verified-coq-proofs-a-pilot-study-2608).
- Public code is about equal in size, one estimate says 300 million tokens each. The lead of Lean is the trained models.
- Rounding: https://reservoir.lean-lang.org/@Beneficial-AI-Foundation/FloatSpec
- No comparison of both provers on the same problems with the same small model was found. Contest problems are not our claims.
- Price of Mathlib: 4 to 5 GB by reports in the forum, and its version ties the version of Lean.

- A trial is possible here: Ollama runs in a container, the graphics card has 16 GB. In the Ollama library, as uploads of users
  and not of the makers: `alessandrorumampuk/Goedel-Prover-V2:8b` (8.7 GB), `codecraftersllc/goedel-code-prover` (5.0 or 8.7 GB,
  by its name meant for code), `BoltonBailey/Kimina-Prover-Distill-8B` (16 GB, too large for the card). Tested since then, with
  Mathlib v4.36.0: section 10.

**Proposal of the agent, changed: Lean first, with Mathlib**; Rocq second behind the same interface. Decision of maldun: open.

## 8. The example in the new form
From `prototype/iteration/newton_for.pyoil`:

```python
import snakeoil as so


class NewtonRoot(so.VerifiedSystem):
    """Square root of `a` by Newton's method."""

    a: so.Input[float]
    first_guess: so.Input[float]
    tol: so.Input[float]
    max_steps: so.Input[int]

    def assumptions(self) -> bool:
        return (
            self.a > 0
            and self.tol > 0
            and self.max_steps >= 0
            and self.first_guess > 0
            and self.first_guess * self.first_guess >= self.a
        )

    def next_guess(self, x: float) -> float:
        return (x + self.a / x) / 2

    @property
    def guesses(self) -> so.Iteration[float]:
        return so.Iteration(first=self.first_guess, step=self.next_guess, max_steps=self.max_steps)

    def good_enough(self, x: float) -> bool:
        return -self.tol * self.a <= x * x - self.a <= self.tol * self.a

    def result(self) -> float | None:
        for x in self.guesses:
            if self.good_enough(x):
                return x
        return None

    @so.theorem
    def stays_above(self) -> bool:
        for x in self.guesses:
            assert x > 0
            assert x * x >= self.a
        return True

    @so.theorem
    def converges(self) -> bool:
        for n, x in enumerate(self.guesses):
            assert (x * x - self.a) * 4**n <= self.first_guess * self.first_guess - self.a
        return True

    @so.theorem
    def result_is_good(self) -> bool:
        root = self.result()
        if root is not None:
            assert root > 0
            assert self.a <= root * root
            assert root * root <= self.a * (1 + self.tol)
        return True

    @so.theorem
    def arrives(self) -> bool:
        if self.first_guess * self.first_guess - self.a <= self.tol * self.a * 4**self.max_steps:
            assert self.result() is not None
        return True
```

The explicit form changes only `result` (`newton_while.pyoil`); claims and proof file stay the same:

```python
    def result(self) -> float | None:
        guesses = iter(self.guesses)
        x = next(guesses, None)
        while x is not None and not self.good_enough(x):
            x = next(guesses, None)
        return x
```

Used from ordinary Python:

```python
root = NewtonRoot(a=2.0, first_guess=2.0, tol=1e-9, max_steps=50)
root.result()        # 1.4142135623746899

guesses = iter(root.guesses)
next(guesses)        # 2.0
next(guesses)        # 1.5
```

## 9. Who writes the proof (maldun, 2026-12-23)
Decided: **SnakeOIL is independent of tools and offers only interfaces.** So nothing in it needs Claude Code, Ollama or one prover.

| Interface | In | Out | Tried with |
|---|---|---|---|
| Prover (`iteration/check.py`) | model, proof file | for each claim: proved, or the reason | Lean, Rocq |
| Writer of proofs (`prover-model/trial.py`) | the task as text | an answer as text, from any command | Ollama, Claude Code |

The writer is never trusted: only its proof is taken from the answer, and the prover interface decides.

Wanted by maldun: a `SKILL.md` that helps a model find its way from the `.pyoil` file. Draft: `prototype/prover-model/SKILL.md`.
It names no tool of a vendor. Where it is delivered with SnakeOIL is open.

## 10. Which model can write the proofs (trial of 2026-12-23 and 24, stopped by maldun before the end)
Six tasks (two about one step, the four claims), up to three rounds with the reason of the refusal. The control passed.

| Writer | Attempts | First answer proved | In the end |
|---|---|---|---|
| Claude Sonnet 5.6 | 24 | 24 | 24 |
| Claude Haiku 5.5 | 24 | 21 | 24 |
| Goedel-Prover-V2-8B, open, Lean 4.36 | 3 | 0 | 0 |
| OProver-8B, open, Lean 4.36, the two tasks about one step and `stays_above` | 9 | 4 | 7 |
| The same with hints about renamed lemmas, only the two tasks | 8 | 4 | 6 |
| OProver-8B, open, Lean 4.15, only the two tasks about one step | 8 | 7 | 8 |
| Kimina-Prover-Distill-8B, open, Lean 4.15, the same two tasks | 8 | 7 | 8 |
| Goedel-Prover-V2-8B, open, Lean 4.15, the same two tasks | 8 | 7 | 8 |
| Goedel-Code-Prover-8B, open, Lean 4.15, the same two tasks | 8 | 0 | 0 |

- **The version of Lean decides for open models.** They learnt an older one. The same three first answers of Goedel: all refused
  with Lean 4.36, all proved with Lean 4.15. About 23,500 of 189,600 lemmas of that time are gone, and tactics work differently.
- `prover-model/renamed.json` names the successor of about 10,200 of them, collected from Mathlib's own notes. As a hint in
  the feedback it did not help OProver (2026-12-24, few attempts): 6 of 8 with, 7 of 8 without. It repeats the hint and still writes the old name.
- Long claims are the limit of OProver so far: it does not use the lemmas it is given, and goes round in circles.
- Early runs had faults of the test (feedback lost, answers cut off, a sentence added by an upload, a missing
  system message, proofs cut out of the answer wrongly). The answers concerned were
  removed and asked again.
- Wish of maldun: the public version comes with an open demo that people can try locally. Checking finished proofs needs no
  model, and for this example no Mathlib. Finding proofs with an open model would be the second part.
- Recommendations for users, draft: `prototype/prover-model/RECOMMENDATIONS.md`.

## 11. SysML from the iteration (2026-12-24, `prototype/iteration/sysml/`)
Written by hand. `compare.py` runs it in the pilot 2026-09.1 against the Python model: 18 inputs, each guess, the result and the
four claims. **108 of 108 values are the same**, also the 4 claims that are false because of rounding.

| In the class | In SysML |
|---|---|
| `Input` field | `in attribute` of the part |
| `assumptions` | `constraint`, named in each claim with `assume` |
| `next_guess`, `good_enough` | `calc` in the part |
| `guesses` (`so.Iteration`) | a list: `attribute guesses : Real[1..*] ordered nonunique` |
| `for x in self.guesses: if ...: return x`, then `return None` | `guesses->selectOne {...}`, type `Real[0..1]` |
| `@theorem` with `for x in self.guesses: assert ...` | `requirement` with `guesses->forAll {...}` |

Both loops of section 6 would give the same SysML. No state changes, so EFFECT is not needed.

**What the translator has to know**
- **The pilot calls every requirement true**, also `a > 100` for `a = 2`. Only the constraint inside is calculated, and it needs a
  name for that (`require constraint claim {...}`). A green requirement in the pilot means nothing.
- **`result` is taken.** Inside a constraint it means the constraint's own result, without any message. The claim was then false for
  good results. So the output cannot be called `result` in SysML; here it is `root`. Same kind of trap as REQ-SWR-067.
- `first` is a reserved word. The parameter `first=` of `so.Iteration` never reaches SysML in this form; a field with that name would.
- A calculation that calls itself has to stand outside the part and gets the inputs as parameters. Inside the part the pilot does not
  come to an end. That costs two extra definitions, `NewtonRoot_next_guess` and `NewtonRoot_guess`.
- One general `Iterate` in a library, with the step as a parameter, would be shorter. The pilot accepts it but then
  returns only the first guess, without a message. Not usable with this pilot.

**Limits:** `Real` is exact by its meaning, the pilot calculates with floats. That a claim is proved, and by which prover, does not stand in
the SysML yet (OC-2 asks for the report, not for the model). The checks went up to 6 steps, one result by hand with 45.

**Decided by maldun (2026-12-24):** the author gives the output a name. Open for Plan: how the author marks which method is the output
(today it is known by the name `result`), and the message when a name is taken in SysML.

## 12. Version of Lean and who manages it (maldun, 2026-12-24)
- **Lean 4.15 with its Mathlib** for the proof of concept, because open models learnt it. No 4.36 until there is a reason.
- **The versions are managed by MIACode**, not by SnakeOIL: its workflows can note which model depends on which version of a prover.
  SnakeOIL stays with its interface: model and proof in, for each claim "proved" or the reason out.

Proposal of the agent for the border between the two (not decided): the answer of the interface also names prover, version and libraries
it was checked with. SnakeOIL reports that and compares it, but does not choose a version. A proof is valid for the version it was checked with.

**The 17 faults against Lean 4.15** (`prototype/prover-model/attack415.py`, 74 s): both controls accepted, all 17 refused. Also the proof made with
the kernel check switched off: 4.15 has no `leanchecker`, our judge replays the proof in the kernel itself and finds it.
First the control with `while` failed: the proof for 4.15 covered only `for`. It now covers both.
