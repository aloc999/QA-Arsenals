---
name: shift-left-testing
description: Moves quality activities into requirements, design, development, and pull-request review through testability analysis, acceptance clarification, pairing, and pre-merge gates. Use when asked to shift left, improve testability, or add developer-facing QA practices.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: process
---

# Shift-Left Testing

Reduce late defect discovery by making behavior, testability, and quality gates explicit before and during implementation.

## When to Use

- Requirements are ambiguous and defects surface after merge or release.
- A team wants testability, acceptance criteria, and quality gates earlier.
- PR review needs a consistent test-quality and behavior-risk checklist.
- A new feature needs design-level test analysis.
- A postmortem action calls for earlier defect prevention.

## Inputs

- Roadmap items, requirements, designs, and `.agents/qa-context.md` when present.
- Architecture, dependencies, observability, and deployment constraints.
- Existing test pyramid, coverage, flakiness, and CI gate state.
- Team roles, review norms, pairing practices, and capacity.
- Historical escaped defects and their requirement or design causes.
- Definition of done and release criteria.

## Workflow

1. Choose one upcoming feature and identify the decision that current practices discover late.
2. Clarify user outcome, boundary cases, permissions, observability, and failure behavior before implementation.
3. Run a three-amigos style conversation with product, engineering, and QA to resolve examples and open questions.
4. Translate agreed examples into executable acceptance checks at the appropriate level.
5. Perform testability analysis for observability, data setup, isolation, deterministic behavior, and rollout control.
6. Recommend design changes where hidden state, unavailable seams, or broad coupling make verification expensive.
7. Pair on the first test or a high-risk component while respecting team workflow.
8. Add a proportionate PR checklist for behavior coverage, isolation, diagnostics, and security-relevant changes.
9. Wire quality gates to CI so failures are actionable and preserve gate credibility.
10. Review escaped defects and update templates, examples, and gates with observed improvements.

## Output

- Clarified acceptance examples and open questions with owners.
- A testability review with design recommendations.
- Executable acceptance checks integrated into the project test structure.
- A PR quality checklist and CI gate mapping.
- A before-and-after comparison of late-discovery defects where history is available.

## Verification

- Confirm acceptance examples came from product and engineering agreement.
- Map each acceptance check to a user-observable outcome.
- Verify design recommendations address a concrete testability or risk issue.
- Run CI checks and report failures with actionable diagnostics.
- Track whether defects now appear earlier without duplicating low-value checks.
- Avoid adding gates that reviewers routinely click without reading.

## References

- [Practical templates and field checklist](references/guide.md)

## Related Skills

- test-strategy
- test-planning
- test-code-review
- ci-cd-testing
- quality-postmortem

## Anti-Patterns

- DO NOT add documentation rituals without changing design, test, or review behavior.
- MUST NOT demand exhaustive E2E coverage when a unit or integration check is cheaper.
- NEVER replace collaborative clarification with unilateral QA requirements.
- DO NOT keep a quality gate active after it repeatedly blocks work without protecting quality.
- MUST NOT claim prevention gains without comparing escaped-defect history.
