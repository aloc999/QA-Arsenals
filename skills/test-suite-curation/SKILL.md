---
name: test-suite-curation
description: Audits regression suites with coverage mapping, duplication analysis, runtime cost, failure history, and ownership evidence to recommend tiering, quarantine, automation transfer, or retirement. Use when asked to prune tests, audit suite health, or reduce CI time.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: process
---

# Test Suite Curation

Improve the value, speed, and trust of a test suite through evidence-based retention decisions rather than arbitrary deletion.

## When to Use

- CI runtime or maintenance cost is too high.
- A regression suite has duplicated, stale, or low-value checks.
- A migration requires deciding what to carry forward.
- Flaky tests undermine release confidence.
- Ownership or product scope changed.

## Inputs

- Suite inventory, tests, tags, runtime, and `.agents/qa-context.md` when present.
- CI history, failure and retry rates, flaky classifications, and quarantine state.
- Coverage mapping, requirement traceability, and defect-detection history.
- Code and product ownership, roadmap, and deprecation plans.
- Automation framework capabilities and migration constraints.
- Team policy for archive, delete, and quarantine actions.

## Workflow

1. Define the decision: runtime target, maintenance reduction, migration scope, or trust improvement.
2. Inventory tests with path, level, owner, tags, runtime, trigger, and current execution state.
3. Map tests to requirements, risks, and defect-detection history where mappings exist.
4. Cluster similar setup, steps, and assertions to find duplicates and candidate parameterization.
5. Identify checks whose risk is covered by a cheaper level and propose transfer rather than simple deletion.
6. Analyze failure history to distinguish product defects, flakiness, environment blocks, and weak oracles.
7. Classify each test as smoke, core, extended, exploratory-derived, obsolete, or redundant with rationale.
8. Recommend tiering, quarantine, repair, automation transfer, or archive with expected runtime and risk effect.
9. Pilot changes on one suite, run healthy and regression evidence, and review with owners before broad action.
10. Record the final inventory, decisions, owners, revisit dates, and any preserved historical evidence.

## Output

- An evidence-based suite inventory with tiers and ownership.
- A duplicate and coverage-overlap analysis.
- A change plan for repair, transfer, quarantine, or archive with expected benefit.
- Pilot results comparing runtime, failure detection, and maintenance cost.
- An updated traceability record and revisit schedule.

## Verification

- Confirm deletion candidates have current coverage elsewhere or an accepted risk.
- Verify transferred checks actually run at the new level.
- Measure runtime before and after on comparable infrastructure.
- Quarantine flaky tests with owner and revisit rather than silently deleting.
- Review archive actions with test and product owners.
- Preserve defect-detection history where it informs future risk.

## References

- [Practical templates and field checklist](references/guide.md)

## Related Skills

- test-code-review
- test-reliability
- coverage-analysis
- test-migration
- ci-cd-testing

## Anti-Patterns

- DO NOT delete failing tests to obtain a green pipeline.
- MUST NOT remove checks because their requirement mapping is undocumented.
- NEVER claim runtime savings without a comparable measurement.
- DO NOT leave quarantined tests indefinitely without an owner.
- MUST NOT assume a cheaper-level check exists before verifying it.
