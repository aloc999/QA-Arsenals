# Quality Postmortem Guide

Use a causal tree to separate confirmed evidence from hypotheses before choosing actions. Examples below are illustrative and unrun until connected to a real project.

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

## Blameless Postmortem Record

Keep customer and internal-sensitive details redacted where required.

```markdown
# Quality postmortem: [incident/defect ID]
Date: [meeting date]
Facilitator: [name]
Participants: [roles]
Evidence window: [start/end]
Status: [draft/final]

## Impact
- User-visible effect: [aggregate description]
- Scope and duration: [systems/users/window]
- Detection source: [customer/alert/support/test]
- Remediation: [action and time]

## Timeline
| Time | Event | Source | Confidence |
|---|---|---|---|
| [time] | [revision/change] | [link] | high/medium/low |
| [time] | [deployment] | [link] | high/medium/low |
| [time] | [detection] | [link] | high/medium/low |
| [time] | [diagnosis] | [link] | high/medium/low |
| [time] | [fix/rollback] | [link] | high/medium/low |

## Expected vs observed
- Expected: [source-backed behavior]
- Observed: [user-observable behavior]
- Reproduction: [test/link or unrun reason]

## Causal factors
| Layer | Contributing factor | Evidence | Confidence | Type |
|---|---|---|---|---|
| Requirements | [ambiguity] | [link] | [level] | root/contributing |
| Design | [seam/assumption] | [link] | [level] | root/contributing |
| Implementation | [change] | [commit] | [level] | trigger/root |
| Review | [gap] | [record] | [level] | contributing |
| Testing | [missing/oracle] | [suite] | [level] | contributing |
| Monitoring | [missing signal] | [dashboard] | [level] | contributing |
| Process pressure | [constraint] | [source] | [level] | systemic |

## Detection question
- Why did current checks miss it? [specific answer]
- What earlier signal could exist? [candidate]
- Is that signal reliable and observable? [analysis]

## Actions
| Action | Purpose | Owner | Due | Success measure | Verification |
|---|---|---|---|---|---|
| [test/review/alert/design change] | [factor] | [owner] | [date] | [measure] | [fault/control evidence] |

## Follow-through
- Prior action review: [completed/overdue and effectiveness]
- Recurrence check: [date/trigger]
- Record publication: [where and redaction state]
```

## Execution Checklist

- [ ] Begin with user impact and timeline, not code blame.
- [ ] Mark confidence for every causal claim.
- [ ] Look for at least one systemic or design factor.
- [ ] Choose fewer than five high-value actions.
- [ ] Verify each action detects the original failure.
- [ ] Review previous action completion openly.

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

- [ ] Timeline has sources and confidence.
- [ ] Expected behavior is source-backed.
- [ ] Causal layers were considered.
- [ ] Actions have owners, dates, and measures.
- [ ] New control was fault-tested.
- [ ] Sensitive data is redacted.
