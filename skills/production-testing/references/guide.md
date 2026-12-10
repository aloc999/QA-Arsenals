# Production Testing Guide

This worksheet keeps rollout decisions evidence-based and reversible. Examples below are illustrative and unrun until connected to a real project.

## Field Worksheet

```text
Objective: [decision or behavior this work supports]
Scope: [included components and environments]
Revision: [commit, build, or release candidate]
Authorization: [owner, permission, and safety boundary]
Inputs used: [requirements, configuration, data, and reports]
Unknowns: [missing evidence that changes the approach]
Owner: [person or team responsible for follow-up]
Timebox: [start, end, and revisit trigger]
```

## Progressive Rollout Plan

Fill every decision point before enabling production exposure.

```yaml
change:
  id: "PROD-[number]"
  hypothesis: "[expected user or system effect]"
  owner: "[name]"
  rollback_owner: "[name]"
  authorization: "[ticket/link]"
  window: "[start/end with timezone]"

flag:
  name: "[flag key]"
  default: "[off]"
  cohorts: ["[internal]", "[1% synthetic-safe]", "[next authorized cohort]"]
  propagation_delay: "[observed delay]"

baseline:
  metric: "[latency/error/business metric]"
  source: "[dashboard/query]"
  window: "[pre-change period]"
  value: "[observed value]"

exposure_steps:
  - cohort: "[initial]"
    duration: "[duration]"
    success_criteria:
      - "[metric within threshold]"
      - "[critical smoke passes]"
    guardrails:
      - "[error-rate limit]"
      - "[conversion or resource limit]"
    decision: "[proceed / hold / roll back]"

rollback:
  trigger:
    - "[guardrail breach]"
    - "[support signal]"
  action: "[flag off / revert migration / scale back]"
  verification: "[health, metric, and user-journey evidence]"

privacy:
  synthetic_accounts: "[identifiers]"
  telemetry_review: "aggregate only"
  prohibited_access: "customer message or record content"

closure:
  final_exposure: "[percentage]"
  metrics_window: "[post-change period]"
  residual_risks: "[list]"
  cleanup: "[flag/migration record state]"
```

## Execution Checklist

- [ ] Record metrics sources so two reviewers see the same values.
- [ ] Wait through cache and flag propagation before judging results.
- [ ] Use aggregate dashboards for real-user signals.
- [ ] Keep rollback owner contactable for the full window.
- [ ] Test flag-off compatibility before full exposure.
- [ ] Document each hold or abort decision with evidence.
- [ ] Clean up temporary synthetic accounts after closure.
- [ ] Review guardrails after an incident or architecture change.

## Evidence Record

Use one row per check. Attach command, working directory, environment, revision, timestamp, and artifact path for executed work.

| Check | Intended signal | State | Evidence | Next action |
|---|---|---|---|---|
| [identifier] | [behavior or risk] | proposed | [planned command or inspection] | [approval needed] |
| [identifier] | [behavior or risk] | authored / unrun | [file and line] | [run condition] |
| [identifier] | [behavior or risk] | executed / passed | [output and artifact] | [retain or expand] |
| [identifier] | [behavior or risk] | executed / failed | [failure and reproduction] | [triage owner] |
| [identifier] | [behavior or risk] | skipped / blocked | [reason] | [unblock or revisit] |

A retry is another attempt rather than erasure of the original result. Record infrastructure failures separately from product assertion failures.

## Review Checklist

- [ ] Authorization and rollback ownership are recorded.
- [ ] Baselines predate exposure and use comparable windows.
- [ ] Each exposure step has explicit success and abort criteria.
- [ ] Synthetic and real activity are distinguishable.
- [ ] Customer content is accessed only through aggregate metrics.
- [ ] Rollback evidence exists or the step remains marked unrun.
