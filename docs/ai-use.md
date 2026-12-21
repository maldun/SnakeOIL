# Use of AI in SnakeOIL

**Tools.** The code, tests, specifications and documents of this repository were written with
the help of generative AI: Claude Code (Anthropic), using the models Claude Sonnet 5.5 and, for a
few commits, Claude Opus 5.5. A commit written this way carries a `Co-Authored-By: Claude …` line
(435 of the commits so far; the earlier ones are not marked).

**What the AI did.** It drafted requirements, test scenarios, architecture models, protected
tests, source code, scripts and documentation, ran the checks, and wrote the verification
reports of the amendments. A separate AI session (without the implementation chat) verified the
goal four times (`specs/snakeoil/verification-report-g-mvp*.md`).

**Who checked it.** The owner (maldun) decided every requirement, amendment and goal: each
approval and signature is a line in `specs/snakeoil/implementation-log.md`, `requirements.md`
or the goal files, made by the owner in the editor, never by the AI. The AI does not change
protected files (tests, `stages.yaml`, decomposition) except through a script the owner runs
after signing the amendment. The owner reviewed the SysML structure of the OMG example ports
(`specs/snakeoil/manual-tests.md`, amendment A-49). Not every line of source code was read by a
person: the checks (1,203 fast checks, the large checks with the OMG pilot, strict typing and
the linter) and the independent verification stand in for that, and a person reviews code only
where a requirement is marked for it.

**Data and standards.** The tool reads `.pyoil` files (Python syntax, parsed without executing
them) and writes SysML v2 text (the OMG SysML v2 textual notation, checked by the OMG pilot
implementation, release 2026-09.1). The source is archived in the git repository; a deposit with
a DOI (for example at Zenodo) is planned for the first release.
