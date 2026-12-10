#!/usr/bin/env python3
"""Generate or check the deterministic QA-Arsenals skill index."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from skill_format import VALID_CATEGORIES, parse_skill

REPO = Path(__file__).resolve().parents[1]
INDEX_PATH = REPO / "skills_index.json"
CATEGORY_ORDER = [
    "foundation",
    "strategy",
    "automation",
    "specialized",
    "ai-qa",
    "infrastructure",
    "metrics",
    "process",
    "production",
    "advanced",
]


def build_index() -> dict:
    skills = []
    for skill_dir in sorted((REPO / "skills").iterdir()):
        if not skill_dir.is_dir() or skill_dir.name.startswith("."):
            continue
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.is_file():
            raise ValueError(f"{skill_dir.name}: missing SKILL.md")
        document = parse_skill(skill_file.read_text(encoding="utf-8"))
        category = document.metadata.get("category", "")
        if category not in VALID_CATEGORIES:
            raise ValueError(f"{skill_dir.name}: invalid category {category!r}")
        skills.append(
            {
                "name": document.name,
                "path": f"skills/{skill_dir.name}",
                "description": document.description,
                "category": category,
                "version": document.metadata.get("version", ""),
            }
        )
    order = {category: index for index, category in enumerate(CATEGORY_ORDER)}
    skills.sort(key=lambda skill: (order[skill["category"]], skill["name"]))
    categories = {
        category: [skill["name"] for skill in skills if skill["category"] == category]
        for category in CATEGORY_ORDER
    }
    return {
        "schemaVersion": 1,
        "name": "QA-Arsenals",
        "skillCount": len(skills),
        "categories": categories,
        "skills": skills,
    }


def rendered_index() -> str:
    return json.dumps(build_index(), indent=2, ensure_ascii=False) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail when the committed index is stale")
    args = parser.parse_args()
    try:
        rendered = rendered_index()
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    if args.check:
        if not INDEX_PATH.is_file():
            print("ERROR: skills_index.json is missing; run python3 scripts/build_index.py", file=sys.stderr)
            return 1
        if INDEX_PATH.read_text(encoding="utf-8") != rendered:
            print("ERROR: skills_index.json is stale; run python3 scripts/build_index.py", file=sys.stderr)
            return 1
        print(f"skills_index.json is current ({build_index()['skillCount']} skills)")
        return 0
    INDEX_PATH.write_text(rendered, encoding="utf-8")
    print(f"Wrote {INDEX_PATH.relative_to(REPO)} ({build_index()['skillCount']} skills)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
