---
name: database-testing
description: Validates database schema, constraints, transactions, migrations, rollback, and query behavior with controlled data. Use when asked about database testing, SQL regression, migration safety, data integrity, or query performance.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: specialized
---

# Database Testing

Prove data correctness and migration behavior through reversible, revision-specific checks on isolated or explicitly authorized databases.

## When to Use

- A schema migration needs forward, rollback, or expansion-validation coverage.
- Constraints, transactions, or isolation behavior changes.
- A data defect needs reproducible SQL or application-level checks.
- Seed data, referential integrity, or archival behavior needs verification.
- A critical query needs plan and latency regression evidence.

## Inputs

- Database engine and version, schema ownership, migration tool, and `.agents/qa-context.md` when present.
- Entity relationships, invariants, constraints, transactions, and expected query contracts.
- Production-like synthetic dataset shape and authorized environment.
- Existing migration, seed, backup, restore, and integration-test tooling.
- Data volumes, cardinality, indexes, query plans, and performance budgets.
- Rollback, backup, recovery, and data-retention requirements.

## Workflow

1. Identify the database engine, installed migration tool, target revision, and permitted environment.
2. Translate data invariants and migration requirements into observable preconditions and postconditions.
3. Create an isolated database or schema with synthetic data and explicit ownership.
4. Capture baseline schema, row counts, constraints, indexes, and representative query plans.
5. Test the forward migration on empty, typical, boundary, and legacy-shaped data as relevant.
6. Verify rollback or forward-recovery behavior against the actual deployment compatibility contract.
7. Exercise constraint violations, concurrent transactions where relevant, retries, and application error handling.
8. Validate application reads and writes during expansion and contraction phases when zero-downtime deployment is required.
9. Measure critical queries with representative cardinality and compare plans under the same engine settings.
10. Clean up owned resources and retain migration logs, query evidence, and all unrun recovery scenarios.

## Output

- A migration and invariant test matrix with explicit dataset shapes.
- Reusable schema, constraint, transaction, or query regression checks.
- Forward, rollback, and application-compatibility evidence with exact engine versions.
- Query-plan and latency comparisons with dataset and execution context.
- Cleanup results, residual recovery risks, and unrun scenarios.

## Verification

- Confirm migrations actually ran against the intended database and revision.
- Verify postconditions with independent SQL rather than only migration exit codes.
- Test invalid writes and confirm transaction state after failures.
- Compare query performance using representative data distribution.
- Exercise old and new application compatibility when deployment requires it.
- Confirm test schemas, users, and records were removed or retained by design.

## References

- [Practical templates and field checklist](references/guide.md)

## Related Skills

- integration-testing
- api-testing
- test-data-management
- test-environments
- performance-testing

## Anti-Patterns

- DO NOT run experimental migrations against production or shared developer data without authorization.
- MUST NOT treat a successful migration exit code as proof of data correctness.
- NEVER measure query performance on an unrepresentative empty dataset.
- DO NOT assume rollback is safe when the deployment contract requires forward recovery.
- MUST NOT leave privileged test users or synthetic records behind unintentionally.
