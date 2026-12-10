---
name: risk-based-testing
description: Prioritizes testing by explicit likelihood, impact, uncertainty, and evidence so limited effort addresses the greatest user and business harm when asked for risk-based testing, regression prioritization, test scope reduction, or a risk register for a change or release.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: strategy
---

# Risk-Based Testing

Make test prioritization transparent, revisable, and connected to observable harm rather than test counts or intuition alone.

## When to Use

- Allocating limited testing time across features, releases, platforms, or regression candidates.
- Responding to “risk-based testing”, “prioritize these tests”, or “what can we safely defer?”.
- Assessing changes with uneven financial, safety, privacy, operational, or reputational consequences.
- Choosing exploratory charters, automation depth, nonfunctional checks, or release evidence.
- Reassessing priorities after failures, incidents, scope changes, or new production signals.

## Inputs

- Change scope, architecture, user journeys, requirements, and decision deadline.
- Business impact knowledge, usage patterns, service obligations, and affected stakeholders.
- Incident history, defect clusters, support trends, production telemetry, and previous test evidence.
- Existing test inventory, coverage map, environment constraints, and available timebox.
- Risk appetite, regulatory obligations, rollback options, and detection or recovery controls.
- Confidence and freshness of each evidence source.

## Workflow

1. State the decision, scope, time budget, and risk horizon for the current change or release.
2. Write risk statements as cause, possible event, and affected user or business outcome.
3. Group duplicate failure modes while preserving distinct impacts, affected populations, and controls.
4. Rate likelihood and impact on published scales, adding uncertainty and rationale from named evidence.
5. Consider detectability, exposure, reversibility, and existing controls as explicit modifiers rather than hidden adjustments.
6. Select treatments across design review, focused checks, exploration, monitoring, rollout controls, or acceptance.
7. Allocate effort to highest-priority risks, then inspect lower-ranked items for cheap high-value signals.
8. Record proposed tests separately from authored and executed checks, preserving failed, skipped, blocked, and unrun states.
9. Calculate residual risk from remaining exposure and actual evidence rather than from planned activity.
10. Review ratings with stakeholders and re-rank when assumptions, controls, or observed results change.

## Output

- A dated risk register with statements, ratings, rationale, uncertainty, affected users, and owners.
- A prioritized treatment map linking risks to existing or proposed test and non-test controls.
- A timeboxed test allocation with explicit deferrals, assumptions, and revisit triggers.
- An evidence ledger and residual-risk summary based on current executed results.
- Escalation items requiring product, operations, security, or release-owner decisions.

## Verification

- Check that every rating cites evidence or clearly identifies expert judgment and uncertainty.
- Test whether similar risks receive similar ratings and reconcile meaningful differences.
- Trace high-impact risks to a treatment, named owner, and residual-risk decision.
- Confirm deferrals state the exposed behavior and the observation that would reverse the decision.
- Separate treatment completion from test execution and from demonstrated risk reduction.
- Run a short calibration exercise using a past incident or known defect to reveal scoring blind spots.

## References

- [guide](references/guide.md)

## Related Skills

- test-strategy
- test-planning
- exploratory-testing
- coverage-analysis
- release-readiness
- quality-postmortem

## Anti-Patterns

- DO NOT use precise-looking numeric totals to hide unsupported ratings.
- MUST NOT equate many low-value tests with treatment of a high-impact risk.
- NEVER call residual risk low because planned tests have no execution evidence.
- DO NOT silently remove inconvenient risks from the register after re-planning.
- MUST NOT treat failed, skipped, blocked, and unrun checks as equivalent evidence.
