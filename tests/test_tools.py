"""Unit tests for the dependency-free repository tooling."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))

from build_index import CATEGORY_ORDER, build_index  # noqa: E402
from skill_format import parse_skill, valid_skill_name  # noqa: E402
from validate_skills import section, without_fenced_code  # noqa: E402


VALID_SKILL = """---
name: example-skill
description: Validates example projects. Use when testing an example workflow.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: automation
---
# Example

## Workflow
Run the check.
"""


class FrontmatterTests(unittest.TestCase):
    def test_parses_fields_metadata_and_body(self) -> None:
        document = parse_skill(VALID_SKILL)
        self.assertEqual(document.name, "example-skill")
        self.assertEqual(document.metadata["category"], "automation")
        self.assertEqual(document.metadata["version"], "1.0.0")
        self.assertIn("## Workflow", document.body)

    def test_supports_single_quoted_scalars(self) -> None:
        document = parse_skill(VALID_SKILL.replace("example-skill", "'example-skill'", 1))
        self.assertEqual(document.name, "example-skill")

    def test_rejects_missing_frontmatter(self) -> None:
        with self.assertRaisesRegex(ValueError, "must start"):
            parse_skill("# Missing\n")

    def test_rejects_unclosed_frontmatter(self) -> None:
        with self.assertRaisesRegex(ValueError, "closing"):
            parse_skill("---\nname: example\n")

    def test_rejects_missing_required_field(self) -> None:
        with self.assertRaisesRegex(ValueError, "license"):
            parse_skill(VALID_SKILL.replace("license: MIT\n", ""))

    def test_rejects_invalid_metadata_indentation(self) -> None:
        with self.assertRaisesRegex(ValueError, "invalid metadata"):
            parse_skill(VALID_SKILL.replace("  author: aloc999", "    author: aloc999"))


class NameTests(unittest.TestCase):
    def test_accepts_standard_names(self) -> None:
        for name in ("qa", "api-testing", "test-2", "a1-b2"):
            with self.subTest(name=name):
                self.assertTrue(valid_skill_name(name))

    def test_rejects_invalid_names(self) -> None:
        for name in ("", "API", "-api", "api-", "api--test", "api_test", "a" * 65):
            with self.subTest(name=name):
                self.assertFalse(valid_skill_name(name))


class MarkdownTests(unittest.TestCase):
    def test_hides_fenced_code_without_losing_following_prose(self) -> None:
        visible = without_fenced_code("before\n```sh\n## hidden\n```\nafter\n")
        self.assertNotIn("hidden", visible)
        self.assertIn("before", visible)
        self.assertIn("after", visible)

    def test_extracts_only_requested_h2_section(self) -> None:
        body = "## Input\nfirst\n### Detail\nstill first\n## Output\nsecond\n"
        self.assertEqual(section(body, "Input").strip(), "first\n### Detail\nstill first")
        self.assertEqual(section(body, "Output").strip(), "second")


class RepositoryIndexTests(unittest.TestCase):
    def test_index_is_deterministic_and_uses_category_order(self) -> None:
        first = build_index()
        second = build_index()
        self.assertEqual(first, second)
        positions = {category: index for index, category in enumerate(CATEGORY_ORDER)}
        actual = [positions[skill["category"]] for skill in first["skills"]]
        self.assertEqual(actual, sorted(actual))

    def test_index_has_expected_category_sizes(self) -> None:
        expected = {
            "foundation": 3,
            "strategy": 4,
            "automation": 8,
            "specialized": 7,
            "ai-qa": 6,
            "infrastructure": 5,
            "metrics": 3,
            "process": 8,
            "production": 3,
            "advanced": 3,
        }
        index = build_index()
        self.assertEqual(index["skillCount"], 50)
        self.assertEqual({key: len(value) for key, value in index["categories"].items()}, expected)


if __name__ == "__main__":
    unittest.main()
