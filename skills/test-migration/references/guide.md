# Test Migration Guide

Use a charter and parity table to keep migration accountable. Examples below are illustrative and unrun until connected to a real project.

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

## Migration Charter and Parity Record

Adapt commands to the installed source and target versions.

```markdown
# Test migration: [source] → [target]
Source version: [installed]
Target version: [installed]
Scope: [repository/feature]
Charter owner: [name]
Review cadence: [date]

## Success criteria
- [ ] Migrated slice runs on CI with required artifacts.
- [ ] Behavioral coverage parity for mapped requirements.
- [ ] Runtime and flakiness within agreed limits.
- [ ] Reporting and diagnostics support triage.
- [ ] Source retirement criteria documented.

## Pilot slice
| Source test | Behavior/risk | Migrated path | Oracle preserved? | Source result | Target result | Notes |
|---|---|---|---|---|---|---|
| [path] | [requirement] | [path] | [yes/no/review] | [run] | [run] | [idiom change] |

## Idiom mapping
| Source pattern | Target pattern | Rationale |
|---|---|---|
| [setup hook] | [fixture/provider] | [isolation benefit] |
| [sleep/retry] | [auto-wait or explicit state] | [deterministic synchronization] |
| [global state] | [per-test context] | [parallel safety] |
| [snapshot] | [target snapshot + inspection] | [review discipline] |

## Parity evidence
| Metric | Source | Target | Measurement method |
|---|---|---|---|
| Requirements mapped | [count] | [count] | [traceability link] |
| Runtime | [time] | [time] | [same runner settings] |
| Failure rate | [value] | [value] | [period and runs] |
| Flaky rate | [value] | [value] | [period and runs] |
| Defects caught | [list] | [list] | [history] |

## Retirement
| Source item | Confidence evidence | Review approval | Removed date | Historical value |
|---|---|---|---|---|
| [path] | [parity runs] | [owner/date] | [date] | [defects caught] |
```

## Execution Checklist

- [ ] Migrate a representative slice before broad rollout.
- [ ] Preserve oracles and inspect new snapshots.
- [ ] Run both suites against the same revision.
- [ ] Measure flakiness across multiple runs.
- [ ] Migrate by feature directory for reviewability.
- [ ] Retire source tests only after parity evidence.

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

- [ ] Charter records target version and criteria.
- [ ] Pilot includes setup, async, mocking, and reporting.
- [ ] Parity table has same-revision evidence.
- [ ] Runtime and flakiness measured over repeats.
- [ ] Source retirement has owner approval.
- [ ] Historical defect value is noted.
