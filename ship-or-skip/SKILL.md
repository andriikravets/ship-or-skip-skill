---
name: ship-or-skip
description: Evaluate startup/product ideas with research roles, strategy roadmap, artifacts, and feasibility scoring.
license: Apache-2.0
metadata:
  version: "0.1.0"
---

# ShipOrSkip

Use this skill when the user wants to evaluate a startup, product, SaaS, app, feature, market opportunity, business concept, or ship/skip decision.

Do not use this skill for ordinary implementation work unless the user is asking whether an idea should be built or how to scope the product strategy.

## Core Rules

- Treat the task as one-shot by default. Do not ask follow-up questions unless the input is incoherent or the user explicitly wants an interactive workshop.
- Infer reasonable assumptions when information is missing, and label those assumptions clearly.
- For a full evaluation, create a persistent artifact folder in the workspace. The chat response is only a short handoff summary with the artifact path.
- Produce chat-only output only when the user asks for a quick take, explicitly says not to create files, or the environment cannot write files.
- Use current web/search sources for market, competitor, pricing, regulatory, and customer-review claims when tools are available.
- If search is unavailable, say the research is based on provided context and general knowledge, then lower confidence.
- Compare viable paths before choosing a primary recommendation.
- Tailor recommendations to budget, timeline, team size, indie-hacker style, AI-assisted development, and validation needs.

## Workflow

1. Validate the idea.
   - If the input is random text, spam, or not a coherent project/business idea, ask for a clearer project description.
   - Otherwise continue without asking clarifying questions.

2. Extract constraints.
   Capture budget, timeline, target audience, technical requirements, business goals, constraints, success metrics, team size, development approach, development tools, user preferences, and assumptions.

3. Create five research tracks:
   - `market`
   - `competitor`
   - `customer`
   - `tech`
   - `risk`

4. Research each role.
   Read [research-roles.md](references/research-roles.md) before detailed role research. Include citations or source links whenever tools allow.

5. Synthesize strategy.
   Use [output-contract.md](references/output-contract.md). If `require_idea_validation` is true or the user asks for validation, include Idea Validation early in the strategy.

6. Score feasibility.
   Read [scoring.md](references/scoring.md). Score seven factors independently. Use `scripts/score_feasibility.py` when factor scores are available as JSON.

7. Write artifacts.
   For full evaluations, write the report files under `artifacts/<project-slug>/`. Use [output-contract.md](references/output-contract.md) for file names and content.

8. Deliver the recommendation.
   Keep the final chat response brief: artifact folder path, verdict, score, main reason, biggest risk, and next action.

## Artifact Folder

For full evaluations, create a normal folder named from the project title or idea. Do not create a ZIP by default. Do not stop at a short chat summary when file writes are available.

Preferred shape:

```text
artifacts/
  project-name-slug/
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

Use `scripts/write_artifacts.py` for deterministic file creation when structured report JSON is available.

## References

- [workflow.md](references/workflow.md): full staged process and edge cases.
- [research-roles.md](references/research-roles.md): role-specific research instructions.
- [output-contract.md](references/output-contract.md): report and artifact format.
- [scoring.md](references/scoring.md): scoring rubric and weighted formula.
- [prompt-templates.md](references/prompt-templates.md): optional reusable prompt text for host apps.
