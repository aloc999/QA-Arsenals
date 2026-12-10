---
name: synthetic-monitoring
description: Designs scheduled probes for critical journeys with alert thresholds, SLA tracking, safe synthetic data, and actionable failure diagnostics. Use when asked about synthetic monitoring, uptime checks, scheduled browser probes, or post-deploy validation.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: production
---

# Synthetic Monitoring

Continuously exercise authorized critical paths with bounded synthetic traffic and turn probe failures into trustworthy alerts.

## When to Use

- A critical user journey needs scheduled post-deploy validation.
- An SLO needs synthetic availability or latency evidence.
- A new environment or region needs continuous health checks.
- A monitoring alert is noisy and needs better failure evidence.
- A deployment requires automatic verification after rollout.

## Inputs

- Critical journeys, SLOs, alert policies, and `.agents/qa-context.md` when present.
- Environments, regions, expected maintenance windows, and probe authorization.
- Synthetic accounts, test products, secrets management, and cleanup rules.
- Existing runner, CI schedule, monitoring platform, and notification integrations.
- Baseline latency, acceptable thresholds, retry policy, and escalation owners.
- Privacy, rate, and data-retention constraints.

## Workflow

1. Choose the smallest set of journeys whose failure would require immediate human action.
2. Define probe purpose, environment, region, frequency, timeout, retry policy, and ownership for each journey.
3. Use synthetic accounts and records that are identifiable and safe to reset or delete.
4. Build probes through public entry points or a dedicated health path, avoiding deep private-data assertions.
5. Capture timing, status, screenshots, traces, and response summaries needed to diagnose a failure.
6. Set thresholds from observed baselines and SLOs rather than arbitrary single-request values.
7. Configure alerts with owner, severity, escalation, maintenance windows, and clear runbook links.
8. Schedule probes across regions and validate they run at the intended frequency.
9. Test failure behavior in a controlled maintenance window and verify the alert reaches the owner.
10. Review signal value monthly; remove probes that no longer protect a decision and document retained exceptions.

## Output

- A probe inventory with journey, schedule, threshold, owner, and purpose.
- Executable probes with synthetic data, redaction, and bounded retries.
- Alert rules linked to runbooks and escalation paths.
- Baseline and threshold evidence plus failure-validation records.
- A maintenance list of noisy, redundant, or unexecuted probes.

## Verification

- Confirm probes use synthetic identities and authorized environments.
- Validate failure detection with a controlled fault, not only a successful run.
- Check that alert evidence distinguishes product failure from runner or network failure.
- Verify thresholds relate to SLOs and observed variance.
- Ensure secrets are stored through the approved mechanism and redacted from logs.
- Confirm failed probes create actionable notifications with owner and runbook.

## References

- [Practical templates and field checklist](references/guide.md)

## Related Skills

- production-testing
- performance-testing
- ci-cd-testing
- release-readiness
- observability-testing

## Anti-Patterns

- DO NOT probe private customer data or perform unauthorized production mutations.
- MUST NOT create high-frequency traffic that affects real users or provider limits.
- NEVER alert every probe failure without runbook, owner, or severity distinction.
- DO NOT treat one successful probe as proof of end-to-end business correctness.
- MUST NOT store production credentials in probe source code or screenshots.
