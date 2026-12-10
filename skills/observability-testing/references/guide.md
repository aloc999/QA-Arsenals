# Observability-Driven Testing Guide

Use this worksheet to move from one production signal to a durable, privacy-safe test. Examples below are illustrative and unrun until connected to a real project.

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

## Telemetry-to-Test Worksheet

Adapt attribute names to the installed OpenTelemetry semantic conventions.

```yaml
signal:
  source: "[trace/log/metric]"
  environment: "[production or staging]"
  window: "[start/end]"
  incident_or_error_group: "[identifier]"
  user_impact: "[aggregate description]"

observed_path:
  entry: "[service and operation]"
  span_tree: "[parent -> child structure]"
  dependencies: "[services/queues/databases]"
  failure_point: "[span or operation]"
  status_or_error: "[observed value]"
  latency_or_count: "[observed value]"

reproduction:
  environment: "[local/staging]"
  synthetic_input: "[shape, not real payload]"
  expected_failure: "[observable outcome]"
  pre_fix_result: "[reproduced / not reproduced / unrun]"

test:
  level: "[unit/integration/API/E2E]"
  assertion:
    - "outcome: [user-visible contract]"
    - "span: [operation exists with parent relationship]"
    - "attributes: [service, status, key identifiers]"
    - "metric/log: [correlation requirement]"
  data_redaction:
    - "no raw customer identifiers"
    - "no tokens or message bodies"

instrumentation_review:
  missing_attributes: "[list or none]"
  sampling_effect: "[expected visibility]"
  retention_limit: "[window]"

verification:
  detects_fault: "[evidence]"
  healthy_control: "[evidence]"
  ci_location: "[suite and trigger]"
```

## Execution Checklist

- [ ] Start from one error group with a clear owner.
- [ ] Rebuild the span hierarchy before choosing assertions.
- [ ] Use synthetic payloads with the same shape and cardinality.
- [ ] Check parent context and status, not only span existence.
- [ ] Verify correlation IDs propagate across queue boundaries.
- [ ] Test telemetry absence and sensitive-data leakage deliberately.
- [ ] Keep sampling limitations beside pass/fail claims.
- [ ] Retire the test only when its failure mode is covered elsewhere.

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

- [ ] Source signal and window are recorded.
- [ ] Failure is reproduced or explicitly marked unrun.
- [ ] Trace assertions include relationships and statuses.
- [ ] Examples contain no sensitive customer data.
- [ ] Fault-detection and healthy-control evidence exist.
- [ ] Instrumentation gaps are routed to the owning team.
