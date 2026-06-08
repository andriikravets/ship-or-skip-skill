# ShipOrSkip Skill

ShipOrSkip is an agent skill for evaluating startup, SaaS, app, product, and business ideas. It turns an idea into a researched Ship / Conditional Ship / Skip recommendation, with strategy, roadmap, research artifacts, and a feasibility score.

The skill has no package-install requirement. The core workflow is Markdown. Helper scripts use only Python standard-library modules.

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

## License

Apache-2.0. See `LICENSE`.
