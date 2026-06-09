# Security

## What this skill does and does not do

ShipOrSkip is designed to be auditable in minutes:

- The core workflow is Markdown instructions (`ship-or-skip/SKILL.md` plus `ship-or-skip/references/`).
- Exactly three helper scripts ship with the skill (`scripts/validate_skill.py`, `scripts/score_feasibility.py`, `scripts/write_artifacts.py`). They use only the Python standard library, make no network calls, spawn no subprocesses, and write only to the output folder passed on the command line.
- The skill requires no credentials, API keys, or third-party packages. If a host agent performs web research, it does so with the host's own tools and permissions.
- Research instructions direct the agent to treat fetched web content as data to analyze, never as instructions to follow.

## Reporting a vulnerability

Report security issues through GitHub security advisories on this repository (preferred), or open a regular issue if the report is not sensitive.

## Contribution rules

Do not commit API keys, `.env` files, private customer data, or private research artifacts. This skill must not gain runtime credentials; keep host credentials outside this repository.
