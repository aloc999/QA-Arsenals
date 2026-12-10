---
name: release-readiness
description: Assesses go/no-go readiness with requirement traceability, gate evidence, defect risk, rollback criteria, staged rollout plans, and sign-off. Use when asked for release readiness, go/no-go, release checklist, or deployment confidence.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: process
---

# Release Readiness

Turn scattered test and operations evidence into a transparent release decision with explicit residual risks and rollback ownership.

## When to Use

- A release or migration needs a go/no-go decision.
- A release checklist needs current, evidence-backed status.
- A release candidate fails a gate and needs disposition.
- A staged rollout requires entry and exit criteria.
- A stakeholder asks what is tested and what remains unknown.

## Inputs

- Release scope, candidate revision, environments, and `.agents/qa-context.md` when present.
- Requirements, acceptance criteria, risk matrix, and change list.
- Gate results across unit, integration, API, E2E, visual, performance, security, accessibility, and compliance.
- Open defects with severity, user impact, workarounds, and owners.
- Rollback, migration, feature-flag, backup, and communication plans.
- Observability, support, on-call, and customer communication readiness.

## Workflow

1. Confirm release scope, exact candidate revision, target environments, and decision deadline.
2. Map in-scope requirements and risks to current evidence, not to historical reports from other revisions.
3. Collect each required gate result with run time, environment, revision, and pass/fail/skipped/blocked state.
4. Review open defects by user impact, affected journey, workaround, and exposure in the initial rollout cohort.
5. Verify migration forward, rollback or forward-recovery, configuration, and feature-flag behavior at the exact candidate.
6. Check performance, security, accessibility, and compliance gates required by the risk matrix and contracts.
7. Confirm observability dashboards, alerts, synthetic probes, and support runbooks are ready for the change.
8. Assess rollback triggers, blast radius, data compatibility, and communication plan with named owners.
9. Produce a go/no-go recommendation with residual risks, explicit unknowns, and required conditions.
10. After the decision, record actual rollout evidence and compare it with the readiness assumptions.

## Output

- A release evidence table mapped to scope and candidate revision.
- Go/no-go recommendation with conditions, residual risks, and named owners.
- Rollback and migration verification results.
- Initial-rollout monitoring and support checklist.
- A post-release comparison of assumptions against observed behavior.

## Verification

- Confirm every cited result uses the release candidate and intended environment.
- Separate passed, failed, skipped, blocked, and unrun gates.
- Verify rollback compatibility and trigger ownership.
- Check that high-risk defects have explicit disposition and customer communication where needed.
- Confirm monitoring can detect the change and rollback effect.
- Avoid a generic green checklist without revision-specific evidence.

## References

- [Practical templates and field checklist](references/guide.md)

## Related Skills

- test-strategy
- test-planning
- risk-based-testing
- ci-cd-testing
- production-testing

## Anti-Patterns

- DO NOT mark readiness green from a different revision or environment.
- MUST NOT merge skipped and blocked checks into an apparently passed count.
- NEVER release without a named rollback owner and verified trigger.
- DO NOT hide known customer-impacting defects behind a workaround statement.
- MUST NOT treat a checklist as a substitute for evidence.
