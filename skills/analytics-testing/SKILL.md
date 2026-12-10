---
name: analytics-testing
description: Validates analytics events, dataLayer payloads, pixels, consent state, and timing against a tracking plan. Use when asked to verify GA4 events, tag manager changes, pixels, analytics tracking, or conversion measurement.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: specialized
---

# Analytics Testing

Confirm that measured user behavior matches the tracking contract without over-collecting or masking consent-gated collection.

## When to Use

- A GA4, tag manager, pixel, or custom event implementation changes.
- A conversion, funnel, experiment, or attribution event needs validation.
- Consent mode or tag firing behavior changes.
- Analytics values, user properties, or event timing are suspected wrong.
- A release needs evidence that tracked journeys still fire.

## Inputs

- Tracking plan, event names, parameters, user properties, and `.agents/qa-context.md` when present.
- Tag manager configuration, environment, data-layer schema, and provider IDs.
- Consent implementation, default state, and regional behavior requirements.
- Existing browser tests, network interception helpers, and CI conventions.
- Supported journeys, expected order, duplicates, and timing tolerances.
- Privacy rules for identifiers and prohibited personal data.

## Workflow

1. Read the tracking plan and map each event to a user action, page state, and expected payload.
2. Inspect the installed tag configuration and data-layer initialization in the target environment.
3. Intercept or observe outgoing requests using the project’s browser-test helpers.
4. Trigger each event through the real UI and capture the raw payload, URL, timestamp, and ordering.
5. Assert event name, required parameters, value types, currency, identifiers, and absence of prohibited personal data.
6. Compare duplicate suppression, retries, and session or page-view boundaries with the contract.
7. Exercise consent granted, denied, withdrawn, and default states where the product supports them.
8. Check experiment, referrer, campaign, and screen or page metadata fields used for attribution.
9. Run representative journeys in the configured test environment and record blocked, sampled, or delayed events.
10. Add or update regression assertions and report payload changes to analytics and privacy owners.

## Output

- A tracked-journey-to-event mapping with payload examples.
- Automated or replayable event assertions tied to real UI actions.
- Consent-state evidence and a list of events changed by consent.
- A duplicate, ordering, and timing comparison with expected tolerances.
- A privacy check confirming prohibited data is absent and artifacts are sanitized.

## Verification

- Confirm every observed event belongs to the tracking plan or is explicitly documented as new.
- Assert parameter values and types, not only event presence.
- Exercise duplicate and navigation timing to detect double counting.
- Verify consent state before and after consent-gated tags.
- Inspect payloads and artifacts for emails, names, tokens, or exact location.
- Separate test-environment tagging from production measurement claims.

## References

- [Practical templates and field checklist](references/guide.md)

## Related Skills

- playwright-automation
- compliance-testing
- api-testing
- test-code-review
- defect-reporting

## Anti-Patterns

- DO NOT send test PII, tokens, or real customer identifiers to analytics endpoints.
- MUST NOT treat one fired event as proof of correct value, order, and deduplication.
- NEVER bypass consent state while testing consent-gated collection.
- DO NOT compare test-environment counts to production dashboards without explaining sampling.
- MUST NOT change the tracking plan silently to match observed behavior.
