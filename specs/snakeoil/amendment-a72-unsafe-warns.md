# Amendment A-72: an unsafe function gives a warning (G-BEHAVIOR.DEMAND)

Status: In review

Decision of maldun (chat, 2026-12-23): each unsafe function gets a warning that unsafe code is still inside the model. A model is free of warnings only when all its functions are verified or at least have promises. Until this amendment is signed, the approved texts stay in force.

## Proposed texts

### REQ-SYN-062 (Unsafe mark)
- Today: ... leave a top-level function decorated with `unsafe` out of the result without a message.
- Proposed: The SnakeOILSystem shall leave a top-level function decorated with `unsafe` out of the result and warn that unsafe code remains, naming the function and its line.
- Rationale, proposed: The mark says that the author knows the function is not checked; it does not hide it. It differs from the warning for a function without a mark (DGN-020). The warning ends with a promise (G-BEHAVIOR.UNSAFE) or a proof (G-CHECK).

### Outcome OC-7 of G-BEHAVIOR.DEMAND
- Today: ... the user is told its name and place as left out, unless it is marked as unchecked.
- Proposed: Given a helper function in a model, when it is translated, then the user is told its name and place as left out, and for a function marked as unchecked that unchecked code remains.

## Consequence
Within this goal no helper can be free of warnings: promises and proofs come later.
