---
name: integration-testing
description: Verifies real interactions across application modules, databases, messaging, and local infrastructure with controlled lifecycle and data. Use when asked for integration tests, repository or service-boundary tests, database wiring checks, or cross-component regression coverage.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: automation
---

# Integration Testing

## When to Use

- Activate when correctness depends on two or more real components collaborating.
- Use for database migrations/repositories, HTTP middleware, queues, caches, and serialization boundaries.
- Use when unit doubles need verification against the actual collaborator protocol.
- Use to reproduce defects involving transactions, configuration, connection lifecycles, or asynchronous delivery.
- Choose narrower unit checks for pure rules and broader browser checks for complete user journeys.

## Inputs

- Component boundary, expected interaction, ownership of side effects, and acceptance criterion.
- Existing compose/container setup, migrations, service configuration, and installed test runner.
- Available runtime dependencies, ports, credentials, health checks, and resource limits.
- Existing fixtures, transaction strategy, unique data conventions, and cleanup commands.
- Environment restrictions and prior logs for timeouts, ordering, or intermittent integration failures.

## Workflow

1. Map the smallest real boundary that can prove the behavior and inspect existing integration infrastructure.
2. Reuse project images, migration commands, clients, and dependency versions; document any proposed additions.
3. Allocate a run-scoped environment, database/schema, queue topic, or bucket with local-only credentials.
4. Start dependencies with explicit health/readiness checks, then apply migrations through the production path.
5. Seed only necessary synthetic records with a run identifier and tenant/user ownership.
6. Exercise the real public entry point and assert both returned behavior and observable collaborator effects.
7. Include transaction rollback, constraint, reconnect, duplicate delivery, or ordering cases where risk justifies them.
8. Capture dependency versions, sanitized configuration, migration revision, logs, and timings with each run.
9. Stop owned resources and remove run-scoped data in teardown, even when setup or assertions fail.
10. Focus the new test first, then run the related integration group and compare repeatability.

## Output

- Authored integration tests and minimal lifecycle/configuration helpers consistent with the repository.
- A boundary map showing real components, virtualized components, and intentionally uncovered hops.
- Sanitized logs, migration/readiness evidence, result reports, and cleanup status.
- A ledger distinguishing proposed, authored, executed, passed, failed, skipped, blocked, and unrun checks.
- Environment prerequisites and residual-resource details for reproducibility.

## Verification

- Confirm the asserted path traverses the real adapter, serializer, transaction, or middleware under test.
- Verify a deliberately invalid fixture or connection produces a meaningful failure rather than a false pass.
- Repeat tests with a fresh environment to expose hidden state and migration-order assumptions.
- Distinguish startup/readiness blocks from product failures and declared test skips.
- Check ports, volumes, schemas, topics, and credentials are scoped to the current run.

## References

- [Disposable PostgreSQL environment, repository test, and lifecycle checklist](references/guide.md)
- Consult local containerfiles, migration tooling, and installed client documentation for exact commands.

## Related Skills

- `api-testing`
- `database-testing`
- `test-environments`
- `test-data-management`
- `contract-testing`
- `service-virtualization`

## Anti-Patterns

- DO NOT point integration tests at shared production-like data without explicit ownership and isolation.
- MUST NOT replace the real component under test with a mock and retain the integration label.
- NEVER use an unbounded sleep as service readiness when a health or protocol check is available.
- DO NOT hide migration, startup, or cleanup failures inside a passing test summary.
- MUST NOT leave broad teardown commands capable of deleting another run's schemas or containers.
