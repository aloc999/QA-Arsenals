---
name: service-virtualization
description: Configures controlled virtual services for unavailable, costly, or fault-prone dependencies with explicit request matching and real-boundary validation. Use when asked for service virtualization, WireMock stubs, API mocks, dependency simulation, latency or fault injection, or sandbox replacement.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: infrastructure
---

# Service Virtualization

## When to Use

- Activate when a test needs a predictable HTTP dependency that is unavailable, expensive, rate-limited, or unsafe to call.
- Use for deterministic success, empty, malformed, timeout, latency, throttling, and server-error behavior.
- Use to simulate stateful dependency sequences and verify the consumer's request contract.
- Use for local development and isolated CI environments with explicit mock lifecycle.
- Retain separate real-integration and contract checks for compatibility with the actual provider.

## Inputs

- Consumer request/response usage, dependency contract, required behaviors, and owned test scope.
- Existing WireMock/Mountebank/mock server tooling, versions, container setup, and configuration style.
- Virtual-service URL/port, TLS needs, proxy rules, startup/readiness, and lifecycle ownership.
- Representative sanitized payloads, matching rules, state transitions, delays, and failure behavior.
- Contract/integration evidence for the real provider and test-data cleanup requirements.

## Workflow

1. Identify the dependency boundary and inspect existing virtualization assets and installed tooling.
2. Derive stub behavior from approved provider examples or contracts, recording assumptions for gaps.
3. Start a run-scoped virtual service with local-only binding, dedicated configuration, and explicit readiness.
4. Create precise method/path/header/body matchers and unique scenario names for each consumer behavior.
5. Return representative status, headers, payloads, and delays; keep fixture values synthetic and display-safe.
6. Configure the consumer through its normal endpoint configuration and verify timeout/retry behavior with controlled faults.
7. Assert requests received by the virtual service when headers, payload, or call counts are part of the contract.
8. Separate virtualized outcomes from real-provider verification and link the corresponding contract test.
9. Capture mappings, versions, unmatched-request logs, verification results, and consumer configuration with each run.
10. Remove run-scoped mappings/state and stop owned services; leave shared instances under their owner's lifecycle.

## Output

- Versioned stub mappings, state scenarios, fixtures, and lifecycle configuration.
- A behavior catalogue linking virtual responses to consumer tests and real-provider contract evidence.
- Request-verification, unmatched-request, and run logs with sanitized payloads.
- A ledger distinguishing proposed, authored, executed, passed, failed, skipped, blocked, and unrun checks.
- Cleanup status and any residual process, port, mapping, or fixture ownership.

## Verification

- Confirm request matching rejects a deliberately different method, path, or required body field.
- Exercise success and each simulated failure through the consumer's real HTTP client and configuration.
- Validate stub payloads against the current provider contract where a schema or pact exists.
- Check latency/fault tests measure the intended consumer timeout, retry, circuit-breaker, or fallback behavior.
- Distinguish virtual-service startup blocks from consumer failures and real-provider compatibility results.

## References

- [WireMock mapping, isolated lifecycle, fault, and request-verification recipes](references/guide.md)
- Match admin APIs and container flags to the locally installed virtualization tool and version.

## Related Skills

- `contract-testing`
- `integration-testing`
- `api-testing`
- `test-environments`
- `test-reliability`
- `chaos-testing`

## Anti-Patterns

- DO NOT present a virtualized dependency result as proof of real-provider integration.
- MUST NOT reset mappings or scenarios on a shared instance while other runs may be active.
- NEVER use overly broad matchers that silently return success for unknown requests.
- DO NOT embed real personal data, live tokens, or production secrets in exported mappings.
- MUST NOT leave unbounded latency or fault injection enabled outside the owning test scenario.
