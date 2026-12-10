# Shift-Left Testing Guide

This template turns a requirement into clarified examples, testability findings, and a small number of enforceable checks. Examples below are illustrative and unrun until connected to a real project.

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

## Feature Testability Review

Keep this short enough to complete before implementation starts.

```markdown
# Feature testability review: [feature]
Decision date: [date]
Participants: [product/engineering/QA]
Source requirement: [link]

## User outcome
- Primary actor: [role]
- Desired outcome: [observable result]
- Out of scope: [explicit exclusions]

## Clarified examples
| ID | Given | When | Then | Level | Owner |
|---|---|---|---|---|---|
| EX-1 | [state] | [action] | [outcome] | [unit/integration/API/UI] | [owner] |
| EX-2 | [boundary] | [action] | [outcome] | [level] | [owner] |

## Open questions
| Question | Decision needed by | Owner | Answer |
|---|---|---|---|
| [question] | [date] | [owner] | [pending/answer] |

## Testability findings
| Concern | Current design | Impact on verification | Recommendation |
|---|---|---|---|
| Observability | [current] | [diagnosis impact] | [change] |
| Data setup | [current] | [isolation impact] | [change] |
| Determinism | [current] | [flakiness risk] | [change] |
| Rollout control | [current] | [production check impact] | [change] |

## Pre-merge checklist
- [ ] Acceptance examples are executable or explicitly deferred.
- [ ] Critical boundary and permission cases are covered at the right level.
- [ ] Test setup is isolated and cleanup is owned.
- [ ] Failure diagnostics point to the behavior, not incidental implementation.
- [ ] Security, privacy, and rollout-sensitive changes receive review.
- [ ] CI gate results are required, not advisory.
```

## Execution Checklist

- [ ] Invite the decision owners before writing tests.
- [ ] Use concrete examples for boundaries and permissions.
- [ ] Prefer the cheapest level that still exercises the risk.
- [ ] Analyze seams and observability before asking for more E2E tests.
- [ ] Keep the PR checklist under one screen.
- [ ] Review gate value after several sprints.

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

- [ ] Acceptance examples are agreed and traceable.
- [ ] Open questions have owners and due dates.
- [ ] Design findings include actionable recommendations.
- [ ] Chosen test levels match the risk.
- [ ] CI gates run and failures are actionable.
- [ ] Escaped-defect baseline is recorded where available.
