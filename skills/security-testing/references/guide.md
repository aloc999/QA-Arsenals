# Security Testing Guide

This plan favors the least invasive check capable of answering a security question and keeps authorization visible beside every result. Examples below are illustrative and unrun until connected to a real project.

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

## Authorized Security Test Charter

Replace every placeholder before execution. A suspected vulnerability needs a healthy control and an explicit stop condition.

```yaml
charter:
  application: "[owned application]"
  revision: "[commit or build]"
  environment: "[local or staging]"
  authorization_reference: "[ticket or written approval]"
  tester: "[owner]"
  window: "[start and end with timezone]"
  allowed_hosts: ["[host-one]"]
  allowed_accounts: ["[synthetic role A]", "[synthetic role B]"]
  allowed_methods: ["[read-only requests]", "[bounded test mutations]"]
  prohibited_effects: ["real-user access", "bulk extraction", "service degradation"]
  stop_conditions: ["unexpected user data", "instability", "scope uncertainty"]
  emergency_contact: "[owner/channel]"

cases:
  - id: "AUTHZ-01"
    requirement: "[role and object ownership rule]"
    setup: "[two owned accounts and synthetic records]"
    action: "[single bounded request]"
    expected: "[denial and unchanged state]"
    healthy_control: "[owner can read own record]"
    evidence: "[status diff and server-side state]"
    stop_after: "first confirmed cross-account response"
  - id: "SESSION-01"
    requirement: "[logout or rotation rule]"
    setup: "[fresh synthetic session]"
    action: "[logout and one replay]"
    expected: "[old session rejected]"
    healthy_control: "[fresh session accepted]"
    evidence: "[redacted request pair]"
```

## Execution Checklist

- [ ] Map each role to both permitted and denied object access.
- [ ] Test direct object references and function-level authorization separately.
- [ ] Check logout, password change, rotation, and expiry behavior.
- [ ] Use harmless markers for injection and output-encoding checks.
- [ ] Keep server-side request targets inside a controlled local environment.
- [ ] Triage dependency findings for version and execution-path relevance.
- [ ] Verify state after denied and retried mutations.
- [ ] Redact evidence before sharing or attaching it to a ticket.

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

- [ ] Authorization covers each target, account, and test method.
- [ ] All test records and callbacks are synthetic and owned.
- [ ] Findings show both vulnerable and control behavior.
- [ ] No claim exceeds the demonstrated impact.
- [ ] Retests use the same preconditions as the original reproduction.
- [ ] Report states untested methods, services, and limitations.
