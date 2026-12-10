# Release Readiness Guide

Use this template to make the release decision auditable and to keep unknown work visible. Examples below are illustrative and unrun until connected to a real project.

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

## Go/No-Go Evidence Record

One row per gate or risk. Attach the exact run or report for every executed claim.

```markdown
# Release readiness: [release]
Candidate: [commit/build]
Decision date/time: [value]
Decision owner: [name]
Rollback owner: [name]
Environment targets: [list]

## Scope and evidence
| Requirement/risk | Level | Gate | Candidate run state | Evidence | Comment |
|---|---|---|---|---|---|
| [critical flow] | [E2E] | [suite] | executed/passed | [report] | [none] |
| [migration] | [database] | [forward] | executed/passed | [log] | [none] |
| [rollback] | [database] | [recovery] | blocked | [reason] | [condition] |
| [performance] | [load] | [budget] | skipped | [scope rationale] | [revisit] |

## Defect disposition
| ID | Severity | User impact | Affected journey | Workaround | Rollout decision | Owner |
|---|---|---|---|---|---|---|
| [ID] | [S1-S4] | [impact] | [journey] | [yes/no/description] | [release/fix/defer] | [owner] |

## Operational readiness
- [ ] Monitoring dashboard and alerts verified for this change.
- [ ] Synthetic probes updated and validated.
- [ ] Support/runbook updated with known issues.
- [ ] Communication drafted for customer-visible behavior.
- [ ] On-call and escalation contacts confirmed.
- [ ] Rollback trigger, blast radius, and data compatibility reviewed.

## Decision
- Recommendation: [go / conditional go / no-go]
- Conditions: [list or none]
- Residual risks: [risk, owner, monitoring signal]
- Unknowns: [explicit unrun areas]
- Next review trigger: [time or event]

## Post-release comparison
| Assumption | Observed result | Action |
|---|---|---|
| [readiness claim] | [actual rollout evidence] | [none/follow-up] |
```

## Execution Checklist

- [ ] Pin evidence to the exact candidate revision.
- [ ] Ask for the rollback evidence before asking for a date.
- [ ] Review defect impact against the first exposed cohort.
- [ ] Include accessibility, security, and compliance gates when scope requires them.
- [ ] State unrun checks explicitly.
- [ ] Compare rollout observations with readiness claims afterward.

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

- [ ] Each requirement maps to candidate-specific evidence.
- [ ] Gate statuses are distinct and explained.
- [ ] Rollback has a named owner and trigger.
- [ ] Open defects have disposition and owners.
- [ ] Operational monitoring is ready.
- [ ] Post-release follow-up is scheduled where needed.
