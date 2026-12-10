---
name: chaos-testing
description: Plans and evaluates authorized, bounded resilience experiments when users say "plan a chaos experiment", "test dependency latency recovery", or "run a safe game day with abort and rollback criteria".
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: advanced
---
# Chaos Testing

Test resilience hypotheses in a safe, explicitly authorized environment with a bounded blast radius, continuous abort conditions, and rehearsed rollback.

## When to Use

- A team requests a chaos engineering experiment or resilience game day.
- Retry, timeout, failover, degradation, or recovery behavior needs empirical validation.
- Dependency latency, process loss, resource pressure, or network faults are in scope.
- A previous incident needs a controlled recurrence hypothesis.
- Recovery automation and observability need a supervised drill.
- Existing experiment results need blast-radius and evidence review.

## Inputs

- Written authorization naming environment, resources, fault types, window, and approvers.
- Safe isolated lab or approved non-production environment and ownership inventory.
- Architecture, steady-state metrics, user journeys, and resilience hypothesis.
- Monitoring, alerts, logs, traces, synthetic checks, and incident contacts.
- Exact target selector, maximum affected resources, duration, rate, and cost bounds.
- Fault removal, service restoration, data recovery, and escalation procedures.

## Workflow

1. **Confirm authorization.** Record approver, exact environment, permitted fault classes, target labels, execution window, participants, and communication channel. Keep broader production or shared-system work outside the experiment unless separately authorized.
2. **Choose a safe environment.** Prefer an isolated lab or approved non-production stack with synthetic traffic and owned data. Verify that target selectors cannot resolve to unrelated or shared resources.
3. **Define the hypothesis.** Write a falsifiable statement linking one fault to an expected user or system response, recovery time, and preserved invariant.
4. **Measure steady state.** Capture baseline request success, latency, saturation, queue depth, data correctness, and synthetic journey results over a defined window. Save comparison queries and revision identifiers.
5. **Bound the blast radius.** Start with one owned target, minimal fault intensity, short duration, capped traffic, and a fixed experiment ID. Define maximum targets, affected sessions, retries, and spend.
6. **Set abort criteria.** Include wrong target detection, monitoring loss, unexpected external effects, breach of user or data thresholds, rollback failure, operator concern, or experiment timeout. Give abort authority to named operators.
7. **Prepare and rehearse rollback.** Document fault disarm, configuration restoration, process recovery, traffic restoration, and data reconciliation. Validate access and run a harmless dry run of control-plane steps where supported.
8. **Preflight the system.** Verify environment health, baseline stability, alerts, dashboards, backups where relevant, cleanup access, and participant readiness. Resolve pre-existing failures before interpreting experiment results.
9. **Execute progressively.** Announce start, validate dry-run or no-op behavior, inject the smallest approved fault, observe continuously, and stop at the planned duration or first abort signal. Record every control action.
10. **Recover and verify.** Remove the fault, execute rollback, confirm resource inventory and configuration, measure return to steady state, and reconcile owned test data. Escalate any persistent anomaly through the agreed channel.
11. **Analyze evidence.** Compare baseline, injection, and recovery windows. Distinguish supported hypotheses, unexpected resilience, detection gaps, and inconclusive observations.
12. **Convert learning into action.** File owned remediation or regression checks, preserve the experiment record, and plan any larger radius as a separately approved follow-up.

## Output

- Authorized experiment manifest with hypothesis, target selector, limits, and approvers.
- Baseline, fault, abort, rollback, and recovery timelines with linked telemetry.
- Observed impact, invariant results, monitoring gaps, and owned remediation actions.
- Final resource, configuration, and data restoration inventory.
- Evidence ledger separating proposed, authored, unrun, executed, passed, failed, skipped, and blocked steps with reasons.

## Verification

- Written authorization matches the exact environment, fault, targets, and window.
- Selectors resolve only to owned in-scope resources immediately before injection.
- Blast-radius limits and named abort operators are active and understandable.
- Rollback access and procedures were checked before fault injection.
- Baseline and experiment windows use comparable metrics and traffic.
- Monitoring loss or threshold breach triggers the recorded abort path.
- Fault removal, configuration restoration, and data reconciliation have evidence.
- Inconclusive experiments remain inconclusive rather than becoming resilience proof.
- Any expanded experiment receives separate scope review and authorization.

## References

- [Guide: experiment manifest, abort matrix, and safe controller skeleton](references/guide.md)

## Related Skills

- `test-environments`
- `observability-testing`
- `performance-testing`
- `test-reliability`
- `production-testing`
- `release-readiness`
- `quality-postmortem`

## Anti-Patterns

- DO NOT run a fault without written authorization for its exact environment and targets.
- DO NOT begin with shared production systems, multiple targets, or maximum fault intensity.
- NEVER inject a fault without active monitoring, named abort authority, and tested rollback access.
- MUST NOT continue after monitoring loss, wrong-target detection, or an abort-threshold breach.
- DO NOT infer resilience from a system that was already unhealthy at baseline.
- MUST NOT leave fault rules, altered configuration, or damaged data without recovery evidence.
- DO NOT expand blast radius during an active experiment.
