---
name: test-environments
description: Provisions, validates, and resets reproducible test environments when users say "set up a test environment", "diagnose environment drift", "add readiness checks", or "manage ephemeral QA stacks".
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: infrastructure
---
# Test Environments

Make test infrastructure identifiable, repeatable, observable, and disposable by aligning code, services, configuration, data, and ownership.

## When to Use

- A project needs a local, ephemeral, staging, or review test environment.
- Tests fail because service versions, flags, configuration, or data differ.
- Environment readiness and health gates produce unclear startup failures.
- Shared QA infrastructure needs ownership, leases, or reset procedures.
- Infrastructure changes need validation and safe teardown.
- A defect requires a version-matched control environment.

## Inputs

- Existing infrastructure-as-code, container, runtime, and deployment conventions.
- Required services, versions, topology, configuration, flags, and dependencies.
- Approved cloud or infrastructure scope, credentials, quotas, and cost limits.
- Synthetic data sources, migration commands, and service virtualization options.
- Health contracts, readiness timeouts, observability, and test entry points.
- Ownership, lease, retention, cleanup, and rollback requirements.

## Workflow

1. **Inventory existing mechanisms.** Inspect project bootstrap scripts, compose files, infrastructure modules, deployment workflows, and environment documentation. Reuse the supported path before adding tooling.
2. **Write an environment contract.** Define environment ID, purpose, owner, source revision, service images, runtime, dependency versions, flags, configuration sources, data version, and expected test scope.
3. **Classify dependencies.** Identify owned services, shared managed services, virtualized dependencies, and external systems. Record which contracts are simulated and which are exercised for real.
4. **Establish safe provisioning.** Use approved isolated infrastructure, least-privilege credentials, bounded quotas, and unique resource labels. Separate plan or dry-run evidence from applied infrastructure changes.
5. **Codify configuration.** Reference versioned defaults and secret handles rather than embedding sensitive values. Surface effective non-secret configuration for drift comparison.
6. **Initialize data deliberately.** Run approved migrations and seed synthetic data using the project's data tools. Record schema and fixture versions and make initialization rerunnable or resettable.
7. **Gate on readiness.** Poll explicit health and dependency contracts with bounded deadlines. Distinguish process running, HTTP reachable, dependencies ready, migrations complete, and test data available.
8. **Verify a thin journey.** Execute a small read-only or owned-state check through the public interface. Capture deployment revision and correlation evidence so later failures can be tied to the environment.
9. **Compare drift.** Check actual images, schemas, flags, runtime, and configuration against the contract. Report unexpected shared changes before resetting or reusing an environment.
10. **Manage leases and teardown.** Label created resources, record expiry, and clean up in dependency order. Preserve failure artifacts before teardown and verify owned resources are gone.
11. **Document recovery.** Provide supported recreate, reset, and rollback paths plus known limitations and contacts for shared dependencies.

## Output

- Versioned environment contract and effective non-secret configuration summary.
- Provisioning, readiness, thin-journey, drift, and teardown evidence.
- Resource inventory with ownership, lease, cost scope, and cleanup results.
- Known dependency substitutions and remaining environment limitations.
- Evidence ledger separating proposed, authored, unrun, executed, passed, failed, skipped, and blocked checks with reasons.

## Verification

- Service and schema versions match the declared contract or show explicit differences.
- Readiness proves required dependencies and migrations, not only open ports.
- Secrets come from approved references and remain absent from logs and artifacts.
- Synthetic data initialization has a recorded version and outcome.
- Thin-journey results identify the exact environment and build under test.
- Shared resources are distinguished from environment-owned resources.
- Rollback or recreation steps are documented and their execution status is accurate.
- Teardown preserves required artifacts and verifies owned resource removal.
- Blocked and skipped environment checks include dependency reasons and next actions.

## References

- [Guide: environment manifest, readiness probe, and drift ledger](references/guide.md)

## Related Skills

- `test-data-management`
- `ci-cd-testing`
- `service-virtualization`
- `integration-testing`
- `test-reliability`
- `bug-reproduction`
- `production-testing`

## Anti-Patterns

- DO NOT treat a running container or open port as proof of readiness.
- DO NOT embed credentials or production data in environment definitions.
- DO NOT reset shared infrastructure without explicit ownership and authorization.
- NEVER hide configuration or version drift behind a green smoke check.
- MUST NOT report provisioning as executed from a plan or dry-run alone.
- DO NOT leave ephemeral resources without owner, lease, and teardown evidence.
- DO NOT replace existing project infrastructure conventions during a focused repair.
