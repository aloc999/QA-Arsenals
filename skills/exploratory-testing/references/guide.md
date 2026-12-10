# Exploratory Testing Guide

Use compact artifacts that support learning and later reproduction. Templates contain placeholders only; the worked charter is planned and has not been executed.

## Session Charter Template

```markdown
# Exploratory charter: [ID]
Mission: Explore [target] with [resources/constraints] to discover [risk or information].
Decision supported: [release, design, triage, coverage, investigation]
Build and environment: [revision, URL/instance, flags]
Scope: [included journeys, roles, data, platforms]
Boundary: [external calls, destructive actions, sensitive data, excluded areas]
Timebox: [duration]  Tester: [name]  Debrief with: [role]
Starting risks: [risk IDs and rationale]
Existing evidence: [tests/reports/incidents and their dates]
Resources: [accounts, data sets, devices, logs, service controls]
Initial ideas: [input/state/timing/role variations]
Evidence: [note location, artifact naming, retention rules]
Completion: [mission addressed, timebox used, or blocker established]
```

## Session Notes Template

| Elapsed | Action and variation | Data/state reference | Observation | Oracle and interpretation | Artifact/next idea |
|---|---|---|---|---|---|
| [T+mm:ss] | [exact action] | [safe identifier] | [what was directly observed] | [requirement/invariant/consistency/etc.] | [path or proposed probe] |

At session close, add:

```markdown
Status: completed | blocked | partially completed
Coverage reached: [journeys, states, roles, platforms]
Coverage not reached: [items + reason]
Observed issues: [issue IDs + reproduction confidence]
Questions: [uncertainties + owner]
Environment limitations: [constraints affecting interpretation]
Executed follow-ups: [links and passed/failed state]
Skipped follow-ups: [deliberate rationale]
Blocked follow-ups: [precondition + owner]
Unrun ideas: [candidate + future trigger]
Proposed automation: [stable behavior + decision value]
New risks and charter ideas: [links]
```

## Probe Heuristics

| Lens | Prompts | Useful evidence |
|---|---|---|
| State | What happens before initialization, after expiry, after undo, or when revisiting? | State history and visible transitions |
| Sequence | Can steps repeat, reverse, overlap, or arrive from another entry point? | Ordered action list and timestamps |
| Data | Where are empty, boundary, Unicode, large, stale, or mixed-format values handled? | Safe data IDs and input/output pairs |
| Timing | What changes under delay, refresh, timeout, clock boundary, or concurrent action? | Timeline, request trace, job identifier |
| Role | How do permissions and visible information vary by actor and tenant? | Role matrix with non-sensitive account aliases |
| Dependency | How does behavior change when a service is slow, unavailable, stale, or inconsistent? | Controlled fault record and recovery observation |
| Platform | How do viewport, input method, locale, browser, or device alter the workflow? | Platform matrix and comparable artifacts |
| Recovery | Can the user understand, retry, undo, resume, or reconcile an interrupted action? | Recovery path and resulting system state |

Treat heuristics as idea generators, not expected results. Select a few tied to the charter.

## Oracle Record

| Observation | Oracle source | Why comparison is relevant | Confidence | Alternative explanation |
|---|---|---|---|---|
| [direct behavior] | [acceptance criterion, invariant, prior version, comparable flow, user goal] | [reason] | [high/medium/low] | [configuration, data, ambiguous requirement] |

An oracle explains why behavior may be wrong. “Unexpected” alone is a prompt for investigation rather than a defect verdict.

## Timebox Rhythm

- **First 10%:** Confirm build, scope, data, observation tools, and charter question.
- **Next 25%:** Model the workflow and establish a small behavioral baseline.
- **Middle 45%:** Pursue high-value variations and branch when evidence reveals a new risk.
- **Next 10%:** Reproduce and preserve the strongest observations.
- **Final 10%:** Debrief notes, coverage, blockers, and proposed follow-ups.

Adapt this rhythm for very short sessions or urgent escalation. Reserve enough time to make discoveries usable by others.

## Planned Charter Example

**Mission:** Explore delayed refunds in the existing support console using sandbox payments and two support roles to discover state-transition and recovery risks around cancellation and retry.

**Initial ideas:**

- Attempt cancellation while the refund is pending, then inspect the visible status and allowed actions.
- Repeat a retry after a controlled timeout and compare request identifiers and displayed history.
- Compare a read-only support role with a refund-capable role using non-sensitive account aliases.
- Revisit an expired refund from a saved link and from the normal order journey.

**Starting evidence:** Link the relevant risk register, build identifier, sandbox configuration, and existing regression results. Each probe above remains proposed until performed and documented. This example reports no observed product behavior.

## Issue Candidate Snapshot

```markdown
Observation ID: [session + sequence]
Observed behavior: [direct observation, not conclusion]
Reproduction: [steps, starting state, data alias, environment, build]
Expected basis: [oracle + source]
Impact hypothesis: [affected actor/workflow + validation needed]
Artifacts: [sanitized screenshot/log/trace references]
Reproduction confidence: [once/intermittent/consistent + attempts]
State: investigating | reproduced | environment issue | question | reported
Next action and owner: [action]
```

## Debrief Checklist

- [ ] Mission and actual time use are clear.
- [ ] Direct observations are separate from interpretations and impact hypotheses.
- [ ] Important notes include starting state, data alias, build, and environment.
- [ ] Reproduction confidence reflects recorded attempts.
- [ ] Coverage reached and missed are both stated.
- [ ] Failed, skipped, blocked, and unrun follow-ups are separate.
- [ ] New risks and charters have owners or review triggers.
- [ ] Sensitive evidence is sanitized and stored in the agreed location.
