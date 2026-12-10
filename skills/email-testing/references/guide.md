# Email Testing Guide

The central oracle is a correlated message plus the correct application state, not simply a non-empty inbox. Examples below are illustrative and unrun until connected to a real project.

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

## Email Flow Contract and Capture Record

Use the provider’s installed API and existing helper names. Keep token values out of source control and reports.

```yaml
flow: "password-reset"
revision: "[application build]"
provider: "[Mailpit / sandbox provider]"
trigger:
  action: "[UI or API request]"
  recipient: "[unique synthetic address]"
  correlation: "[account/request identifier]"
capture:
  initial_message_count: "[observed count]"
  match:
    recipient: "[exact synthetic address]"
    subject: "[contract value or pattern]"
    received_after: "[trigger timestamp]"
  timeout_seconds: "[bounded project value]"
  poll_interval_milliseconds: "[bounded project value]"
message_assertions:
  sender: "[expected sender]"
  text_part: "[required text and link]"
  html_part: "[required accessible structure]"
  link_origin: "[intended application origin]"
  token_format: "[format only; retain no value]"
application_assertions:
  success: "[password/session state after first use]"
  replay: "[second use rejected and state unchanged]"
  expiry: "[controlled time or provider-supported expiry case]"
  wrong_recipient: "[account remains unchanged]"
evidence:
  message_id: "[redacted capture identifier]"
  delivery_duration: "[observed duration]"
  html_artifact: "[redacted artifact path]"
  application_result: "[run/report path]"
cleanup:
  messages: "[deleted/retained by policy]"
  account: "[deleted/disabled result]"
limits:
  real_deliverability: "not established by local capture"
  clients_executed: "[actual clients or unrun]"
```

## Execution Checklist

- [ ] Allocate a unique address using worker and run identifiers.
- [ ] Capture the inbox baseline before triggering mail.
- [ ] Match recipient, subject, time, and correlation rather than array position.
- [ ] Assert link origin, path, and expected query fields separately.
- [ ] Verify token single-use and expiry at the application boundary.
- [ ] Retain plain-text evidence when HTML rendering differs.
- [ ] Test repeated requests without assuming message ordering.
- [ ] Remove messages and accounts according to the provider lifecycle.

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

- [ ] Each message is correlated to one trigger and synthetic account.
- [ ] Polling has explicit timeout and failure diagnostics.
- [ ] Success, replay, and expiry results are independently asserted.
- [ ] Artifacts contain no reusable links or codes.
- [ ] Local capture limitations are stated beside delivery claims.
- [ ] Cleanup and provider failures are visible in the run ledger.
