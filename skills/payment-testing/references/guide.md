# Payment Testing Guide

This template records both sides of a money transition: the provider sandbox event and the application’s resulting state. Examples below are illustrative and unrun until connected to a real project.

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

## Payment Case Record

Use the installed PSP SDK or API. Amounts and identifiers are synthetic examples.

```yaml
case:
  id: "PAY-[number]"
  revision: "[application build]"
  provider: "[PSP]"
  provider_mode: "sandbox"
  api_version: "[installed version]"
  currency: "[test currency]"
  amount: "[synthetic minor units]"
  customer: "synthetic-customer-[run-id]"
  payment_method: "[provider test instrument]"

preconditions:
  application_state: "[cart/order/subscription state]"
  provider_state: "[customer or payment object state]"
  idempotency_key: "unique-key-[run-id]"

actions:
  - step: "create intent"
    request: "[application route or SDK call]"
    expected: "[intent state and amount]"
  - step: "authorize"
    instrument_outcome: "[success / decline / authentication_required]"
    expected: "[authorized or explicit failure]"
  - step: "capture"
    expected: "[captured amount and application order state]"
  - step: "webhook"
    event: "[event type]"
    delivery: "[first / duplicate / out-of-order / invalid signature]"
    expected: "[handler idempotent or rejected]"

reconciliation:
  provider_object: "[observed status]"
  application_record: "[observed status and amount]"
  audit_or_report: "[expected entry]"
  mismatch: "[none / description]"

cleanup:
  customer: "[deleted]"
  records: "[archived or deleted by policy]"
limitations:
  real_cards: "unrun"
  production_webhooks: "unrun"
  tax_or_regulatory: "[owner review required]"
```

## Execution Checklist

- [ ] Use unique idempotency values for every create and capture attempt.
- [ ] Exercise decline, timeout, and user-abandonment branches, not only success.
- [ ] Replay each important webhook and compare stored state.
- [ ] Check amount, currency, and fee fields end to end.
- [ ] Test partial refund against remaining balance and downstream views.
- [ ] Keep sandbox and production credentials in separate stores.
- [ ] Use synthetic names and avoid real personal data.
- [ ] Confirm cleanups remove provider and application objects.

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

- [ ] Every state transition has a provider and application assertion.
- [ ] Webhook signature verification has positive and negative evidence.
- [ ] Idempotency results are reconciled after retries.
- [ ] Refund cases include balance and notification checks.
- [ ] Artifacts contain no reusable secrets or real customer data.
- [ ] Unrun compliance and production checks are explicit.
