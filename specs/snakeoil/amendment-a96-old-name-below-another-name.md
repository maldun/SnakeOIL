# Amendment A-96: a name declared again below a class that renamed it (approved)

Sign with: M-x requirement-sign

Status: approved. From findings F-1 and F-2 of `verification-report-g-redefine.md`. Goal G-REDEFINE. Kind: tighten.

## Today
```python
class G(Part):
    e: E

class L(G):
    h: F = redefines(G.e)    # replaces e under another name

class N(L):
    e: F                     # declares the old name again
```
`N` gets `part :>> e : F;` with exit code 0, and the pilot rejects it: "Couldn't resolve reference to Feature 'e'". In SysML `h` has taken the place of `e`, so `L` hands down no `e`. In Python `L` still has both.

## Rule
A general type *hands down* a name in SysML if it declares it, or if one of its own general types hands it down and the type itself does not redefine that member under another name.

| Case | Written |
|---|---|
| The general type hands down the name | `:>> e`, as today |
| It does not, because a class in between redefined it under another name | `:>> G::e`, G the class that declares it |
| The same, and G is defined in another file | `:>> cars::G::e`, with the package of that file; no import of G is needed |
| Several general types, neither derives from the other (REQ-SWR-072) | each by this rule, for example `:>> G::e, B::e` |
| `y: F = redefines(L.e)`, where `L` hands down no `e` (A-94) | `part y : F redefines G::e;` |
| Several direct general types lead to different declarations, also if one of them leads to both (F-2) | every one that is needed: `:>> M::x, N::x` |

## Changed requirements
**REQ-SRD-138 – What is replaced** (N-2.1)
- Text, added: "If a general type hands down the name no longer, because a class redefined the member under another name, then the StructureReader shall record the class that declares the member in its place."

**REQ-SWR-072 – Write a redefinition** (N-3.1)
- Text, new: "The StructureWriter shall write a member with one replaced type as `:>> name`, with several as `:>> A::name, B::name`, and with a replaced type that is no direct general type as `:>> G::name`, with the package in front if G is defined in another file."

**REQ-SWR-043 – Redefines** (N-3.1)
- Text, added: "If the class named in the mark hands down the name no longer, then the StructureWriter shall write the name with the class that declares it."

## New scenarios (protected tests, staged after the signature)
- **TC-SWR-092:** the model above gives `part :>> G::e : F;`; the same in two files gives `part :>> cars::G::e : F;`.
- **TC-STR-051:** the pilot accepts both, and the form with `redefines`, without an error or a warning.

## Existing tests
None changes. In a copy of `65e5353` the translator was made to stop at a name declared again below a class that renamed it: unit, acceptance and integration tests (2242, without the pilot) all pass, and no example or idea file meets it. `:>> e` stays the normal form, so TC-STR-048 to 050, TC-SWR-091 and `corpus_redefinition` keep their texts.

## Tried with the pilot (2026-12-28, texts written by hand)
- Accepted: `part :>> G::e : F;`; a further class below it with `part :>> e : F;`; `part :>> G::e, B::e : F;`; `part y : F redefines G::e;`; `part :>> cars::G::e : F;` over two files.
- Rejected: `part :>> G::e : F;` over two files without an import of `G`. Therefore the package.
- F-2 with `:>> M::x, N::x`: accepted; the warning at `M` stays, as decided for T-89.

## Other ways
- `part e : F;`, the text before this goal: accepted, but it does not say that anything is replaced (OC-1).
- An error that asks for another name: simple, but it refuses a model that Python and SysML both allow.

## Task
T-92: unit tests first, then `support/inheritance.py` and the writer; also F-3 (contract file of IF-002), F-4 (skill `read-pyoil`) and F-5 (three unit tests). To check in the task: whether IF-002 has to say where the class of another file comes from. If it needs a new field, that is a change of the interface and comes back to maldun. Green when: TC-SWR-092, TC-STR-051, all stages. Then a second Verify.

Approved by: Mal'Dun Finsterschreck
Date: 2026-12-28
