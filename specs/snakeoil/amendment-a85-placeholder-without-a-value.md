# Amendment A-85: a placeholder only for a name without a value

Status: approved. Raised by Verify of G-CONNECT.VALUE (F-5, 2026-12-26) and the session of T-64. Kind: relax (wording follows the code).

## Why
REQ-LIB-042 asks for a placeholder for every annotated name. With `speed: attribute[float] = 3.0`, Python finds the value on the class, so `Motor().speed` gives `3.0`. That is what a reader of the model expects.

## Change of REQ-LIB-042
- Old: "When an instance of a part class is asked for a name that its class annotates, the LanguageLib shall return a placeholder that keeps the instance and the name."
- New: "When an instance of a part class is asked for a name that its class annotates without a value, the LanguageLib shall return a placeholder that keeps the instance and the name."
- Added to the rationale: a name with a value gives that value, as in Python.

## Effect
No code change. TC-CON-009 uses a `speed` without a value and stays valid. No protected file changes.

Not covered: an attribute named `usages` without a value gives `{}` instead of a placeholder, because `Part.__init__` sets that name. This stays a defect of the code (F-5).

Approved by: maldun (in chat, 2026-12-26; recorded by the agent)
