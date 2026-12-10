---
name: production-testing
description: Plans authorized production validation with feature flags, canary or progressive rollout, guardrail metrics, smoke tests, and rollback criteria. Use when asked about canary testing, feature-flag validation, production smoke tests, or staged rollout checks.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: production
---

# Production Testing

Validate a controlled change in production while limiting blast radius, preserving user privacy, and keeping rollback continuously available.

## When to Use

- A release or migration needs staged, observable validation in production.
- A feature flag or gradual exposure needs confirmatory checks.
- A critical journey needs a low-volume smoke suite after deployment.
- An incident fix needs verification without broad exposure.
- An existing rollout process needs explicit abort criteria.

## Inputs

- Explicit production authorization, change owner, rollback owner, and `.agents/qa-context.md` when present.
- Feature-flag configuration, exposure cohorts, kill-switch behavior, and propagation delays.
- Deployment topology, health checks, caching, queues, and dependency limits.
- SLOs, guardrail metrics, alert thresholds, dashboards, and baselines.
- Synthetic accounts, permitted production checks, and privacy redaction rules.
- On-call schedule, communication plan, and incident criteria.

## Workflow

1. Confirm written approval, ownership, communication, and the precise change hypothesis.
2. Define target cohort, exposure percentage, duration, and success metrics before enabling exposure.
3. Record pre-change baselines for latency, error rate, conversion, resource use, and critical business metrics.
4. Validate the feature in a lower environment and confirm configuration, flags, and telemetry propagation.
5. Expose to the smallest authorized cohort and verify health, logs, and metrics before increasing exposure.
6. Run authorized smoke checks against synthetic journeys and observe real telemetry without inspecting private content.
7. Compare guardrails with baselines over the agreed window and distinguish normal variance from regression.
8. Test rollback or flag-off behavior on a small cohort when safe, confirming state compatibility and cleanup.
9. Increase exposure only when success and guardrail criteria hold; record each decision and evidence source.
10. Close the change with final metrics, residual risks, cleanup results, and the rollback record.

## Output

- A rollout plan with cohorts, guardrails, decision points, and rollback criteria.
- Baseline and post-change metric comparisons with exact windows.
- Smoke-test results and telemetry evidence with redacted identifiers.
- Flag, migration, and cleanup verification records.
- A change log showing exposure decisions, abort conditions, and owners.

## Verification

- Confirm every check is authorized and avoids access to other users’ private data.
- Verify telemetry appears for the target cohort before interpreting metrics.
- Compare metrics against recorded pre-change baselines.
- Exercise rollback or flag-off where the plan requires it.
- Keep synthetic identifiers distinguishable from customer activity.
- Stop and report when any guardrail crosses its defined threshold.

## References

- [Practical templates and field checklist](references/guide.md)

## Related Skills

- release-readiness
- synthetic-monitoring
- observability-testing
- quality-metrics
- ci-cd-testing

## Anti-Patterns

- DO NOT enable broad production exposure without explicit authorization and rollback readiness.
- MUST NOT inspect, export, or retain customer content while validating telemetry.
- NEVER continue rollout after a guardrail breach or unclear metric source.
- DO NOT treat a passing smoke request as proof of business correctness.
- MUST NOT leave an experimental flag enabled after the validation window.
