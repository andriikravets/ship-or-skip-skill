# ShipOrSkip Skill

ShipOrSkip is an agent skill for evaluating startup, SaaS, app, product, and business ideas. It turns an idea into a researched Ship / Conditional Ship / Skip recommendation, with strategy, roadmap, research artifacts, and a feasibility score.

The skill has no package-install requirement. The core workflow is Markdown. Helper scripts use only Python standard-library modules.

## Quick Install

Clone the repository:

```bash
git clone https://github.com/andriikravets/ship-or-skip-skill.git
cd ship-or-skip-skill
```

No `pip install`, `npm install`, virtualenv, API key, or build step is required.

> **Windows:** this repo uses git symlinks for skill discovery. Enable Developer Mode and run `git config --global core.symlinks true` before cloning, or copy the `ship-or-skip/` folder into `.claude/skills/` / `.agents/skills/` manually.

## Use In Codex

Start Codex from the cloned repo:

```bash
cd ship-or-skip-skill
codex
```

Then invoke the skill:

```text
$ship-or-skip Evaluate this idea as a full evaluation.

Create the artifact folder under artifacts/.
Do not just summarize in chat.
After writing files, reply only with the folder path, verdict, score, biggest risk, and next action.

Idea:
...
```

This works because the repo includes:

```text
.agents/skills/ship-or-skip -> ../../ship-or-skip
```

### Optional Global Codex Install

Use this when you want `$ship-or-skip` available from any Codex workspace:

```bash
git clone https://github.com/andriikravets/ship-or-skip-skill.git ~/.local/share/ship-or-skip-skill
mkdir -p ~/.agents/skills
ln -s ~/.local/share/ship-or-skip-skill/ship-or-skip ~/.agents/skills/ship-or-skip
```

Restart Codex if the skill does not appear.

## Use In Claude Code

Start Claude Code from the cloned repo:

```bash
cd ship-or-skip-skill
claude
```

Then invoke the skill:

```text
Use the ship-or-skip skill to evaluate this idea as a full evaluation.

Create the artifact folder under artifacts/.
After writing files, reply only with the folder path, verdict, score, biggest risk, and next action.

Idea:
...
```

This works because the repo includes:

```text
.claude/skills/ship-or-skip -> ../../ship-or-skip
```

### Optional Global Claude Code Install

Use this when you want the skill available outside this repo:

```bash
git clone https://github.com/andriikravets/ship-or-skip-skill.git ~/.local/share/ship-or-skip-skill
mkdir -p ~/.claude/skills
ln -s ~/.local/share/ship-or-skip-skill/ship-or-skip ~/.claude/skills/ship-or-skip
```

Restart Claude Code if the skill does not appear.

### Optional Claude Code Plugin Install

The repo doubles as a Claude Code plugin marketplace:

```text
/plugin marketplace add andriikravets/ship-or-skip-skill
/plugin install ship-or-skip@ship-or-skip
```

## User Flow

Ask your agent to use the skill:

```text
$ship-or-skip Evaluate this idea and create the artifact folder under artifacts/: ...
```

The agent follows `ship-or-skip/SKILL.md`, reads references as needed, performs research when tools are available, creates an artifact folder for the idea, and returns only a short handoff summary in chat.

## Artifact Folder

When creating files, ShipOrSkip writes a normal folder named from the idea or project title:

```text
artifacts/
  ai-research-brief-builder/
    00_Project_Summary.md
    01_Market_Research.md
    02_Competitor_Research.md
    03_Customer_Research.md
    04_Tech_Research.md
    05_Risk_Research.md
    06_Product_Strategy.md
    07_Feasibility_Score.md
    manifest.json
```

No ZIP packaging is part of the default workflow.

## Scripts

Scripts are optional utilities. They use no third-party packages.

```bash
python3 ship-or-skip/scripts/validate_skill.py ship-or-skip
python3 ship-or-skip/scripts/score_feasibility.py ship-or-skip/assets/examples/sample-scores.json --pretty
python3 ship-or-skip/scripts/write_artifacts.py ship-or-skip/assets/examples/sample-report-input.json --out artifacts
```

## Codex And Claude Code

This repo includes discovery symlinks:

- `.agents/skills/ship-or-skip` for Codex repo skills
- `.claude/skills/ship-or-skip` for Claude Code project skills

The canonical skill folder is `ship-or-skip/`.

## Security

The workflow is plain Markdown. The three helper scripts are standard-library-only Python: no network calls, no subprocesses, no third-party packages, no credentials. See `SECURITY.md`.

## License

Apache-2.0. See `LICENSE`.
