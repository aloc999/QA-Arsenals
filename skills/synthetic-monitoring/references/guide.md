# Synthetic Monitoring Guide

Each probe should answer a named operational question and have a clear owner. Examples below are illustrative and unrun until connected to a real project.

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

## Synthetic Probe Specification

Use the monitoring platform’s native syntax; this contract is runner-agnostic.

```yaml
probe:
  id: "SYN-[number]"
  question: "Can an authorized customer complete [journey] from [region]?"
  owner: "[team/channel]"
  environment: "[production health path or authorized smoke environment]"
  criticality: "[P1/P2]"
  runbook: "[link]"

schedule:
  frequency: "[minutes]"
  regions: ["[region-one]", "[region-two]"]
  timeout_seconds: "[value]"
  retries: "[count]"
  backoff: "[policy]"
  maintenance_window: "[silence policy]"

journey:
  identity: "synthetic-account-[region]"
  steps:
    - "load [entry URL]"
    - "authenticate with secret reference"
    - "complete [core action] with synthetic record"
    - "assert [user-visible outcome]"
  data:
    record_prefix: "synthetic-[run-date]"
    cleanup: "[reset/delete policy]"

thresholds:
  availability: "[percentage over window]"
  latency_p95: "[milliseconds]"
  error_signature: "[expected failure classification]"

alert:
  condition: "[threshold breach or repeated failure]"
  severity: "[level]"
  notify: "[channel]"
  evidence_required: ["status", "duration", "region", "artifact"]
  suppress_when: "[known maintenance or dependency incident]"

validation:
  healthy_run: "[date and result]"
  controlled_failure: "[method and observed alert]"
  false_positive_review: "[last review date]"
```

## Execution Checklist

- [ ] Prefer one reliable critical path over many redundant shallow checks.
- [ ] Name synthetic accounts with run and region identifiers.
- [ ] Assert user-visible outcomes, not only HTTP status.
- [ ] Use secrets references and redact authentication evidence.
- [ ] Separate dependency outages from application failures in alert text.
- [ ] Schedule probes away from batch or deploy noise where possible.
- [ ] Validate alert delivery with a controlled failure.
- [ ] Review probe value and cost quarterly.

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

- [ ] Each probe has an owner, runbook, and criticality.
- [ ] Failure was tested, not assumed from a passing run.
- [ ] Thresholds derive from SLO or observed baseline.
- [ ] Synthetic records have cleanup ownership.
- [ ] Evidence is sufficient to start diagnosis.
- [ ] Alert routing was verified or remains marked unrun.
