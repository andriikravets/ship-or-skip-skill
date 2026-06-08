#!/usr/bin/env python3
"""Validate the ShipOrSkip skill folder.

Uses only the Python standard library.
"""

import argparse
import re
import sys
from pathlib import Path

REQUIRED_FILES = [
    "SKILL.md",
    "references/workflow.md",
    "references/research-roles.md",
    "references/output-contract.md",
    "references/scoring.md",
    "scripts/score_feasibility.py",
    "scripts/write_artifacts.py",
    "scripts/validate_skill.py",
]


def parse_frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        raise ValueError("SKILL.md must start with frontmatter delimited by ---")
    fields = {}
    for raw in match.group(1).splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip().strip('"\'')
    return fields


def validate(skill_dir):
    errors = []
    for relative in REQUIRED_FILES:
        if not (skill_dir / relative).is_file():
            errors.append(f"missing required file: {relative}")
    skill_md = skill_dir / "SKILL.md"
    if skill_md.is_file():
        try:
            fields = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
            name = fields.get("name")
            description = fields.get("description")
            if not name:
                errors.append("frontmatter missing name")
            elif not re.match(r"^[a-z0-9][a-z0-9-]*$", name):
                errors.append("frontmatter name should use lowercase kebab-case")
            if not description:
                errors.append("frontmatter missing description")
            elif len(description) > 200:
                errors.append("frontmatter description should be 200 characters or fewer")
        except Exception as exc:
            errors.append(str(exc))
    return errors


def main():
    parser = argparse.ArgumentParser(description="Validate an Agent Skill folder.")
    parser.add_argument("skill_dir")
    args = parser.parse_args()
    errors = validate(Path(args.skill_dir))
    if errors:
        for error in errors:
            print(f"error: {error}", file=sys.stderr)
        return 1
    print(f"ok: {args.skill_dir} is valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
