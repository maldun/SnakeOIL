# Notes: goal G-SNAKE, the game as a reason to extend the language

Explore note, 2026-12-16, written by the agent from the discussion with maldun. No
requirements interview yet; nothing here is decided. Source of the gaps:
`../prototype/snake/DECISIONS.md`.

## What maldun wants
- The Snake example and the language extensions belong to this goal.
- It is an opportunity to think about how the language should grow.

## Candidate extensions
The SysML column was checked with the pinned pilot (accepted). The Python column is a
sketch to discuss, not a design.

| Need of the game | SysML form | Possible Python form | Open question |
|---|---|---|---|
| a key is pressed | `transition first a accept k : Key if k.name == "space" then b;` | `@transition(A, B, on=KeyPressed)` with the event as a parameter of the guard | are events their own classes? who sends them? |
| time passes | `accept after 0.15 [s]` | `after=seconds(0.15)` | a unit is needed: how do units look in the language? |
| "length grows by one" | `assign g.length := g.length + 1;`, in an action or as `do` of a transition | assignment statements in an action or transition method | how much Python may a body hold? order of several statements |
| something runs while in a state | `do action tick;` | `@do` method, or naming an action usage | relation of state and action definitions |
| the body as a list of cells | `attribute body : Cell[0..*] ordered;` | `Many[Cell]` for attribute classes, ordered by default? | which operations: first, last, contains |
| computed values (middle of the board) | `calc def` | a plain function with annotations | expressions only, or statements too? |
| condition on a value inside a value (`head.x`) | feature path | allowed in constraints | only a limit of today's reader |

## Central question of Explore: does the model become a program?
maldun (2026-12-16): Explore has to find out whether there is a good answer. Named ways:
explanations, an extension that lets pseudo code describe behavior, or something completely
different.

| Way | Idea | For | Against (to test in Explore) |
|---|---|---|---|
| Explanations (prose) | behavior stays in docstrings and requirement text | nothing new to build; reads well | not checkable; two agents may read it differently |
| Pseudo code | a method body describes the steps, loosely or in a small subset | exact order and effects, familiar to programmers | loose text is prose again; a strict subset is a programming language |
| Properties instead of steps (agent's proposal) | state what must hold before and after a step, and always; leave the how to the implementer; check or prove it | the model stays a specification; the same statements test every implementation | writing complete properties is hard; "the head moves one cell" is easy, "all other cells stay" is often forgotten |
| Something else | examples as part of the model (given, when, then), state tables, or a mix | examples are unambiguous and testable | cover only the cases written |

How to decide: take three rules of the game of different kinds (movement, food placement,
steering), write each in every way, give each version to a fresh agent, and compare what the
implementations do under the same tests. Judge also how long each is and how readily maldun
reads it.

## Beyond single forms
- **The line.** Whatever the way: what must two implementations agree on, and what is theirs
  to choose.
- **Input, chance and screen** are the environment of the game. Keys, random food and the
  display could be ports of the game, which would also let a test control the food.
- **Checking behaviour.** The acceptance scenarios need an interface that every
  implementation offers (send a key, let one interval pass, read the board). Is that part of
  the model?
- **Meaning.** An effect that is written must be checked for more than form: the model
  comparison of A-31 compares models, it does not run them. TLA+ (see
  `formal-checks-goal-notes.md`) could; the `grow` fault would have shown there.

## Suggested next steps (Explore)
1. Requirements interview: which of the needs above must be formal, and which may stay prose.
2. The comparison of the ways above, on three rules.
3. Write the game by hand in SysML in the way chosen and have maldun read it: the language
   should follow from the SysML wanted.
4. Only then the Python forms, with strict mypy and ruff tried on each sketch.
