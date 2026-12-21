# Manual tests of G-MVP (checks only a person can do)

Prepared 2026-12-13 by the agent at `8809095`. Run all commands from the repository root with
`export PYTHONPATH=src`. The files are in `third_party/manual-tests/` (not committed, the OMG
files are EPL-2.0). Write your findings below each test; the boxes are yours.

## M-A  SysML review of the OMG ports (OC-1, TR-A22-001, blocker B-2)
Who: a person who reads SysML.

Each folder `third_party/manual-tests/review/<n>-<name>/` holds `1-original.sysml` (OMG),
`2-port-*.pyoil` (our Python form) and `3-translated.sysml` (the output; the pilot accepted all
nine). Compare 1 with 3, in Emacs with `M-x ediff-files`.

**Aid: a check program per example.** `python3 third_party/manual-tests/review/<n>-<name>/check.py`
translates the port afresh, lets the pilot resolve original and translation, and passes only
if the models differ in exactly the elements the program lists, each with its reason (order
and layout do not count; the order of connection ends, flow ends and parameters does). It also
plants one change and fails if that goes unnoticed. Needs `third_party/` and the image
`snakeoil-dev`; an agent's local aid, not committed and not verified. All nine pass.

| n | Differences found | Deviation |
|---|---|---|
| 1 | `illuminateRegion` is a definition plus a usage; the port file's header as `doc` (`IlluminateRegion` was mapped to the original spelling); `context` is a part usage as in the original since A-29 | D-7 |
| 2, 3, 5, 6, 7, 9 | none | – |
| 4 | the documentation `Document1` has no name | D-15 |
| 8 | the two anonymous redefinitions are named `cyl` and typed `: Cylinder` | D-11 |

It shows that the structure is the same apart from these rows, not that the deviations are
acceptable. It does not replace your review.

Question per example: **is it the same structure, and is every difference on the list in
`docs/deviations.md`?** Order, formatting and comments alone are no finding (D-16).

| n | Example | Same? | Differences not on the list |
|---|---|---|---|
| 1 | Flashlight (actions and states of the flashlight) | |with accepted deviations |
| 2 | Package Example |X | |
| 3 | Comment Example |X | |
| 4 | Documentation Example |X| |
| 5 | Part Definition Example  |X| |
| 6 | Generalization Example |X| |
| 7 | Subsetting Example |X |  |
| 8 | Redefinition Example |X| |
| 9 | RequirementDerivationExample |X| |

Deviations still marked as proposals, to confirm or reject: D-4, D-5, D-7 to D-9, D-13 to D-16.

- [X] The ports and translations express the same structure as the OMG files.

## Behaviour (aid, no own test)
The pilot does not execute actions or state machines. Flows, performs and connection order of
the Flashlight are part of the model comparison of M-A. For the Snake model the guards of the
Python model and of the translated SysML agree on all 32 cases (both transitions, every
combination of inputs; a planted `or` to `and` gave 8 differences):

    .venv/bin/python -m snakeoil translate examples/snake.pyoil -o /tmp/snake.sysml
    PYTHONPATH=src .venv/bin/python third_party/manual-tests/semantic/snake_behaviour.py /tmp/snake.sysml

It evaluates the SysML conditions with Python's operator rules. Entry and exit actions have no
behaviour to compare: their bodies are not translated (written as `// ...`).

## M-B  Ordinary editor and style check (OC-2)
1. Open `examples/snake.pyoil` in your editor. It should highlight like Python. Editors do not
   know the ending `.pyoil`, so tell it once:
   - Emacs: `(add-to-list 'auto-mode-alist '("\\.pyoil\\'" . python-mode))`
   - VS Code: `"files.associations": {"*.pyoil": "python"}`
2. Run the checks:

        .venv/bin/ruff check --extension pyoil:python examples/*.pyoil
        MYPYPATH=src .venv/bin/mypy --strict examples/snake.pyoil

3. Make a deliberate mistake (misspell `Part`, or give an attribute a wrong type) and see that
   the checker or your editor marks it.

Both commands passed on 2026-12-13.

Emacs shortcut for steps 1 and 2: `M-x load-file` on `tools/emacs/snakeoil-mode.el`, open the
model, then `C-c C-v` runs both checks (`M-g n` jumps to a finding). The mode is derived from
`python-mode` and adds only the file ending and the check command. It does not show how an
editor without it treats `.pyoil` files.

- [X] Highlighting and checks behave like Python, and what differs is documented.

## M-C  Trust in the pilot verdict (VAL-001)
    .venv/bin/python -m snakeoil.refcheck check third_party/manual-tests/own-files/*.sysml

Expected: `good.sysml` ACCEPTED; `faulty.sysml` REJECTED, line 3, unknown type `NoSuchType`.
Then check two SysML files of your own. VAL-001 also asks to compare with the pilot's own GUI
(the Jupyter kernel of the OMG release). That GUI is **not set up here**; without it this test
is only half done.

- [X] The verdicts are right and I trust them. We did several tests with the OMG samples to confirm the trust.

## M-D  Same output on a second machine (OC-6)
Copy the repository and `third_party/manual-tests/two-machines/expected.sha256` to the other
machine, then:

    mkdir -p /tmp/om && for f in examples/*.pyoil; do
      python -m snakeoil translate "$f" -o "/tmp/om/$(basename "$f" .pyoil).sysml"; done
    (cd /tmp/om && sha256sum -c -) < third_party/manual-tests/two-machines/expected.sha256

Every line must say `OK` (13 files). Translating needs Python 3.12 only, no network.

- [X] A second machine (inside a container) gave identical files. 

Run 2026-12-22 (agent, for maldun): all 14 examples of `examples/` give byte-identical files in the
image `snakeoil-dev` (Ubuntu 24.04, Python 3.12.3, no network, a clean `git archive` of `HEAD`
`c20d9b0`, mounted read-only) and on the host (Fedora, system Python 3.15.2). This is a second
environment, not a second machine: same kernel and CPU. **Decided by maldun, 2026-12-22: the test
on a real second machine is deferred to the goal G-CONCEPT.DIST** (where the artifact is installed
on a machine without the repository, OC-2). Before it: write the 14 current hashes into
`third_party/manual-tests/two-machines/expected.sha256` (it still lists the 13 files of before A-57)
and change "13 files" above to 14.

## M-E  Your own models (VAL-003, VAL-004; descriptive, no pass or fail)
Write a small model of something you know and translate it. Note every warning about a reserved
name, every rejection by the pilot, every construct you missed, and every message you did not
understand.

**Deferred by maldun, 2026-12-22, to the goal G-CONCEPT.OWN** (`goals/G-CONCEPT.OWN/goal.md`): maldun writes the model from scratch there; this table stays empty.

| Model | What happened |
|---|---|
| | |
