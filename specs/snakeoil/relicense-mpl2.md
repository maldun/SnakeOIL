# Changing the licence from LGPL-3.0-or-later to MPL-2.0: what is needed

Prepared 2026-12-15 for maldun and carried out the same day (MPL-2.0, examples included).
Not legal advice.

## Before
1. **Copyright holder.** maldun states (2026-12-15) to be the sole contributor and owner; both
   author names in the history are theirs. A large part was written with AI agents; the
   repository discloses that.
2. **Publication.** The GitHub repository is private (maldun, 2026-12-15), so nobody else holds
   an LGPL copy from it. No consent is needed.
3. **Dependencies.** The product has no runtime dependency. The pilot (fetched, not part of
   the repository) is run as a separate program. I found nothing that requires LGPL.

## Changes
| Where | Change |
|---|---|
| `LICENSE` (new) | the unchanged MPL-2.0 text from mozilla.org |
| `COPYING`, `COPYING.LESSER` | delete |
| 61 files with an SPDX line (`src/` 27, `tests/unit` 18, `examples/` 13, `tools/` 3) | `SPDX-License-Identifier: MPL-2.0` |
| `pyproject.toml` | `license = "MPL-2.0"` |
| `README.md` | the licence paragraph |
| `top-level-spec.md` (two lines) | the licence decision, with date and reason; yours to approve |
| `high-level-spec.md` (DEP-9 and the requirement on source file identifiers) | MPL-2.0; yours to approve |
| `specification.sysml` | regenerate with `model_sync.py --write` |
| `CHANGELOG.md`, release notes | one line on the change |

No protected file carries the identifier, so no install script is needed. (I said earlier that
protected tests would need one; that was wrong.) Old reports, reviews and research notes keep
their wording: they record what held then.

Files that have no SPDX line today stay as they are unless you want every file marked
(`tests/acceptance` and the other protected tests have none). `LICENSE` covers the repository.

## Optional, separate
Adapted OMG examples, if you want them in the repository: an own folder with the EPL-2.0 text,
the original notices, the source and release, and a note of what was changed. This reverses
the earlier "never committed" choice.

## For you to decide
1. MPL-2.0 (proposed) or EPL-2.0?
2. Should the example models also be MPL-2.0, or something freer (users copy them)?

## Order
After A-32 and A-30, as one commit of its own.
