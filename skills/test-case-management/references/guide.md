# Test Case Management Guide

This template balances tracker portability with enough detail for consistent execution. Examples below are illustrative and unrun until connected to a real project.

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

## Manual Test Case Template

Adapt custom fields to the tracker. Keep each step independently observable.

```markdown
# [Component] [condition] [expected outcome]
Case ID: [tracker ID]
Requirement: [requirement/story link]
Risk: [high/medium/low and rationale]
Platforms: [list]
Owner: [name]
Automation: [automated by ID / manual-only / candidate]
Last reviewed: [date]

## Prerequisites
- Account/role: [synthetic role]
- Data state: [reference shared dataset or creation steps]
- Configuration: [flags, locale, permissions]
- Environment: [type and expected version class]

## Steps
| # | Action | Input/data | Expected observable result | Evidence |
|---|---|---|---|---|
| 1 | [action] | [input] | [user-visible result] | [artifact type] |
| 2 | [action] | [input] | [user-visible result] | [artifact type] |
| 3 | [boundary action] | [input] | [user-visible result] | [artifact type] |

## Negative/boundary cases
| ID | Condition | Expected result | Link |
|---|---|---|---|
| [case]-N1 | [invalid input] | [handled outcome] | [link] |
| [case]-N2 | [permission denied] | [handled outcome] | [link] |

## Execution record
| Date | Runner | Environment/revision | Result | Evidence | Defect |
|---|---|---|---|---|---|
| [date] | [name] | [revision] | passed/failed/skipped/blocked | [artifact] | [ID or none] |

## Maintenance notes
- Reusable setup: [shared case/fixture]
- Related automated check: [suite/name]
- Archive reason: [if archived]
- Review trigger: [requirement/UI/platform change]
```

## Execution Checklist

- [ ] Write expected results as user-visible outcomes.
- [ ] Reference shared setup instead of duplicating it.
- [ ] Add boundary cases for inputs, permissions, and states.
- [ ] Record environment and revision with each execution.
- [ ] Link automation coverage and manual rationale.
- [ ] Review cases when the requirement changes.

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

- [ ] Each case maps to a requirement and risk.
- [ ] Steps have observable expected results.
- [ ] Import sample validated before bulk action.
- [ ] Execution states are distinct.
- [ ] Automation overlap is documented.
- [ ] No sensitive data is embedded.
