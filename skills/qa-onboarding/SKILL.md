---
name: qa-onboarding
description: Onboards a QA engineer to an existing codebase through a 30-day plan, test architecture audit, ownership map, and first meaningful contributions. Use when asked for QA onboarding, ramp-up, first 30 days, or test architecture review.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: process
---

# QA Onboarding

Build practical project understanding and early value without turning onboarding into a documentation-only exercise.

## When to Use

- A QA engineer joins an existing product or monorepo.
- A QA team inherits an unfamiliar application.
- A contractor or rotating tester needs fast context.
- A QA process audit accompanies a new owner.
- A team wants a repeatable onboarding plan.

## Inputs

- Repository access, roles, environments, secrets policy, and `.agents/qa-context.md` when present.
- Product purpose, critical journeys, recent releases, and known pain points.
- Test suites, CI pipelines, reports, flaky history, and ownership.
- Team rituals, release process, definition of done, and communication channels.
- Existing QA documentation and its freshness.
- Learning goals and time budget.

## Workflow

1. Confirm access to repositories, CI, environments, issue tracker, and monitoring through approved channels.
2. Read project instructions, architecture docs, and `.agents/qa-context.md`; record where documentation conflicts with reality.
3. Map product surfaces, users, critical journeys, environments, and deployment units.
4. Inventory test suites by level, framework, trigger, owner, runtime, and current trust level.
5. Run one known-good suite and one focused check; preserve commands, revisions, and results as evidence.
6. Observe a release, triage, or support workflow and note quality checkpoints.
7. Select a small first contribution: fix a flaky locator, add a missing assertion, or document an unclear setup.
8. Pair with engineering on one change and review a test PR using existing norms.
9. Audit test architecture for duplication, missing boundaries, weak oracles, and environment bottlenecks.
10. Publish a 30-day summary with learned risks, proposed priorities, evidence, and next-period goals.

## Output

- A personal source register and project context notes.
- A test architecture inventory with trust and ownership assessments.
- Executed-check evidence for representative suites.
- One or more reviewed contributions using project conventions.
- A prioritized 30-day findings list and next-30-day plan.

## Verification

- Confirm access claims with actual successful use and record blockers.
- Run representative suites rather than relying only on documentation.
- Distinguish stale docs from observed behavior.
- Complete at least one reviewed change with project conventions.
- Summarize unknowns and risks with proposed follow-ups.
- Keep sensitive credentials, customer data, and internal URLs out of shared notes.

## References

- [Practical templates and field checklist](references/guide.md)

## Related Skills

- qa-context
- test-strategy
- test-code-review
- test-suite-curation
- ci-cd-testing

## Anti-Patterns

- DO NOT copy a generic QA onboarding checklist without project evidence.
- MUST NOT replace an established test framework before understanding its ownership.
- NEVER spend the first month only writing documentation.
- DO NOT claim suite health from old reports.
- MUST NOT share secrets or customer data in onboarding artifacts.
