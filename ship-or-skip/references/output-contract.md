# Output Contract

## Concise Response

Use this only for quick-take requests, when the user explicitly asks for no files, or when the environment cannot write files.

```markdown
## Verdict
Conditional Ship - 64/100

## Why
- ...

## Main Risks
- ...

## Validation Step
...

## Next Actions
1. ...
```

## Full Report Sections

Use these sections in order:

1. Project Summary
2. Market Research
3. Competitor Research
4. Customer Research
5. Tech Research
6. Risk Research
7. Product Strategy
8. Roadmap
9. Feasibility Score

## Artifact Folder

For full evaluations, write files to a folder named from the project title or idea slug:

```text
artifacts/project-name/
```

Files:

- `00_Project_Summary.md`
- `01_Market_Research.md`
- `02_Competitor_Research.md`
- `03_Customer_Research.md`
- `04_Tech_Research.md`
- `05_Risk_Research.md`
- `06_Product_Strategy.md`
- `07_Feasibility_Score.md`
- `manifest.json`

## Final Chat Handoff

After creating the artifact folder, keep the chat response short:

```markdown
Created: artifacts/project-name/

Verdict: Conditional Ship - 64/100
Main reason: ...
Biggest risk: ...
Next action: ...
```

Do not paste the full report into chat if the files were created successfully.

## Strategy Document

Include:

- Executive Summary, with key uncertainties and how they were resolved.
- Idea Validation, only when required or strategically necessary.
- Objectives and Goals.
- Market Analysis.
- Competitive Positioning.
- Customer Insights.
- Technical Approach.
- Resource Requirements.
- Risk Mitigation.
- Success Metrics.
- Implementation Recommendations.
- Alternative Approaches Considered.

## Roadmap

Include phases, tasks in dependency order, t-shirt sizes, deliverables, dependencies, and resource requirements.

Use t-shirt sizes: XS, S, M, L, XL. Do not estimate task duration in days, weeks, or months unless the user explicitly asks for calendar planning.
