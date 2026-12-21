# A-55 step 1: where the writer erases a difference (probe result, 2026-12-21)

Throwaway probe, read-only: nothing in `src/`, `tests/` or the protected files changed. Run from
the repository root with `PYTHONPATH=src .venv/bin/python specs/snakeoil/staging/a55/probe/probe.py`
(100 hand-written pairs) and `.../sweep.py examples/*.pyoil` (mutation sweep). The probe uses the
reader and writer in process, as `translate.py` does; the files are not part of the product and are
not checked by the stages.

## Method
1. **Pairs.** For each construct a pair of sources, labelled by me as "same model, other spelling"
   or "different model". Verdict: same SysML text for a different model is a LOSS; same text for a
   spelling is a row of the spelling table.
2. **Mutation sweep.** Each of the 14 examples is changed in one small way (a constant, a comparison,
   `and`/`or`, `In`/`Out`, `+`/`-`, `not`, a decorator, a keyword or argument of a call, a statement
   dropped or swapped; 848 mutants). A mutant that translates to the same text as the unchanged
   example is a place where the writer ignores the change.

## Result
| Kind | Count | Where |
|---|---|---|
| Real loss | 2 kinds | see 1 and 2 |
| Spelling (same model, same text): candidate rows of the spelling table | 29 of the pairs, plus the sweep | see 3 |
| Mutants of the sweep with the same text | 57 of 848 | only imports, `@staticmethod`, order inside a requirement or state (see 3); no change of a constant, comparison, operator, direction, keyword or call argument went unseen |

### 1. Names that differ in Python and meet in SysML (N1 to N3)
`max_safe`, `maxSafe` give `maxSafe`; `a__b` and `aB` give `aB`; `a_b` and `a_B` give `aB`
(`names.camel`, REQ-SWR-007 and REQ-SWR-014). A reverse translator cannot tell which Python name
was written. Inside one scope this is **not** silent: a class with both `max_safe` and `maxSafe`
is an error (`'A.max_safe' and 'A.maxSafe' in part 'A' both become 'maxSafe'`, N11). So no model
is written with a clash; what is lost is only which of the Python spellings was used.
Class names are not camel-cased (N4: `My_Part` and `MyPart` stay different).

*Correction (same day):* my first run of the probe checked for errors before the writer ran, and
reported N11 as "no error". The writer reports collisions, so N11 is an error; the sweep result
did not change.

### 2. `*/` in documentation (D5)
`"a */ b"` is written as `doc /* a * / b */`, the same as the model text `"a * / b"`. The text of a
comment or docstring cannot always be recovered.

### 3. Spellings that give the same text (candidates for the table)
- Numbers: `1.0`/`1.00`, `1e3`/`1000.0`, `1_000`/`1000`, `0x10`/`16`, `1e22`/`1e+22`, `1e-7`/`0.0000001`;
  floats equal after parsing (`1.0`/`1.0000000000000001`). (`1` and `1.0` stay different, as does `5` and `5.0`.)
- Strings: quote style, `r'..'`, `\u00e9` and `é`, escaped quote.
- Multiplicity: `Many[C, Literal[4]]` and `Many[C, Literal[4], Literal[4]]`; a part usage without `Many`
  and `Many[C, Literal[1]]` (both write no `[1]`; the SysML default is `[1]`: same model).
- `@public` and `@abstract` in either order.
- Docstring layout: one line against an indented block; trailing spaces.
- `pass` or `...` in a body; `#` comments; blank lines.
- Imports: an unused import, the order of imports, `import snakeoil` against `from snakeoil import`. The
  reader needs no import of the library names (23 of 104 swaps and 16 of 118 drops of a module
  statement gave the same text).
- `@staticmethod` in front of a state action or transition (10 mutants).
- The order of `subject`, `constraint` and `initial` inside a requirement or a state (8 swaps).
- Constraints: `lambda` and `def`; redundant parentheses; `a < x < b` and `a < x and x < b`;
  `-1.0` and `-(1.0)`; `a and b and c` and `(a and b) and c` (the writer flattens, `and` is associative).
- Parameter name of a constraint (`t` against `x`): the text differs, a harmless non-canonical form.

### 4. Forms the language already rejects (no loss possible)
`10**2`, `2 + 0` as a default; string annotations (`c: 'C'`); a bare `int` annotation; `Literal[04]`;
`Many[.., Literal[-1]]`; extra statements in a requirement.

## What I did not cover
Packages with aliases and visibility, derivations, actions and states beyond what the sweep touches,
and a rename sweep over all names. The probe also does not decide whether the SysML text from other
sources (the OMG ports) can be read back.
