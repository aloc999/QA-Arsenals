# Cross-Browser Testing Guide

A useful matrix is small enough to maintain and explicit about why each combination matters. Examples below are illustrative and unrun until connected to a real project.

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

## Compatibility Matrix and Failure Comparison

Record actual capabilities from the run report; requested cloud capabilities alone do not establish execution.

```markdown
# Compatibility scope: [release]
Evidence date: [analytics/contract date]
Application revision: [commit/build]

| Priority | Engine/version | OS/device | Viewport/input | Journey | Reason | Result | Run evidence |
|---|---|---|---|---|---|---|---|
| P0 | [value] | [value] | [value] | [checkout] | [contract/user share] | [state] | [report] |
| P1 | [value] | [value] | [value] | [editor] | [rendering risk] | [state] | [report] |
| P2 | [value] | [value] | [value] | [settings] | [periodic coverage] | [state] | [report] |

## Engine failure comparison
- Failure ID: [identifier]
- Shared preconditions: [account, record, locale, timezone, flags]
- Failing combination: [actual engine, OS, device, version]
- Healthy control: [actual engine, OS, device, version]
- First divergent user-observable step: [step]
- Console difference: [message or none observed]
- Network difference: [status, headers, policy, or none observed]
- Visual difference: [artifact and region]
- Hypothesis tested: [single variable and result]
- Regression location: [unit/component/E2E and rationale]
- Fixed rerun: [failed engine result and healthy control result]

## Deferred combinations
| Combination | State | Reason | Revisit trigger |
|---|---|---|---|
| [value] | unrun / blocked / skipped | [resource or support reason] | [condition] |
```

## Execution Checklist

- [ ] Prioritize WebKit and real Safari for Safari-specific contracts.
- [ ] Include touch and pointer input where the product supports both.
- [ ] Exercise storage, cookies, downloads, and popup behavior across engines.
- [ ] Pin fonts and media only when screenshot comparison requires it.
- [ ] Keep locale and timezone constant during engine comparison.
- [ ] Use browser-cloud session logs to confirm actual platform capabilities.
- [ ] Quarantine infrastructure failures without converting them into product defects.
- [ ] Review the matrix after major user-share or support-policy changes.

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

- [ ] Every matrix row has a documented purpose.
- [ ] Actual executed capabilities match requested capabilities.
- [ ] Failure evidence compares one changed variable at a time.
- [ ] Retries retain their original failure and environment.
- [ ] Real-device requirements are distinct from viewport emulation.
- [ ] Unsupported and unrun combinations remain visible.
