---
name: observability-testing
description: Turns traces, logs, metrics, and production error signatures into test hypotheses, regression assertions, and instrumentation checks. Use when asked for trace-based testing, OpenTelemetry validation, or production-informed regression tests.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: production
---

# Observability-Driven Testing

Use owned telemetry as evidence to design better tests and verify that instrumentation itself is reliable and privacy-safe.

## When to Use

- Production errors or latency patterns suggest a missing regression test.
- A distributed trace needs reproducible assertions.
- OpenTelemetry spans, attributes, or sampling behavior changes.
- An incident requires a test that would have detected it.
- Telemetry contains unexpected missing, duplicate, or sensitive data.

## Inputs

- Incident reports, error groups, traces, logs, metrics, and `.agents/qa-context.md` when present.
- Service map, instrumentation libraries, sampler configuration, and retention windows.
- SLOs, dependency maps, and expected request or message contracts.
- Existing test frameworks, stubs, replay tooling, and CI conventions.
- Privacy and redaction rules for telemetry attributes.
- Synthetic workload or replay permissions for affected services.

## Workflow

1. Select one production signal with a clear user or reliability impact and record its source window.
2. Reconstruct the request path, span hierarchy, dependencies, and expected behavior from traces and logs.
3. Reproduce the behavior locally or in staging with synthetic data matching the relevant shape.
4. Write a focused assertion at the cheapest level that detects the failure mode.
5. Add trace assertions for critical span presence, parent relationships, status, latency, and key attributes.
6. Verify logs and metrics needed for diagnosis are present, correlated, and free of prohibited data.
7. Replay or exercise the synthetic workload and compare observed telemetry with the expected model.
8. Confirm the new test fails against the pre-fix or fault-injected behavior and passes after the fix.
9. Document sampling, retention, and environment limitations that could hide recurrence.
10. Feed recurring signal classes back into risk-based testing and instrumentation reviews.

## Output

- A signal-to-test traceability record with source incident and window.
- Regression tests covering the reproduced failure mode.
- Trace and log assertion checks with redacted examples.
- Instrumentation findings for missing, duplicate, or sensitive attributes.
- A residual list of signals not reproducible in test environments.

## Verification

- Confirm the signal was actually observed in the stated environment and window.
- Reproduce the failure before claiming test coverage for it.
- Assert telemetry relationships, not only span presence.
- Redact user identifiers and sensitive attributes from examples.
- Verify the new test detects the original fault and passes on healthy behavior.
- Distinguish sampled absence from true absence of a span.

## References

- [Practical templates and field checklist](references/guide.md)

## Related Skills

- production-testing
- synthetic-monitoring
- api-testing
- performance-testing
- quality-postmortem

## Anti-Patterns

- DO NOT copy raw customer telemetry, identifiers, or payloads into tests and reports.
- MUST NOT claim a trace proves correctness without checking span status and context.
- NEVER write broad log-matching assertions that pass on unrelated failures.
- DO NOT treat sampled missing telemetry as evidence that work did not occur.
- MUST NOT test production-only behavior in an environment with different instrumentation assumptions.
