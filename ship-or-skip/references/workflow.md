# Workflow

ShipOrSkip converts a product or startup idea into a researched go/no-go recommendation, strategy, roadmap, artifact folder, and feasibility score.

## Inputs

Minimum input:

- `raw_idea`: the project idea or product description.

Useful optional inputs:

- `is_indie_hacker`: solo or tiny-team, bootstrapped execution.
- `use_ai_tools`: AI-assisted development.
- `require_idea_validation`: include formal validation before implementation.
- `scoring_harshness`: `harsh`, `balanced`, or `encouraging`.
- `user_preferences`: tech stack, budget, market, timeline, or personal constraints.

## Pipeline

1. Validate coherence.
2. Extract constraints and assumptions.
3. Generate research queries for market, competitor, customer, tech, and risk.
4. Research each role with sources when available.
5. Summarize large research outputs without losing key numbers, source links, and strategy implications.
6. Synthesize strategy and roadmap.
7. Score feasibility across seven factors.
8. Return a verdict and, when requested, write an artifact folder.

## Edge Cases

- Ambiguous idea: evaluate plausible interpretations and select a primary path.
- Too broad idea: narrow to a credible wedge and state what was excluded.
- No search access: state lower confidence and avoid pretending claims are current.
- Failed research track: disclose the missing track and reduced confidence.
- Solo founder with enterprise idea: score resource alignment harshly and recommend a smaller wedge.
- AI-assisted development: reduce build-effort assumptions, but not validation, distribution, compliance, or trust risks.
