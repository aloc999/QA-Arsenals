"""Small, dependency-free parser for QA-Arsenals skill frontmatter."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass


NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
VALID_CATEGORIES = {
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
}


@dataclass(frozen=True)
class SkillDocument:
    """Parsed skill metadata and Markdown body."""

    name: str
    description: str
    license: str
    metadata: dict[str, str]
    body: str


def _scalar(value: str) -> str:
    value = value.strip()
    if not value:
        return ""
    if value.startswith('"'):
        try:
            parsed = json.loads(value)
        except json.JSONDecodeError as exc:
            raise ValueError(f"invalid quoted scalar: {value}") from exc
        if not isinstance(parsed, str):
            raise ValueError("frontmatter scalar must be a string")
        return parsed
    if value.startswith("'") and value.endswith("'") and len(value) >= 2:
        return value[1:-1].replace("''", "'")
    return value


def parse_skill(text: str) -> SkillDocument:
    """Parse the deliberately small YAML subset used by this repository."""

    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("SKILL.md must start with YAML frontmatter")
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration as exc:
        raise ValueError("frontmatter is missing its closing ---") from exc

    fields: dict[str, str] = {}
    metadata: dict[str, str] = {}
    in_metadata = False
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith("  ") and in_metadata:
            match = re.match(r"^ {2}([A-Za-z0-9_-]+):[ \t]*(.*)$", line)
            if not match:
                raise ValueError(f"invalid metadata line: {line}")
            metadata[match.group(1)] = _scalar(match.group(2))
            continue
        match = re.match(r"^([A-Za-z0-9_-]+):[ \t]*(.*)$", line)
        if not match:
            raise ValueError(f"invalid frontmatter line: {line}")
        key, value = match.groups()
        if key == "metadata":
            if value:
                raise ValueError("metadata must be a mapping")
            in_metadata = True
            continue
        in_metadata = False
        if key in fields:
            raise ValueError(f"duplicate frontmatter field: {key}")
        fields[key] = _scalar(value)

    for required in ("name", "description", "license"):
        if not fields.get(required):
            raise ValueError(f"missing frontmatter field: {required}")
    return SkillDocument(
        name=fields["name"],
        description=fields["description"],
        license=fields["license"],
        metadata=metadata,
        body="\n".join(lines[end + 1 :]) + ("\n" if text.endswith("\n") else ""),
    )


def valid_skill_name(name: str) -> bool:
    return len(name) <= 64 and bool(NAME_RE.fullmatch(name))
