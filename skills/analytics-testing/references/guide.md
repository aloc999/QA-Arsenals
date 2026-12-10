# Analytics Testing Guide

Use this contract to make each analytics assertion explicit before automating it. Examples below are illustrative and unrun until connected to a real project.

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

## Analytics Event Contract

Match the provider’s actual wire format. This is a reviewable contract, not a copied runtime capture.

```yaml
event:
  contract_id: "AN-[number]"
  name: "[event_name]"
  trigger: "[user action or page state]"
  environment: "[test environment]"
  owner: "[analytics owner]"
  revision: "[tag/config version]"

expected_payload:
  required:
    - name: "[parameter]"
      type: "string|number|boolean"
      value: "[contract value or pattern]"
    - name: "currency"
      type: "string"
      value: "[ISO code]"
    - name: "value"
      type: "number"
      value: "[synthetic minor or major unit per plan]"
  optional: "[parameters with defaults]"
  prohibited:
    - "email address"
    - "raw name or phone number"
    - "session token or authorization value"

timing:
  fire_on: "[action completion, navigation, or visibility]"
  max_expected: "[count per action]"
  order_after: "[preceding event if relevant]"
  tolerance: "[delay range]"

consent:
  default_state: "[granted/denied/regional]"
  granted: "[expected tags]"
  denied: "[expected absence or limited mode]"
  withdrawn: "[expected behavior]"

evidence:
  request_url: "[sanitized endpoint]"
  payload: "[redacted observed JSON]"
  screenshot: "[optional UI artifact]"
  run_id: "[browser-test run]"
```

## Execution Checklist

- [ ] Map every conversion funnel step to one or more contract IDs.
- [ ] Assert the absence of prohibited fields, not only presence of required fields.
- [ ] Reload or navigate after actions to expose timing differences.
- [ ] Test the second identical action for duplicate suppression.
- [ ] Check campaign and referrer fields after controlled entry URLs.
- [ ] Use synthetic product and order values.
- [ ] Review tag changes in the versioned container history.
- [ ] Keep production dashboards out of local pass/fail claims.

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

- [ ] Each event has an owner and source trigger.
- [ ] Payloads match required types and units.
- [ ] Consent states have explicit expected behavior.
- [ ] No prohibited data appears in payloads or evidence.
- [ ] Duplicates and timing are asserted where the plan requires.
- [ ] Changed events are reported to analytics owners.
