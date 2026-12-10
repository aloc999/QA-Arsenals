---
name: api-testing
description: Designs and executes HTTP API checks for contracts, state transitions, authorization, errors, and data isolation. Use when asked for API testing, REST or GraphQL tests, endpoint validation, API regression coverage, or backend response verification.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: automation
---

# API Testing

## When to Use

- Activate for REST, GraphQL, webhook, or HTTP endpoint behavior that can be checked below the browser.
- Use to cover business rules, authorization boundaries, validation, pagination, and error semantics.
- Use when a UI defect needs a smaller request-level reproduction.
- Use to add regression coverage around an existing OpenAPI/GraphQL schema or observed response contract.
- Use for focused smoke checks before broader integration or browser suites.

## Inputs

- Base URL, API style, version, schema or representative requests, and supported content types.
- Authentication method, roles/tenants, token lifecycle, and approved synthetic identities.
- Existing HTTP client, test runner, fixtures, serializers, and project assertions.
- Resource lifecycle, ownership rules, rate limits, side effects, and cleanup interface.
- Expected status, headers, body invariants, error model, idempotency, and timing requirements.

## Workflow

1. Inspect existing client helpers and schema artifacts; reuse installed libraries and naming conventions.
2. Derive a risk-ranked matrix covering happy path, boundaries, malformed input, authorization, and lifecycle.
3. Create uniquely tagged records and identities per run; separate setup requests from asserted requests.
4. Build requests through a configured client with explicit timeouts and secret-safe logging.
5. Assert transport status, selected headers, body shape, semantic values, and persisted or observable effects.
6. Verify authorization with both allowed and denied actors, changing only identity or ownership per case.
7. Check error contracts for stable machine-readable codes rather than brittle full-message comparisons.
8. Add idempotency, pagination, filtering, or concurrency cases when they are part of the endpoint's contract.
9. Clean up owned resources in teardown and record cleanup failures independently from behavior failures.
10. Run focused tests, then the affected collection; preserve sanitized requests, responses, and environment metadata.

## Output

- Authored API tests, data builders, and narrowly scoped client or schema helpers.
- A case matrix mapping risks and requirements to test IDs and observed statuses.
- Sanitized evidence containing request method/path, response status, relevant body fields, and run metadata.
- A ledger distinguishing proposed, authored, executed, passed, failed, skipped, blocked, and unrun checks.
- Cleanup results, unresolved side effects, and specific contract questions for ambiguous behavior.

## Verification

- Validate response schemas with the project's installed tooling and test semantic invariants separately.
- Confirm a denied request cannot read or mutate another actor's resource through direct identifier substitution.
- Exercise negative cases against the same deployed behavior and authentication path as positive cases.
- Repeat state-changing tests to reveal uniqueness, idempotency, and teardown defects.
- Redact credentials and sensitive payloads while retaining enough evidence to reproduce the request.

## References

- [API case matrix, adaptable pytest/httpx examples, and evidence templates](references/guide.md)
- Consult the local OpenAPI/GraphQL artifacts and installed client documentation for exact APIs.

## Related Skills

- `integration-testing`
- `contract-testing`
- `database-testing`
- `security-testing`
- `test-data-management`
- `service-virtualization`

## Anti-Patterns

- DO NOT assert only HTTP 200 while ignoring response meaning, persistence, or authorization effects.
- MUST NOT place live credentials, production personal data, or unredacted tokens in test artifacts.
- NEVER delete broad collections during cleanup when run-scoped resource IDs are available.
- DO NOT encode an undocumented response as a permanent contract without recording the assumption.
- MUST NOT label mocked responses as evidence of live API integration.
