---
name: test-migration
description: Migrates test suites incrementally between frameworks while preserving behavior, coverage, runtime, reporting, and CI gates. Use when asked to migrate Selenium, Cypress, Jest, Mocha, or Protractor tests to another stack.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: advanced
---

# Test Migration

Move value, not syntax: retain behavioral coverage and improve maintainability through incremental, evidence-backed migration slices.

## When to Use

- A team commits to a framework migration.
- An unsupported framework blocks upgrades or hiring.
- A flaky legacy suite needs redesign during migration.
- A monorepo needs a pilot before broad migration.
- CI cost or runtime motivates a new runner.

## Inputs

- Source and target framework versions, installed plugins, and `.agents/qa-context.md` when present.
- Suite inventory, runtime, flaky rates, coverage mapping, and CI gates.
- Behavior contracts, fixtures, factories, and environment setup.
- Team conventions, review process, and capacity.
- Historical failures and defect-detection value.
- Rollback and parallel-run constraints.

## Workflow

1. Choose a small representative slice covering setup, assertions, async behavior, mocking, and reporting differences.
2. Write a migration charter with target framework version, directory layout, parallelism, reporting, and success criteria.
3. Build target infrastructure and CI job without deleting the source suite.
4. Translate one test at a time around behavior and oracles, not line-by-line syntax.
5. Replace framework-specific idioms with target-native patterns: fixtures, auto-waiting, context isolation, and reporters.
6. Preserve test-data setup and cleanup semantics; refactor only where the target provides a safer idiom.
7. Run source and migrated tests against the same revision and data, comparing outcomes and diagnostics.
8. Track coverage parity, runtime, flakiness, and defects caught by each suite.
9. Migrate by feature or directory once the pilot demonstrates parity; keep old and new suites temporarily separated.
10. Retire source tests after confidence evidence, review, and CI migration; record historical defect value and limitations.

## Output

- A migration charter and slice plan.
- Migrated tests using target-native patterns with preserved oracles.
- Source-versus-target comparison evidence for the same revision.
- A coverage, runtime, and flakiness parity report.
- A retirement plan with rollback and historical notes.

## Verification

- Compare source and target results on the same revision and environment.
- Verify no assertion was weakened merely to pass the new runner.
- Measure runtime and flakiness over repeated runs.
- Check CI gates, artifacts, and reporting parity.
- Confirm source tests retire only after confidence criteria are met.
- Record defect-detection differences observed during migration.

## References

- [Practical templates and field checklist](references/guide.md)

## Related Skills

- playwright-automation
- cypress-automation
- unit-testing
- test-suite-curation
- ci-cd-testing

## Anti-Patterns

- DO NOT delete source tests before target equivalents are executed.
- MUST NOT mechanically translate syntax while weakening oracles or setup.
- NEVER migrate the whole suite in one unreviewable change.
- DO NOT ignore new flakiness introduced by runner differences.
- MUST NOT claim coverage parity without comparing mapped behaviors.
