---
name: contract-testing
description: Establishes consumer-driven and schema-based contracts between services with reproducible provider states and deployment compatibility evidence. Use when asked for contract testing, Pact tests, consumer/provider verification, API compatibility, or schema-change checks.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: infrastructure
---

# Contract Testing

## When to Use

- Activate when independently deployed consumers and providers need compatibility checks without full end-to-end deployment.
- Use for consumer-driven HTTP/message interactions, request expectations, and required response fields.
- Use to verify OpenAPI/GraphQL/event-schema compatibility alongside semantic interaction examples.
- Use when provider changes need consumer-specific evidence before release.
- Prefer integration tests for internal wiring and end-to-end tests for complete business workflows.

## Inputs

- Consumer/provider names, deployed versions, interaction ownership, and release workflow.
- Existing Pact/schema tooling and versions, broker/repository access, CI jobs, and branch conventions.
- Required requests, fields, types, nullability, errors, headers, and provider-state capabilities.
- Isolated provider runtime, synthetic state fixtures, event transport, and test-data cleanup.
- Current pact/schema artifacts, verification history, deployment matrix, and compatibility policy.

## Workflow

1. Map consumers, providers, ownership, and current contract tooling; preserve installed library APIs and CI conventions.
2. Derive interactions from actual consumer behavior, including only fields and semantics the consumer requires.
3. Write focused consumer tests against the generated mock and prove the consumer handles success and relevant errors.
4. Generate versioned pact/schema artifacts locally; review changes as compatibility-impacting code.
5. Start the provider in an isolated test configuration with real serialization, validation, and business adapters.
6. Implement minimal provider states using synthetic fixtures and unique IDs, then verify each interaction against the real endpoint.
7. Publish artifacts and verification results through the established authenticated workflow with immutable version metadata.
8. Evaluate consumer/provider version compatibility against the environments involved in the proposed deployment.
9. Expand to asynchronous messages or schema evolution when those boundaries exist, preserving content and metadata assertions.
10. Record generated, published, verified, deployed, and unrun states separately, including provider-state cleanup.

## Output

- Consumer interaction tests, provider verification setup, and reusable state fixtures.
- Generated pact/schema artifacts with consumer/provider/version metadata and a clear change summary.
- Verification evidence per interaction and deployed-version compatibility decisions.
- A ledger distinguishing proposed, authored, executed, passed, failed, skipped, blocked, and unrun checks.
- Provider-state cleanup results and remaining semantics that require integration or end-to-end coverage.

## Verification

- Confirm each expectation originates from consumer usage rather than duplicating the provider's entire response model.
- Run provider verification against the real provider HTTP/message adapter, not the consumer mock.
- Exercise required success, empty, and error interactions with explicit provider states.
- Validate compatibility against actual application versions and target environments rather than branch names alone.
- Separate artifact generation, publication, verification, and deployment-gate outcomes in the evidence ledger.

## References

- [Pact consumer/provider examples, interaction design, and deployment checklist](references/guide.md)
- Match matcher and verifier APIs to the locally installed contract-testing library and broker documentation.

## Related Skills

- `api-testing`
- `integration-testing`
- `service-virtualization`
- `ci-cd-testing`
- `test-environments`
- `test-data-management`

## Anti-Patterns

- DO NOT specify unused provider fields or exact incidental values that make contracts unnecessarily brittle.
- MUST NOT treat consumer mock success as provider verification.
- NEVER overwrite another version's published contract or verification result with ambiguous build metadata.
- DO NOT use production consumer/provider data to create provider states.
- MUST NOT claim deployability from authored pacts or unexecuted compatibility checks.
