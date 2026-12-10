# Defect Reporting Guide

Use this structure when a defect needs to be understood without a live explanation. Examples below are illustrative and unrun until connected to a real project.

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

## Defect Report Template

Remove sections that truly do not apply, but state the absence rather than leaving a blank.

```markdown
# [Component] [short user-visible failure]

## Summary
[One paragraph: what happens, where, and why it matters.]

## Impact
- Users/journey: [role and affected path]
- Scope: [production/staging/local, frequency, affected versions]
- Business effect: [task blocked/degraded/data risk]
- Severity: [project convention] — rationale: [impact and likelihood]
- Proposed priority: [value] — owner decision pending

## Environment
- Application revision: [commit/build]
- Environment: [URL/type, region]
- Account/role: [synthetic role]
- Locale/timezone/device: [values]
- Date/time: [timestamp with timezone]

## Preconditions
- [Account state, data, feature flags, permissions, network]

## Reproduction
1. [Set up state]
2. [Action]
3. [Observable result]
4. [Repeat count if intermittent]

Expected: [source-backed behavior]
Actual: [observed behavior]

## Evidence
- Logs: [redacted path]
- Trace: [path]
- Screenshot/video: [path]
- Network: [sanitized request/response]
- Test run: [command, revision, result]
- Reproduction rate: [observed attempts]

## Diagnosis notes
- Suspected area: [only if evidence supports it]
- Introduced by: [commit/release if known]
- Related reports: [links]
- Known incident: [link]

## Fix acceptance
- [ ] Original reproduction fails before fix and passes after.
- [ ] Healthy control remains passing.
- [ ] Regression test added at [level], or reason recorded.
- [ ] Data/config migration verified if applicable.
- [ ] Stakeholders notified with verification evidence.
```

## Execution Checklist

- [ ] Write the title around user-visible effect and component.
- [ ] Use one action per numbered step.
- [ ] Record intermittent attempt counts.
- [ ] Attach sanitized evidence, not descriptions alone.
- [ ] Search duplicates before filing.
- [ ] Verify closure with the original repro.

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

- [ ] Expected behavior has a source.
- [ ] Steps are minimal and repeatable.
- [ ] Evidence is redacted and accessible.
- [ ] Severity rationale is explicit.
- [ ] Fix acceptance includes healthy control.
- [ ] Stakeholder updates are recorded.
