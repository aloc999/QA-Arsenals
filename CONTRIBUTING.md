# Contributing to QA-Arsenals

Contributions should add reusable QA judgment, concrete verification steps, or executable tooling improvements. Keep the collection original, concise, and evidence-focused.

## Add or update a skill

1. Read [AGENTS.md](AGENTS.md) and an existing skill in the same category.
2. Create `skills/<skill-name>/SKILL.md` and `skills/<skill-name>/references/guide.md` for a new skill.
3. Use lowercase hyphenated directory names. Match the frontmatter `name` to the directory.
4. Write a third-person description with concrete activation triggers and boundaries.
5. Include all required sections and link the guide from `References`.
6. Put detailed examples and templates in the guide rather than expanding the entry point.
7. Add at least one realistic case to `evals/routing.json` for a new skill.
8. Link the skill from `README.md` and document any changed repository structure in `AGENTS.md`.
9. Regenerate `skills_index.json` and run every local gate.

## Content checklist

- Explain discovery, workflow, output, verification, related skills, and anti-patterns.
- Adapt to existing project contracts, installed versions, and conventions.
- Separate observed results from recommendations and assumptions.
- Include failed, skipped, blocked, and unrun states when reporting execution.
- Use synthetic data and safe, authorized environments for sensitive workflows.
- Keep each `SKILL.md` within 150 lines and each guide within 200 lines.
- Keep `README.md` within 100 lines.
- Check that every relative Markdown link resolves and every related skill exists.

## Local gates

```bash
python3 scripts/build_index.py
python3 scripts/validate_skills.py
python3 scripts/build_index.py --check
python3 -m unittest discover -s tests -v
```

The validator checks metadata, sections, line limits, links, related skills, catalogue coverage, routing fixtures, and index freshness. Unit tests cover the parser and deterministic index generation.

Static validation establishes repository consistency only. It does not establish that a skill will work for every agent, framework version, application, or environment.

## Reporting problems

Include the skill name, request that activated it, relevant project/framework versions, expected behavior, observed behavior, and a minimal reproduction. Redact credentials, personal data, tokens, and private application details.
