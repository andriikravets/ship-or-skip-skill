#!/usr/bin/env python3
"""Calculate ShipOrSkip feasibility score from factor scores.

Uses only the Python standard library.
"""

import argparse
import json
import sys
from pathlib import Path

WEIGHTS = {
    "market_opportunity": 0.20,
    "technical_feasibility": 0.15,
    "competitive_position": 0.15,
    "resource_alignment": 0.15,
    "execution_complexity": 0.10,
    "business_model": 0.15,
    "risk_profile": 0.10,
}


def verdict(score):
    if score < 30:
        return "Skip"
    if score < 50:
        return "Likely Skip"
    if score < 70:
        return "Conditional Ship"
    if score < 85:
        return "Ship"
    return "Strong Ship"


def load_scores(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return data.get("scores", data) if isinstance(data, dict) else data


def validate_scores(scores):
    normalized = {}
    errors = []
    for key in WEIGHTS:
        value = scores.get(key) if isinstance(scores, dict) else None
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            errors.append(f"{key} must be a number")
            continue
        if value < 0 or value > 100:
            errors.append(f"{key} must be between 0 and 100")
            continue
        normalized[key] = float(value)
    if errors:
        raise ValueError("; ".join(errors))
    return normalized


def calculate(scores):
    weighted_sum = sum(scores[key] * WEIGHTS[key] for key in WEIGHTS)
    score = max(0, min(100, int(round(weighted_sum))))
    return {
        "score": score,
        "verdict": verdict(score),
        "weighted_sum": weighted_sum,
        "scores": scores,
        "weights": WEIGHTS,
    }


def main():
    parser = argparse.ArgumentParser(description="Calculate ShipOrSkip feasibility score.")
    parser.add_argument("scores_json")
    parser.add_argument("--pretty", action="store_true")
    args = parser.parse_args()
    try:
        result = calculate(validate_scores(load_scores(args.scores_json)))
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2 if args.pretty else None, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
