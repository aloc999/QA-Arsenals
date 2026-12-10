---
name: test-strategy
description: Creates a durable, risk-aligned test strategy that connects business quality goals to test levels, test types, ownership, environments, automation investment, and release evidence when asked for a testing strategy, quality strategy, test approach, or a reset of an existing QA process.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: strategy
---

# Test Strategy

Define how a product or organization will make quality decisions and invest in testing over multiple changes or releases.

## When to Use

- Setting the testing direction for a product, platform, team, or major architectural change.
- Responding to “write a test strategy”, “define our QA approach”, or “rebalance our testing”.
- Aligning unit, integration, end-to-end, nonfunctional, and exploratory work around business risk.
- Revising an existing strategy after incidents, delivery bottlenecks, ownership changes, or suite growth.
- Establishing consistent evidence expectations across several feature or release plans.

## Inputs

- Product goals, user journeys, business impact tolerance, and decision owners.
- Current architecture, delivery model, team boundaries, and operational responsibilities.
- Existing context brief, incident patterns, risk register, test inventory, and CI constraints.
- Regulatory, security, accessibility, reliability, and contractual quality obligations.
- Available environments, data controls, observability, tooling, skills, and budget.
- Current execution evidence and known coverage or reliability limitations.

## Workflow

1. Define the strategy horizon, product scope, decisions supported, and revision triggers.
2. Establish a baseline from the existing system and quality practices; preserve effective conventions.
3. Translate business goals into observable quality objectives with owners and evidence sources.
4. Group risks by user harm and system behavior, then assign suitable prevention, detection, and monitoring responses.
5. Select test levels and types by feedback speed, isolation, realism, maintenance cost, and required confidence.
6. Define automation investment criteria and retain exploratory and human review where judgment adds value.
7. Specify environments, test data, service dependencies, observability, and ownership needed for reliable feedback.
8. Set entry, exit, escalation, and exception principles while keeping release-specific dates in test plans.
9. Build a measurement and review loop using actionable metrics, defect learning, and production signals.
10. Publish proposed practices separately from implemented practices and record validation evidence by state.

## Output

- A versioned strategy with scope, quality objectives, guiding trade-offs, and decision ownership.
- A risk-to-response matrix spanning relevant test levels, nonfunctional qualities, exploration, and monitoring.
- Ownership and workflow model for authoring, review, execution, triage, maintenance, and escalation.
- Environment, data, tooling, and automation investment principles grounded in current constraints.
- An implementation roadmap and evidence register distinguishing proposed, authored, executed, passed, failed, skipped, blocked, and unrun items.

## Verification

- Trace every strategic practice to a quality objective, risk, obligation, or demonstrated delivery need.
- Review the balance of feedback speed and realism across test levels with delivery stakeholders.
- Confirm each practice has an owner, required inputs, and a source of outcome evidence.
- Compare recommendations with existing frameworks and identify migrations as separate, measurable work.
- Check that implementation and execution claims cite observed artifacts and current revisions.
- Test the strategy against a recent change or incident and revise unclear ownership or evidence rules.

## References

- [guide](references/guide.md)

## Related Skills

- qa-context
- risk-based-testing
- test-planning
- quality-metrics
- coverage-analysis
- shift-left-testing
- release-readiness

## Anti-Patterns

- DO NOT prescribe a universal test pyramid ratio without examining system risks and feedback needs.
- MUST NOT equate automation count with quality or strategic progress.
- NEVER present a proposed control as implemented or a planned test as executed.
- DO NOT copy a greenfield strategy onto an established suite without a migration path.
- MUST NOT hide accepted residual risk behind a single aggregate quality score.
