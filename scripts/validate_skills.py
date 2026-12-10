#!/usr/bin/env python3
"""Validate QA-Arsenals skills, links, metadata, catalogue, and routing cases."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from build_index import build_index
from skill_format import VALID_CATEGORIES, parse_skill, valid_skill_name

REPO = Path(__file__).resolve().parents[1]
SKILLS_DIR = REPO / "skills"
EXPECTED_SKILL_COUNT = 50
REQUIRED_SECTIONS = [
    "When to Use",
    "Inputs",
    "Workflow",
    "Output",
    "Verification",
    "References",
    "Related Skills",
    "Anti-Patterns",
]
NEGATIVE_RE = re.compile(r"\b(?:DO NOT|MUST NOT|NEVER)\b", re.IGNORECASE)
LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")


def without_fenced_code(text: str) -> str:
    output = []
    fenced = False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
            output.append("")
        else:
            output.append("" if fenced else line)
    return "\n".join(output)


def section(body: str, title: str) -> str:
    match = re.search(rf"(?m)^## {re.escape(title)}\s*$", body)
    if not match:
        return ""
    next_heading = re.search(r"(?m)^##\s+", body[match.end() :])
    end = match.end() + next_heading.start() if next_heading else len(body)
    return body[match.end() : end]


def validate_markdown_links(skill_dir: Path, body: str) -> list[str]:
    errors = []
    for raw_target in LINK_RE.findall(without_fenced_code(body)):
        target = raw_target.strip().split(maxsplit=1)[0].strip("<>")
        if not target or target.startswith(("#", "http://", "https://", "mailto:")):
            continue
        path_part = target.split("#", 1)[0]
        resolved = (skill_dir / path_part).resolve()
        if not resolved.is_relative_to(skill_dir.resolve()):
            errors.append(f"{skill_dir.name}: link escapes skill directory: {target}")
        elif not resolved.exists():
            errors.append(f"{skill_dir.name}: broken link: {target}")
    return errors


def validate_skill(skill_dir: Path, all_names: set[str]) -> list[str]:
    errors: list[str] = []
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return [f"{skill_dir.name}: missing SKILL.md"]
    text = skill_file.read_text(encoding="utf-8")
    if len(text.splitlines()) > 150:
        errors.append(f"{skill_dir.name}: SKILL.md exceeds 150 lines")
    if len(text.splitlines()) < 40:
        errors.append(f"{skill_dir.name}: SKILL.md is too short to be actionable")
    try:
        document = parse_skill(text)
    except ValueError as exc:
        return errors + [f"{skill_dir.name}: {exc}"]

    if document.name != skill_dir.name:
        errors.append(f"{skill_dir.name}: frontmatter name is {document.name!r}")
    if not valid_skill_name(document.name):
        errors.append(f"{skill_dir.name}: invalid skill name")
    if not 1 <= len(document.description) <= 1024:
        errors.append(f"{skill_dir.name}: description length must be 1-1024")
    if "when" not in document.description.lower():
        errors.append(f"{skill_dir.name}: description lacks activation guidance")
    if "<" in document.description or ">" in document.description:
        errors.append(f"{skill_dir.name}: description contains XML-like characters")
    if document.license != "MIT":
        errors.append(f"{skill_dir.name}: license must be MIT")
    expected_metadata = {"author": "aloc999", "version": "1.0.0"}
    for key, expected in expected_metadata.items():
        if document.metadata.get(key) != expected:
            errors.append(f"{skill_dir.name}: metadata.{key} must be {expected}")
    if document.metadata.get("category") not in VALID_CATEGORIES:
        errors.append(f"{skill_dir.name}: invalid or missing metadata.category")

    visible = without_fenced_code(document.body)
    for title in REQUIRED_SECTIONS:
        count = len(re.findall(rf"(?m)^## {re.escape(title)}\s*$", visible))
        if count != 1:
            errors.append(f"{skill_dir.name}: expected one '## {title}' section, found {count}")
        elif not section(visible, title).strip():
            errors.append(f"{skill_dir.name}: empty '## {title}' section")
    before_anti_patterns = visible.split("## Anti-Patterns", 1)[0]
    if NEGATIVE_RE.search(before_anti_patterns):
        errors.append(f"{skill_dir.name}: negative imperative outside Anti-Patterns")
    if re.search(r"\b(?:TODO|TBD|lorem ipsum)\b", visible, re.IGNORECASE):
        errors.append(f"{skill_dir.name}: unfinished placeholder text")

    guide = skill_dir / "references" / "guide.md"
    if not guide.is_file():
        errors.append(f"{skill_dir.name}: missing references/guide.md")
    elif not 40 <= len(guide.read_text(encoding="utf-8").splitlines()) <= 200:
        errors.append(f"{skill_dir.name}: guide.md must contain 40-200 lines")
    references_dir = skill_dir / "references"
    if references_dir.exists():
        for reference in references_dir.rglob("*"):
            if reference.is_file() and reference != guide:
                errors.append(f"{skill_dir.name}: unexpected reference file {reference.relative_to(skill_dir)}")
    if "references/guide.md" not in section(visible, "References"):
        errors.append(f"{skill_dir.name}: References must link references/guide.md")
    errors.extend(validate_markdown_links(skill_dir, document.body))

    related = section(visible, "Related Skills")
    related_names = []
    for line in related.splitlines():
        match = re.match(r"^\s*-\s+`?([a-z0-9]+(?:-[a-z0-9]+)*)`?(?:\s|$)", line)
        if match:
            related_names.append(match.group(1))
    if not related_names:
        errors.append(f"{skill_dir.name}: Related Skills has no skill links")
    for name in related_names:
        if name not in all_names:
            errors.append(f"{skill_dir.name}: unknown related skill {name}")
        if name == document.name:
            errors.append(f"{skill_dir.name}: lists itself as a related skill")
    return errors


def validate_routing(all_names: set[str]) -> list[str]:
    path = REPO / "evals" / "routing.json"
    if not path.is_file():
        return ["missing evals/routing.json"]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        cases = data["cases"]
        assert isinstance(cases, list)
    except (OSError, ValueError, KeyError, AssertionError) as exc:
        return [f"invalid evals/routing.json: {exc}"]
    errors = []
    seen_prompts = set()
    covered = set()
    for index, case in enumerate(cases):
        if not isinstance(case, dict):
            errors.append(f"routing case {index} is not an object")
            continue
        prompt = case.get("prompt", "")
        expected = case.get("expected", "")
        if not isinstance(prompt, str) or len(prompt.strip()) < 8:
            errors.append(f"routing case {index} has an invalid prompt")
        elif prompt in seen_prompts:
            errors.append(f"routing case {index} duplicates a prompt")
        seen_prompts.add(prompt)
        if expected not in all_names:
            errors.append(f"routing case {index} has unknown expected skill {expected!r}")
        covered.add(expected)
    for name in sorted(all_names - covered):
        errors.append(f"routing evals do not cover {name}")
    return errors


def validate_repo(all_names: set[str]) -> list[str]:
    errors = []
    if len(all_names) != EXPECTED_SKILL_COUNT:
        errors.append(f"expected {EXPECTED_SKILL_COUNT} skills, found {len(all_names)}")
    readme_path = REPO / "README.md"
    if not readme_path.is_file():
        errors.append("missing README.md")
    else:
        readme = readme_path.read_text(encoding="utf-8")
        if len(readme.splitlines()) > 100:
            errors.append("README.md exceeds 100 lines")
        badge = re.search(r"Skills-(\d+)-", readme)
        if not badge or int(badge.group(1)) != len(all_names):
            errors.append("README skill badge does not match the skill count")
        for name in sorted(all_names):
            if f"skills/{name}" not in readme:
                errors.append(f"README does not link {name}")
    errors.extend(validate_routing(all_names))
    try:
        index = build_index()
    except (OSError, ValueError) as exc:
        errors.append(f"cannot build index: {exc}")
    else:
        index_path = REPO / "skills_index.json"
        if not index_path.is_file():
            errors.append("missing skills_index.json; run python3 scripts/build_index.py")
        else:
            try:
                committed = json.loads(index_path.read_text(encoding="utf-8"))
                if committed != index:
                    errors.append("skills_index.json is stale; run python3 scripts/build_index.py")
            except (OSError, ValueError) as exc:
                errors.append(f"invalid skills_index.json: {exc}")
    return errors


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print("ERROR: skills/ directory not found", file=sys.stderr)
        return 1
    skill_dirs = sorted(path for path in SKILLS_DIR.iterdir() if path.is_dir() and not path.name.startswith("."))
    all_names = {path.name for path in skill_dirs}
    errors = []
    for skill_dir in skill_dirs:
        skill_errors = validate_skill(skill_dir, all_names)
        errors.extend(skill_errors)
        if skill_errors:
            for error in skill_errors:
                print(f"FAIL: {error}")
        else:
            print(f"OK:   {skill_dir.name}")
    repo_errors = validate_repo(all_names)
    for error in repo_errors:
        print(f"FAIL: {error}")
    errors.extend(repo_errors)
    print(f"\nSkills: {len(skill_dirs)}; errors: {len(errors)}")
    if errors:
        print("Validation FAILED")
        return 1
    print("All repository checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
