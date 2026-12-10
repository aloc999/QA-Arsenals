# Chaos Testing Guide

Use only with written authorization in an isolated lab or approved non-production environment. Templates and pseudo-code are illustrative and unrun; actual faults require project-specific review.

## Authorized Experiment Manifest

```yaml
experiment_id: "chaos-<change>-<run>"
authorization:
  approver: "<named approver>"
  reference: "<written approval>"
  environment: "<exact isolated lab or approved non-production environment>"
  window: "<start and end with timezone>"
  allowed_faults: ["<one approved fault class>"]
  participants: ["<operator>", "<service owner>", "<incident contact>"]
hypothesis: >-
  If <one owned dependency> experiences <bounded fault>, then <synthetic journey>
  maintains <observable behavior> and recovers within <project threshold>.
target:
  selector: "<exact labels including environment and experiment owner>"
  expected_inventory: ["<one pre-identified resource ID>"]
  max_targets: 1
fault:
  type: "<latency | process termination | approved fault>"
  intensity: "<minimum approved value>"
  duration_seconds: 30
  retries: 0
traffic:
  kind: synthetic
  max_sessions: 1
  data_marker: "chaos-<change>-<run>"
limits:
  max_error_budget: "<approved small budget>"
  max_cost: "<approved budget>"
  hard_stop_seconds: 120
rollback:
  disarm: "<existing fault-removal procedure>"
  restore: "<configuration and service restoration>"
  reconcile: "<owned data validation>"
  owner: "<named operator>"
```

All durations and counts are placeholders requiring local approval.

## Preflight Gate

- [ ] Approval exactly matches environment, target IDs, fault, intensity, and window.
- [ ] Resource inventory proves the selector resolves to one owned target.
- [ ] Synthetic traffic and data carry the experiment marker.
- [ ] Baseline is healthy and comparison queries return current data.
- [ ] Dashboards show target, user journey, saturation, and dependency health.
- [ ] Named operators can abort independently of the experiment controller.
- [ ] Fault disarm and rollback credentials are available to the named operator.
- [ ] A no-op or dry run validated controller and rollback control paths.
- [ ] Communication channel, start announcement, and escalation route are active.
- [ ] Existing incidents or unrelated degradation have been resolved or excluded by the approver.

## Abort and Rollback Matrix

| Signal | Threshold / condition | Immediate action | Recovery evidence |
|---|---|---|---|
| Wrong target | Any out-of-scope resource affected | Disarm fault and stop traffic | Corrected full resource inventory |
| Monitoring loss | Required telemetry stale beyond approved limit | Abort through independent control path | Telemetry and steady-state restored |
| Journey breach | Synthetic success or latency exceeds approved limit | Abort and invoke service recovery | Synthetic journey passes baseline checks |
| Data invariant | Any unexpected owned-data mismatch | Stop writes, disarm, reconcile | Schema and record reconciliation |
| External effect | Any unapproved third-party or shared-system signal | Disarm and escalate | External effect contained and owner notified |
| Rollback fault | Restoration command fails or times out | Escalate to service owner | Manual restoration inventory |
| Operator decision | Any named operator calls stop | Immediate disarm | Operator-confirmed recovery |
| Time limit | Hard stop reached | Automatic disarm | No active fault rules remain |

## Observation Timeline

| Window | Start / end | Fault state | Synthetic success | Latency | Saturation | Invariants | Artifact |
|---|---|---|---|---|---|---|---|
| Baseline | `<times>` | absent | `<observed>` | `<observed>` | `<observed>` | `<observed>` | `<queries>` |
| No-op | `<times>` | dry run | `<observed>` | `<observed>` | `<observed>` | `<observed>` | `<control log>` |
| Injection | `<times>` | active | `<observed>` | `<observed>` | `<observed>` | `<observed>` | `<trace>` |
| Abort / planned stop | `<times>` | removing | `<observed>` | `<observed>` | `<observed>` | `<observed>` | `<action log>` |
| Recovery | `<times>` | absent | `<observed>` | `<observed>` | `<observed>` | `<observed>` | `<inventory>` |

Record metric definitions, query windows, missing samples, and deployments occurring during the experiment. Missing telemetry makes affected conclusions inconclusive.

## Safety-First Controller Skeleton

```python
# Pseudo-Python: adapters and project controls must be implemented and reviewed.
def run(ctx):
    ctx.authorization.require_exact_match(ctx.manifest)
    targets = ctx.inventory.resolve(ctx.manifest.target.selector)
    ctx.safety.require_owned_targets(targets, expected=ctx.manifest.target.expected_inventory)
    ctx.safety.require(targets.count == 1)
    ctx.safety.require(ctx.monitor.is_healthy())
    ctx.safety.require(ctx.rollback.dry_run_succeeded())

    with ctx.abort_monitor(watch=["targets", "telemetry", "journey", "data", "deadline"]):
        fault = ctx.faults.prepare(targets=targets, intensity="approved-minimum")
        try:
            ctx.announce.start()
            fault.arm(timeout=ctx.manifest.limits.hard_stop_seconds)
            ctx.observe.until_planned_stop_or_abort()
        finally:
            fault.disarm()
            ctx.rollback.restore()
            ctx.rollback.reconcile_owned_data()
            ctx.inventory.require_no_active_faults(ctx.manifest.experiment_id)
```

The independent abort monitor and `finally` recovery path are conceptual requirements, not proof that a real adapter is safe. Preflight and observed recovery remain necessary for every implementation.

## Experiment Evidence Ledger

| Step | State | Outcome | Evidence | Reason / consequence |
|---|---|---|---|---|
| Authorization check | executed | passed | `<approval and scope comparison>` | exact scope only |
| Baseline capture | executed | failed | `<metric snapshot>` | injection held |
| No-op control path | executed | passed | `<dry-run log>` | no fault injected |
| Fault injection | blocked | blocked | `<preflight result>` | baseline unhealthy |
| Larger radius trial | proposed | not-applicable | `<follow-up manifest>` | separate approval needed |
| Rollback drill | authored | unrun | `<procedure>` | awaiting approved window |
| Monitoring branch | skipped | skipped | `<approved scope>` | fault class excluded |
| Fault inventory cleanup | proposed | not-applicable | `<inventory query>` | injection not started |

Keep proposed, authored, unrun, executed, passed, failed, skipped, and blocked explicit. A dry run supports control-path evidence only; it is not evidence of fault tolerance.

## Findings and Closeout Template

```text
Hypothesis: <statement>
Decision: supported | contradicted | inconclusive
Authorization and actual scope: <reference and observed target inventory>
Impact: <synthetic user and system observations with windows>
Abort: <planned stop or signal, actor, timestamp>
Recovery: <fault disarm, restoration, steady-state and data evidence>
Detection: <alerts observed, delayed, missing, or not applicable>
Unexpected effects: <observed effects or none in measured scope>
Remediation: <owned actions with due milestones>
Follow-up: <separately approved experiment or regression test>
Residual uncertainty: <traffic, dependencies, metrics, and scale not exercised>
```
