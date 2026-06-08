# Feasibility Scoring

Score each factor from 0 to 100, then calculate the weighted total.

## Verdict Bands

- `0-29`: Skip.
- `30-49`: Likely Skip.
- `50-69`: Conditional Ship.
- `70-84`: Ship.
- `85-100`: Strong Ship.

## Factors And Weights

- `market_opportunity`: 0.20
- `technical_feasibility`: 0.15
- `competitive_position`: 0.15
- `resource_alignment`: 0.15
- `execution_complexity`: 0.10
- `business_model`: 0.15
- `risk_profile`: 0.10

## Harshness Modes

Harsh: most unvalidated ideas should not exceed 60. Scores above 80 should be rare.

Balanced: average ideas with reasonable execution should score 50-65.

Encouraging: focus on potential while remaining honest; reserve low scores for fundamental flaws.

## Formula

```text
final_score =
  market_opportunity * 0.20 +
  technical_feasibility * 0.15 +
  competitive_position * 0.15 +
  resource_alignment * 0.15 +
  execution_complexity * 0.10 +
  business_model * 0.15 +
  risk_profile * 0.10
```

Round to the nearest integer and clamp to 0-100.
