# Database Testing Guide

Migration evidence should describe the starting schema and data, the exact transition, and independently observed results. Examples below are illustrative and unrun until connected to a real project.

## Field Worksheet

```text
Objective: [decision or behavior this work supports]
Scope: [included components and environments]
Revision: [commit, build, or release candidate]
Authorization: [owner, permission, and safety boundary]
Inputs used: [requirements, configuration, data, and reports]
Unknowns: [missing evidence that changes the approach]
Owner: [person or team responsible for follow-up]
Timebox: [start, end, and revisit trigger]
```

## Migration Verification Worksheet

Adapt SQL to the installed dialect and migration runner. Replace placeholder identifiers with synthetic project objects.

```sql
-- Context: [engine/version], [migration], [starting revision], [target revision]
-- Dataset shapes: empty, typical, boundary, legacy, high-cardinality as relevant

-- 1. Baseline: capture objects and representative cardinalities.
SELECT COUNT(*) AS baseline_rows FROM [table_name];
SELECT [key_column], COUNT(*)
FROM [table_name]
GROUP BY [key_column]
HAVING COUNT(*) > 1;

-- 2. Execute through the project migration runner, not by editing this worksheet.
-- Record command, duration, logs, locks, and resulting schema revision.

-- 3. Independently check postconditions.
SELECT COUNT(*) AS migrated_rows FROM [table_name];
SELECT COUNT(*) AS invalid_new_rows
FROM [table_name]
WHERE [new_column] IS NULL;

-- 4. Exercise the constraint with a synthetic invalid write.
-- Expected: statement rejected and transaction remains usable after handling.
INSERT INTO [table_name] ([required_columns])
VALUES ([invalid_boundary_values]);

-- 5. Verify deployment compatibility.
-- Old application operation: [query and expected result]
-- New application operation: [query and expected result]
-- Rollback or forward recovery: [command, expected schema, observed result]

-- 6. Query comparison: save plans with identical engine settings.
EXPLAIN [query_before];
EXPLAIN [query_after];

-- 7. Cleanup: drop only schema/user objects created for this test run.
```

## Execution Checklist

- [ ] Include NULL, empty, duplicate, maximum-length, and legacy values.
- [ ] Test foreign keys and cascading behavior with owned records.
- [ ] Check uniqueness under concurrent writes when the invariant matters.
- [ ] Record transaction state after timeout, deadlock, or connection loss.
- [ ] Validate expansion and contraction phases separately.
- [ ] Compare both query plans and actual returned results.
- [ ] Test restore or forward recovery at the level the deployment runbook supports.
- [ ] Use synthetic values and avoid copying production secrets or personal data.

## Evidence Record

Use one row per check. Attach command, working directory, environment, revision, timestamp, and artifact path for executed work.

| Check | Intended signal | State | Evidence | Next action |
|---|---|---|---|---|
| [identifier] | [behavior or risk] | proposed | [planned command or inspection] | [approval needed] |
| [identifier] | [behavior or risk] | authored / unrun | [file and line] | [run condition] |
| [identifier] | [behavior or risk] | executed / passed | [output and artifact] | [retain or expand] |
| [identifier] | [behavior or risk] | executed / failed | [failure and reproduction] | [triage owner] |
| [identifier] | [behavior or risk] | skipped / blocked | [reason] | [unblock or revisit] |

A retry is another attempt rather than erasure of the original result. Record infrastructure failures separately from product assertion failures.

## Review Checklist

- [ ] Starting and ending schema versions are independently verified.
- [ ] Every migration postcondition has a query or application-level oracle.
- [ ] Invalid operations leave no unintended partial state.
- [ ] Query comparisons document cardinality and engine configuration.
- [ ] Recovery claims have actual execution evidence or remain unrun.
- [ ] Cleanup includes schemas, roles, files, and migration metadata created by the test.
