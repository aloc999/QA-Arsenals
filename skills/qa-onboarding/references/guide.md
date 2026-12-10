# QA Onboarding Guide

Use this plan to balance context learning with an early, reviewed contribution. Examples below are illustrative and unrun until connected to a real project.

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

## First 30 Days Plan

Adjust week boundaries to team rituals and access approval delays.

```markdown
# QA onboarding: [name] — [start date]

## Week 1: Context and access
- [ ] Obtain approved repository, CI, tracker, environment, and monitoring access.
- [ ] Read project instructions and `.agents/qa-context.md`.
- [ ] Map critical journeys and environments.
- [ ] Attend standup, refinement, review, and release rituals.
- [ ] Record conflicting documentation with sources.
- Evidence: [notes/links]

## Week 2: Test inventory
- [ ] Inventory unit, integration, API, UI, visual, performance, and security suites.
- [ ] Record framework, trigger, owner, runtime, artifacts, and trust level.
- [ ] Run one known-good suite and one focused check.
- [ ] Identify flaky, quarantined, and skipped areas.
- [ ] Capture commands, revision, environment, and outputs.
- Evidence: [run ledger]

## Week 3: First contribution
- [ ] Select a small, valuable change with the team.
- [ ] Follow existing test, fixture, and reporting conventions.
- [ ] Submit a PR or documentation update for review.
- [ ] Pair with an engineer on one behavior.
- [ ] Review one test PR using the team checklist.
- Evidence: [PR/run links]

## Week 4: Architecture review
- [ ] Assess duplication, weak oracles, shared data, and environment bottlenecks.
- [ ] Map ownership gaps and CI bottlenecks.
- [ ] Prioritize three improvements with expected benefit and cost.
- [ ] Review priorities with team lead.
- [ ] Publish next-30-day goals.

## 30-day summary
| Finding | Evidence | Impact | Proposed action | Owner |
|---|---|---|---|---|
| [finding] | [artifact] | [risk] | [action] | [owner] |
```

## Execution Checklist

- [ ] Prefer observed runs over summaries from old reports.
- [ ] Ask for one mentor and one review partner early.
- [ ] Start with a reversible, low-risk contribution.
- [ ] Record access blockers with owner and date.
- [ ] Keep a source register for claims.
- [ ] Revisit priorities after the first release cycle.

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

- [ ] Access was verified or blockers recorded.
- [ ] Inventory includes ownership and trust level.
- [ ] At least one contribution was reviewed.
- [ ] Findings have evidence and impact.
- [ ] Customer data and secrets stayed out of notes.
- [ ] Next-period goals are specific.
