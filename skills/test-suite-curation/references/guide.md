# Test Suite Curation Guide

This worksheet supports a defensible suite decision for each test or cluster. Examples below are illustrative and unrun until connected to a real project.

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

## Suite Curation Decision Record

Work on clusters when many tests share setup and risk.

```markdown
# Suite curation: [suite]
Decision: [reduce runtime / improve trust / migrate scope]
Baseline runtime: [minutes/seconds on runner type]
Baseline failure profile: [period and counts]

## Inventory snapshot
| Cluster/test | Level | Owner | Runtime | Requirement/risk | Failure history | Tier | Proposed action |
|---|---|---|---|---|---|---|---|
| [ID] | [unit/API/UI] | [owner] | [time] | [requirement] | [defect/flaky/env] | [smoke/core/extended] | [keep/repair/transfer/quarantine/archive] |

## Duplicate analysis
| Cluster | Shared setup | Overlapping assertions | Difference worth keeping | Proposed consolidation |
|---|---|---|---|---|
| [name] | [fixture] | [assertions] | [difference] | [parameterize/merge/archive] |

## Level-transfer candidates
| Current test | Proposed level | New check exists? | Risk still covered | Runtime effect | Evidence |
|---|---|---|---|---|---|
| [ID] | [level] | yes/no | [analysis] | [time] | [run] |

## Failure classification
| Test | Observed pattern | Classification | Evidence | Action |
|---|---|---|---|---|
| [ID] | [pattern] | product defect / flaky / environment / weak oracle | [runs] | [fix/quarantine/repair] |

## Pilot result
- Scope: [suite/folder]
- Runtime before/after: [values]
- Critical failures retained: [list]
- Defects caught in pilot: [list or none]
- Owner review: [date and decision]

## Final decisions
| Test | Decision | Reason | Revisit date | Historical evidence |
|---|---|---|---|---|
| [ID] | [action] | [reason] | [date] | [location] |
```

## Execution Checklist

- [ ] Cluster by setup, risk, and assertion overlap.
- [ ] Transfer risk to a lower level only after the new check runs.
- [ ] Use failure history to choose repair versus quarantine.
- [ ] Measure runtime on the same infrastructure.
- [ ] Archive with reason and evidence rather than silent deletion.
- [ ] Review tiers after major scope changes.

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

- [ ] Every proposed deletion has coverage or accepted-risk rationale.
- [ ] Level transfers have execution evidence.
- [ ] Flaky classifications use observed history.
- [ ] Runtime comparison is documented.
- [ ] Owners reviewed pilot decisions.
- [ ] Historical evidence is retained or referenced.
