---
name: ci-cd-testing
description: Designs and repairs CI/CD test stages, gates, sharding, artifacts, and deployment checks when users say "add tests to CI", "fix the pipeline test stage", or "make merge checks reliable".
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: infrastructure
---
# CI/CD Testing

Integrate the repository's existing tests into observable, least-privilege pipelines with clear gate semantics, useful artifacts, and proportionate execution cost.

## When to Use

- Tests run locally but need pull-request, merge, or deployment automation.
- A pipeline has missing checks, unclear failures, or excessive duration.
- Test sharding, caching, retries, artifacts, or service dependencies need design.
- Merge gates need reliable mapping to branch protection and release policy.
- Deployment smoke checks and rollback signals need implementation.
- Forked contributions or untrusted changes require careful credential boundaries.

## Inputs

- Existing CI provider files, branch rules, environments, and required status checks.
- Installed test runners, lockfiles, local commands, and reproducible runtime setup.
- Suite duration, resource needs, external dependencies, and known flaky checks.
- Artifact retention, log access, secret policy, and deployment approval rules.
- Pull-request, merge-queue, nightly, release, and rollback event semantics.
- Current pipeline results with revision, trigger, attempt, and failure artifacts.

## Workflow

1. **Map the current pipeline.** Identify triggers, jobs, dependency graph, permissions, caches, environments, required checks, and existing test commands. Extend the current provider and reusable workflows where practical.
2. **Define gate intent.** Assign each check a purpose: fast correctness, integration confidence, release acceptance, scheduled monitoring, or informational diagnostics. Record which events require which result.
3. **Preserve deterministic setup.** Use lockfile-driven installation, explicit runtime versions, and the same project commands developers use. Cache reusable dependencies by lockfile and runtime without caching mutable test state.
4. **Structure the test graph.** Run fast checks early, place independent jobs in parallel, and keep integration or end-to-end dependencies explicit. Use path filtering only with a documented fallback for shared files and required checks.
5. **Design shards carefully.** Balance by observed duration when data exists, preserve per-shard isolation, and expose shard index in artifacts. Ensure aggregation accounts for every expected shard.
6. **Apply least privilege.** Start with read-only repository permissions and add narrowly scoped capabilities where needed. Keep secrets and write tokens out of untrusted build steps and forked code paths.
7. **Capture diagnostic artifacts.** Publish machine-readable results, logs, traces, screenshots, runtime versions, and failure metadata on relevant outcomes. Respect retention and redaction policy.
8. **Make retry semantics visible.** Distinguish infrastructure retry from test retry, retain all attempts, and prevent a later green attempt from hiding the initial failure in reliability metrics.
9. **Add deployment verification.** Use environment-specific readiness and smoke checks with owned synthetic data, explicit timeout, and safe cleanup. Connect release rollback signals to observable health and existing deployment controls.
10. **Exercise the pipeline.** Validate syntax, run focused branch or workflow-dispatch checks where authorized, and inspect event context, job graph, gate visibility, artifacts, and total duration.
11. **Document operations.** Record owners, dashboard location, failure triage route, quarantine behavior, and recovery procedure for stuck or invalid required checks.

## Output

- Minimal pipeline changes with trigger, permission, dependency, and gate rationale.
- Test-stage map including sharding, artifacts, retries, and expected duration.
- Deployment verification and rollback-signal notes where in scope.
- Operational handoff with owners and failure triage routes.
- Evidence ledger distinguishing proposed, authored, unrun, executed, passed, failed, skipped, and blocked pipeline checks with reasons.

## Verification

- Required branch checks map to stable job names and expected event triggers.
- Installation follows lockfiles and declared runtime versions.
- Each expected shard reports a result to the aggregate gate.
- Failed jobs retain actionable logs and framework-native result files.
- Untrusted code paths have no unnecessary secrets or write permissions.
- Retry attempts and first-attempt failures remain inspectable.
- Path filters include shared configuration and required-check fallback behavior.
- Deployment checks verify readiness and behavior with bounded timeouts.
- Proposed pipeline changes are not described as passing until observed in CI.

## References

- [Guide: stage matrix, workflow template, and failure evidence](references/guide.md)

## Related Skills

- `test-reliability`
- `test-environments`
- `test-data-management`
- `shift-left-testing`
- `release-readiness`
- `production-testing`
- `quality-metrics`

## Anti-Patterns

- DO NOT introduce a second test runner or command path solely for CI.
- DO NOT expose deployment credentials to untrusted pull-request code.
- DO NOT mark a pipeline healthy from the final retry alone.
- DO NOT use path filters that leave required checks perpetually pending.
- NEVER cache mutable databases, credentials, or test-owned state as dependencies.
- MUST NOT claim a workflow passes from local syntax validation alone.
- DO NOT add broad end-to-end jobs without artifacts, timeouts, and ownership.
