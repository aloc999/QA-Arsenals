---
name: payment-testing
description: Validates checkout, authorization, decline, 3DS, capture, refund, webhook, and idempotency behavior against provider sandboxes with synthetic data. Use when asked about payment testing, Stripe sandbox checks, 3DS, PSP webhooks, or refund flows.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: specialized
---

# Payment Testing

Exercise the application’s money-related behavior through provider sandbox APIs and synthetic accounts, with explicit reconciliation and cleanup.

## When to Use

- A checkout, subscription, capture, refund, or dispute path changes.
- Provider sandbox behavior, API version, or webhook contract changes.
- 3DS, SCA, idempotency, retry, or reconciliation logic needs validation.
- A billing defect needs a safe reproducible regression test.
- A release requires evidence for critical payment outcomes.

## Inputs

- Provider sandbox credentials, API version, environment isolation, and `.agents/qa-context.md` when present.
- Pricing, taxes, currencies, authorization and capture rules, and failure-handling contracts.
- Test accounts, synthetic payment methods, webhook secrets, and cleanup permissions.
- Existing API, UI, queue, and database test conventions.
- Idempotency, retry, reconciliation, audit, and refund requirements.
- Approved provider documentation for the installed SDK or API surface.

## Workflow

1. Confirm the integration uses a provider sandbox and that no real customer or production credentials are configured.
2. Map each payment state transition, including created, authorized, captured, failed, canceled, refunded, and disputed.
3. Create isolated synthetic customers, products, and records with unique run identifiers.
4. Build provider requests through the application’s actual integration path where practical.
5. Exercise success, declined authorization, insufficient funds, expired method, and user-cancellation paths required by the contract.
6. Validate the configured strong-customer-authentication or 3DS path with the provider’s supported test instruments.
7. Exercise webhooks for delivery, duplicate delivery, out-of-order arrival, missing event, and signature rejection.
8. Apply idempotency keys to create, capture, and retry operations and compare resulting provider and database state.
9. Test refunds and partial refunds against balances, notifications, and downstream accounting expectations.
10. Reconcile provider, application, and reporting records, clean up owned resources, and record unsupported real-card or production behavior as unrun.

## Output

- A payment state-transition coverage matrix.
- Sandbox regression tests for critical money flows and provider events.
- Webhook, idempotency, and reconciliation evidence with sanitized identifiers.
- Defect findings with exact provider request, application state, and sandbox run ID.
- A residual list of provider-specific, production, and compliance checks that remain unrun.

## Verification

- Confirm all requests target sandbox endpoints with synthetic customer data.
- Compare provider state, application state, and user-visible outcome after each mutation.
- Verify webhook signatures and reject malformed or replayed events.
- Demonstrate duplicate and retried operations produce one financial effect.
- Redact tokens, signatures, customer identifiers, and financial artifacts.
- Separate sandbox provider limitations from application defects.

## References

- [Practical templates and field checklist](references/guide.md)

## Related Skills

- api-testing
- database-testing
- security-testing
- defect-reporting
- release-readiness

## Anti-Patterns

- DO NOT execute real charges, production keys, or customer payment methods.
- MUST NOT record webhook secrets, tokens, full card data, or customer PII.
- NEVER treat a successful API response as reconciliation without checking stored state.
- DO NOT mask a missing webhook handler with retries alone.
- MUST NOT assume one provider scenario covers all currencies, tax rules, and failure modes.
