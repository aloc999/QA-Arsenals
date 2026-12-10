# QA Start Guide

These templates initiate work without presuming a new project or a particular automation stack. Bracketed entries are placeholders, and the sample below is illustrative rather than an executed engagement.

## Session Charter

```markdown
# QA session charter
Date/time: [timestamp]
Requester and decision owner: [names/roles]
Objective: [quality question in one sentence]
Decision supported: [design / release / diagnosis / improvement]
In scope: [change, product surfaces, environments]
Out of scope: [explicit exclusions]
Timebox: [start/end or effort cap]
Existing assets: [context, plans, suites, reports + revisions]
Permissions:
- Source changes: [permitted/review required/not included]
- Local execution: [scope]
- Shared environments and service calls: [scope]
- Test data creation and cleanup: [scope]
- Evidence storage and retention: [location and restrictions]
Deliverables: [brief, notes, findings, proposed tests, executed report]
Completion condition: [decision enabled or uncertainty reduced]
Next review: [owner + trigger]
```

## First 45 Minutes

| Minutes | Action | Tangible result |
|---|---|---|
| 0–5 | Confirm objective, decision, scope, and timebox | Draft charter |
| 5–10 | Read local instructions and locate existing QA assets | Source list |
| 10–15 | Establish execution and data permissions | Permission record |
| 15–20 | Identify project phase and highest uncertainty | Ranked uncertainty |
| 20–30 | Define one small investigation and success signal | Proposed check |
| 30–40 | Perform the agreed investigation or document its blocker | Evidence entry |
| 40–45 | Review evidence and select next skill | Handoff packet |

Adjust the timings to the engagement. A blocked investigation still produces useful evidence when the missing precondition and owner are precise.

## Project-State Signals

| Signal | Likely working mode | Useful first move |
|---|---|---|
| Unclear architecture or assets | Discovery | Build focused qa-context brief |
| Defined feature with acceptance criteria | Active delivery | Expose risk and testability questions |
| Many failures near release | Stabilization | Preserve failure evidence and triage by impact |
| Release decision pending | Release | Check required evidence and residual risk |
| Recent incident with unclear recurrence | Incident learning | Reproduce safely and inspect detection gaps |
| Stable product with aging suite | Maintenance | Review value, reliability, and coverage signals |

These signals guide a first step; they are not maturity scores.

## Initial Evidence Ledger

| ID | Item | Origin | State | Evidence or reason | Next condition |
|---|---|---|---|---|---|
| E01 | [existing suite/report] | [path/URL] | unrun | [no current execution] | [approval/environment] |
| E02 | [new check] | [session proposal] | proposed | [charter reference] | [review/risk approval] |
| E03 | [authored procedure] | [artifact path] | authored | [revision] | [execution slot] |
| E04 | [executed check] | [command/procedure] | executed → passed | [output + revision + env] | [decision] |
| E05 | [executed check] | [command/procedure] | executed → failed | [failure artifact] | [triage] |
| E06 | [planned check] | [plan ID] | skipped | [deliberate rationale] | [revisit trigger] |
| E07 | [planned check] | [plan ID] | blocked | [specific precondition] | [owner/unblock] |

Passed and failed qualify an executed result. Authored means an artifact exists, not that it works. Proposed means it remains a candidate.

## First-Action Selector

Ask these questions in order:

1. Is the desired decision clear? If not, write and confirm the charter.
2. Is the current system and its QA setup understood enough to act? If not, use qa-context.
3. Is the appropriate specialist activity clear? If not, use qa-router.
4. Is the highest uncertainty tied to business harm? If yes, frame it with risk-based-testing.
5. Is a defined feature or release awaiting coordination? If yes, use test-planning.
6. Is an observed failure the main concern? If yes, preserve its evidence and route to bug-reproduction or bug-triage.

Select one primary action. Add a secondary action only when it resolves a dependency for the first.

## Illustrative Kickoff

**Request:** “Start QA for our existing checkout service before Friday’s release.”

**Charter draft:** Assess the agreed checkout change set for release-relevant risks by Thursday noon, using the current API and UI suites plus one focused exploratory session. Production changes and real payment instruments are outside the stated boundary until separately approved.

**First investigation:** Trace the changed discount path to existing tests and current CI reports. The check remains proposed until its commands and access are agreed. A stored CI report is labeled historical evidence, not a new execution.

**Possible handoffs:** qa-context if ownership and test entry points are unclear; risk-based-testing if several changed flows compete for the available time; test-planning if scope and responsibilities are already settled.

This example demonstrates routing and evidence language only; it makes no claim about actual checkout behavior or test results.

## Kickoff Exit Checklist

- [ ] Objective and business decision are explicit.
- [ ] Existing project conventions and current artifacts are cited.
- [ ] Permissions and sensitive-data limits are recorded.
- [ ] First action is small, purposeful, and has a stopping condition.
- [ ] Every result has an accurate evidence state.
- [ ] Failed, skipped, and blocked work have separate reasons.
- [ ] Next skill, owner, required inputs, and review trigger are named.
