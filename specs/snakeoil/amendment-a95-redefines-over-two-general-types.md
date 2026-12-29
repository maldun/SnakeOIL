# Amendment A-95: `redefines` over two general types is written `:>>` (proposed)

Sign with: M-x requirement-sign

Status: approved. From open question 1 of T-89; maldun decided on 2026-12-28 to keep the output and to amend REQ-SWR-043. Goal G-REDEFINE. Kind: relax.

## Today
```python
class L(A, B):               # A and B both declare e, neither derives from the other
    e: E = redefines(A.e)
```
is written `part :>> A::e, B::e : E;`. REQ-SWR-043 asks for the keyword `redefines` after the type in every case. Written that way, the pilot kept its warning about `B` (T-89).

## Changed requirement (N-3.1)
**REQ-SWR-043 – Redefines**
- Text, new: "The StructureWriter shall write the redefined member of a part usage as the keyword redefines and its name as written after the type, unless the usage replaces a member of its own name from several general types (REQ-SWR-072)."
- Rationale, added: "Over several general types `redefines(A.e)` on a member `e` is written `part :>> A::e, B::e : E;`, because the keyword form leaves the pilot's warning about the other type (T-89)."

## Effect
- **Code:** none, it does this since T-89.
- **Tests:** none changes. `test_redefines_of_one_of_two_general_types_replaces_both` in `tests/unit/test_declared_again_rules.py` covers the exception; TC-SWR-047 covers the rule.

## Install
After signing, the agent changes the text, the rationale and the history of REQ-SWR-043 and regenerates the mirrors. No protected file is touched.

Approved by: Mal'Dun Finsterschreck
Date: 2026-12-28
