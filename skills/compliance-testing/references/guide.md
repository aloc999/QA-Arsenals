# Compliance Testing Guide

Use this worksheet to keep engineering evidence precise and route interpretation to the responsible owner. Examples below are illustrative and unrun until connected to a real project.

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

## Compliance Behavior Trace

This is engineering evidence, not legal advice. Replace placeholders with owner-approved requirements.

```markdown
# Compliance behavior trace: [requirement]
Product revision: [commit/build]
Environment: [test/staging]
Engineering owner: [name]
Compliance/legal reviewer: [name]
Requirement source: [internal approved document link]

## Requirement-to-behavior mapping
| Requirement ID | Stated obligation (owner summary) | Observable behavior | Test method | Result | Evidence |
|---|---|---|---|---|---|
| [ID] | [owner-approved summary] | [UI/API/tag behavior] | [manual/automated] | [state] | [redacted artifact] |

## Consent states
| Region/variant | Default | Grant | Deny | Withdraw | Persistence | Network result |
|---|---|---|---|---|---|---|
| [region] | [observed] | [observed] | [observed] | [observed] | [observed] | [tags called or absent] |

## Data-rights paths
| Path | Input | Expected behavior | Observed result | Retention/logging evidence | Status |
|---|---|---|---|---|---|
| access/export | [synthetic account] | [expected] | [observed] | [redacted] | [state] |
| correction | [synthetic field] | [expected] | [observed] | [redacted] | [state] |
| deletion/closure | [synthetic account] | [expected] | [observed] | [redacted] | [state] |

## Privacy payload review
- Prohibited fields searched: [email, name, phone, token, precise location]
- Controlled request capture: [redacted sample]
- Vendor tags observed: [list]
- Personal-data finding: [none/description]

## Limits
- Jurisdictions not testable here: [list]
- Legal interpretation: [owner review required]
- Production retention/backups: [owner/system verification required]

## Follow-up
| Finding | Product owner | Compliance owner | Retest condition | Result |
|---|---|---|---|---|
| [finding] | [owner] | [owner] | [condition] | [pending/retested] |
```

## Execution Checklist

- [ ] Use synthetic accounts and controlled regional settings.
- [ ] Capture network evidence before asserting tag absence.
- [ ] Test withdraw and persistence, not only initial choice.
- [ ] Search evidence for identifiers before sharing.
- [ ] Keep policy interpretation with the qualified owner.
- [ ] Retest after any consent vendor or tag change.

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

- [ ] Requirement source is owner-approved.
- [ ] Each mapped behavior has redacted evidence.
- [ ] Consent variants show actual network results.
- [ ] Data-rights paths have observed outcomes.
- [ ] Unrun jurisdictions are explicit.
- [ ] Legal interpretation is routed to the owner.
