# Prompt Templates

These templates are optional. Use them when porting ShipOrSkip into a host app.

## Constraint Extraction

Return valid JSON with constraints and five research queries: market, competitor, customer, tech, risk. One-shot response. Infer defaults and document assumptions.

## Research

You are a role-specific analyst. Produce Markdown with findings, implications, risks, and citations. Do not ask for more context.

## Strategy

Create a comprehensive strategy and roadmap from constraints and research. Include a primary recommendation, fallback options, t-shirt sized roadmap tasks, and success metrics.

## Scoring

Score seven factors independently, explain the reasoning, calculate the weighted score, and return Ship / Conditional Ship / Skip.
