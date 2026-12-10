---
name: test-planning
description: Turns a defined feature, change set, or release into an executable test plan with scope, risk-prioritized scenarios, estimates, owners, environments, data, schedule, entry and exit criteria, and evidence tracking when asked to write a test plan, estimate QA effort, or coordinate release testing.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: strategy
---

# Test Planning

Coordinate concrete testing work for a bounded change while preserving the existing strategy and project conventions.

## When to Use

- Planning a feature, sprint, migration, release, hotfix verification, or multi-team change.
- Responding to “write a test plan”, “estimate testing”, or “coordinate release QA”.
- Converting strategy and risk priorities into scheduled activities and named owners.
- Re-planning after scope, requirements, environments, or execution evidence changes.
- Consolidating manual, automated, nonfunctional, and exploratory work into one evidence view.

## Inputs

- Approved change scope, acceptance criteria, design artifacts, and relevant change diff.
- Current test strategy, context brief, risk register, and historical defect signals.
- Existing suites, reusable scenarios, framework conventions, and CI behavior.
- Team capacity, specialist availability, review deadlines, and release windows.
- Environment readiness, test data constraints, service dependencies, and access approvals.
- Required release evidence, compliance obligations, and decision makers.

## Workflow

1. Baseline the plan against a dated requirement and code revision, and name the decision owner.
2. Define in-scope behavior and explicit exclusions with rationale and revisit triggers.
3. Translate acceptance criteria and risks into uniquely identified test scenarios and investigation charters.
4. Reuse existing checks where their intent matches; identify adaptations and genuinely new work separately.
5. Estimate effort as ranges with assumptions for design, implementation, execution, triage, and environment work.
6. Sequence activities around dependencies, feedback speed, available people, and decision deadlines.
7. Assign owners and reviewers, then specify environments, data setup, cleanup, service responses, and evidence storage.
8. Define entry, suspension, resumption, exit, and exception criteria using observable conditions.
9. Track each scenario as proposed, authored, executed, passed, failed, skipped, blocked, or unrun with current evidence.
10. Update scope, estimates, residual risks, and the decision brief when material facts change.

## Output

- A versioned, reviewable test plan with scope, scenario inventory, estimates, schedule, owners, and dependencies.
- A trace from acceptance criteria and risks to existing, adapted, new, and exploratory test activities.
- Environment, data, access, and service-dependency readiness checklist.
- Entry, suspension, resumption, exit, and exception rules plus a decision escalation path.
- A live execution ledger and closing summary that preserve distinct result states and residual risks.

## Verification

- Trace every acceptance criterion and high-priority risk to a planned response or documented exclusion.
- Check estimates include setup, review, triage, and rework rather than execution time alone.
- Confirm owners have capacity and every dependency has a readiness date and escalation owner.
- Validate that selected scenarios fit existing frameworks and avoid unmotivated duplicate layers.
- Reconcile plan counts with the execution ledger and source reports at each status update.
- Ensure failed, skipped, blocked, and unrun scenarios remain visible in the exit assessment.

## References

- [guide](references/guide.md)

## Related Skills

- test-strategy
- risk-based-testing
- exploratory-testing
- test-case-management
- test-environments
- test-data-management
- release-readiness

## Anti-Patterns

- DO NOT turn estimates into commitments without stating assumptions and uncertainty.
- MUST NOT mark a scenario passed because its test code was authored or previously passed elsewhere.
- NEVER hide blocked or deliberately skipped scope to make exit counts look complete.
- DO NOT duplicate an existing scenario at another layer without a distinct risk rationale.
- MUST NOT keep executing an obsolete baseline after requirements or scope materially change.
