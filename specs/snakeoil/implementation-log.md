# Implementation log: SnakeOIL

Goal: G-MVP.CORE (slice 1)   Line of work: goal/mvp.core   Supervision: supervised (Stefan Reiterer)

| Task | Status | Commit | Tests green (reported) | Notes |
|---|---|---|---|---|
| T-01 | done | see git log | TC-ENV-001, TC-ENV-002 | Containerfile on Temurin 21 JDK, python3.12 from the distribution, tools from the lock file; pins in tools/pins.toml |

## Findings
| Finding | Task | Covered by test |
|---|---|---|

## Plan amendments
none

## Stop conditions hit
| Date | Task | Condition | Escalated to | Outcome |
|---|---|---|---|---|

## Unspecified behavior (decisions no requirement covers)
| Decision | Where in code | Proposed requirement or amendment |
|---|---|---|
| Base image is the `21-jdk` tag of eclipse-temurin, not pinned to a digest | containers/Containerfile | Pin the digest when the pins file gets a section for images |

## Decisions
- The container image installs the tools into /opt/venv and sets `DEV_MODE=local` so `./dev` inside the container runs the tools directly.
