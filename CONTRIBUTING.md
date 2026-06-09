# Contributing

Keep the skill focused, portable, and dependency-free.

Rules:

- Do not add package dependencies.
- Scripts must use only the Python standard library.
- Keep `SKILL.md` concise; put details in `ship-or-skip/references/`.
- Keep the skill provider-neutral. Do not require OpenAI, Anthropic, Perplexity, Django, or any SDK.
- Do not add ZIP packaging as the default artifact flow. Reports should be normal folders.

Validate before submitting changes:

```bash
python3 ship-or-skip/scripts/validate_skill.py ship-or-skip
python3 ship-or-skip/scripts/score_feasibility.py ship-or-skip/assets/examples/sample-scores.json --pretty
python3 ship-or-skip/scripts/write_artifacts.py ship-or-skip/assets/examples/sample-report-input.json --out artifacts
```

If you have the Claude Code CLI installed, also validate the plugin packaging:

```bash
claude plugin validate ./ship-or-skip --strict
```
