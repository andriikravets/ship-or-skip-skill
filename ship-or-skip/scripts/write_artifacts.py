#!/usr/bin/env python3
"""Write ShipOrSkip report artifacts to a project-named folder.

Uses only the Python standard library.
"""

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

ROLE_FILES = [
    ("market", "01_Market_Research.md", "Market Research"),
    ("competitor", "02_Competitor_Research.md", "Competitor Research"),
    ("customer", "03_Customer_Research.md", "Customer Research"),
    ("tech", "04_Tech_Research.md", "Tech Research"),
    ("risk", "05_Risk_Research.md", "Risk Research"),
]


def slugify(value):
    value = (value or "ship-or-skip-report").lower()
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return (value or "ship-or-skip-report")[:80]


def sources_block(sources):
    if not sources:
        return ""
    lines = ["", "## Sources", ""]
    lines.extend(f"- {source}" for source in sources)
    return "\n".join(lines) + "\n"


def build_files(data):
    title = data.get("title") or "Untitled Project"
    files = {}

    summary = ["# Project Summary", "", f"**Title:** {title}"]
    if data.get("created_at"):
        summary += ["", f"**Created:** {data['created_at']}"]
    if data.get("updated_at"):
        summary += ["", f"**Updated:** {data['updated_at']}"]
    if data.get("feasibility_score") is not None:
        summary += ["", f"**Feasibility Score:** {data['feasibility_score']}/100"]
    if data.get("raw_idea"):
        summary += ["", "## Original Idea", "", data["raw_idea"]]
    if data.get("constraints"):
        summary += ["", "## Extracted Constraints", "", "```json", json.dumps(data["constraints"], indent=2, sort_keys=True), "```"]
    files["00_Project_Summary.md"] = "\n".join(summary) + "\n"

    reports = data.get("reports") or {}
    for role, filename, heading in ROLE_FILES:
        report = reports.get(role) or {}
        content = (report.get("content") or "").strip()
        if content:
            files[filename] = f"# {heading}\n\n{content}\n" + sources_block(report.get("sources") or [])

    strategy = data.get("strategy") or {}
    strategy_doc = (strategy.get("strategy_doc_md") or "").strip()
    roadmap = (strategy.get("roadmap_md") or "").strip()
    if strategy_doc or roadmap:
        content = "# Product Strategy\n\n"
        if strategy_doc:
            content += strategy_doc + "\n\n"
        if roadmap:
            content += "## Roadmap\n\n" + roadmap + "\n"
        files["06_Product_Strategy.md"] = content

    score_details = data.get("feasibility_scores") or {}
    if data.get("feasibility_score") is not None or score_details:
        lines = ["# Feasibility Score", ""]
        if data.get("feasibility_score") is not None:
            lines += [f"**Score:** {data['feasibility_score']}/100", ""]
        if score_details:
            lines += ["```json", json.dumps(score_details, indent=2, sort_keys=True), "```", ""]
        files["07_Feasibility_Score.md"] = "\n".join(lines)

    return files


def main():
    parser = argparse.ArgumentParser(description="Write ShipOrSkip artifacts to a project-named folder.")
    parser.add_argument("input_json")
    parser.add_argument("--out", default="artifacts", help="Parent output directory")
    parser.add_argument("--name", help="Override artifact folder name")
    args = parser.parse_args()

    try:
        data = json.loads(Path(args.input_json).read_text(encoding="utf-8"))
        title = args.name or data.get("title") or "ShipOrSkip Report"
        artifact_dir = Path(args.out) / slugify(title)
        artifact_dir.mkdir(parents=True, exist_ok=True)
        files = build_files(data)
        for filename, content in files.items():
            (artifact_dir / filename).write_text(content, encoding="utf-8")
        manifest = {
            "title": data.get("title") or title,
            "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "files": sorted(files),
        }
        (artifact_dir / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(artifact_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
