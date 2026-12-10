---
name: quality-metrics
description: Defines, validates, and interprets decision-oriented quality metrics with explicit formulas, denominators, windows, segmentation, provenance, and limitations when asked for QA KPIs, test effectiveness measures, defect trends, release quality metrics, or help understanding a quality number.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: metrics
---

# Quality Metrics

Create trustworthy measures that support a named quality decision while keeping data limits and behavior incentives visible.

## When to Use

- Responding to “quality metrics”, “QA KPIs”, “measure test effectiveness”, or “why did this metric change?”.
- Establishing consistent definitions across teams, releases, repositories, or reporting tools.
- Investigating defect escape, test reliability, feedback time, coverage, or production quality trends.
- Replacing vanity counts and unexplained targets with measures tied to decisions.
- Validating the data quality behind an existing dashboard or release summary.

## Inputs

- Decision, audience, product scope, reporting period, and comparison baseline.
- Metric purpose and the action expected from movement in either direction.
- Source systems, schemas, query permissions, timestamps, and revision identifiers.
- Existing definitions for defects, tests, executions, environments, severity, and outcomes.
- Data retention, missingness, duplicates, manual overrides, and known collection biases.
- Existing strategy, plans, execution ledgers, incident records, and coverage maps.

## Workflow

1. Write the decision or question before selecting a metric, and identify the intended action threshold.
2. Create a metric card with formula, unit, numerator, denominator, cohort, time window, filters, owner, and source.
3. Reuse existing project definitions where sound and document any semantic differences before comparison.
4. Profile source data for duplicates, missing states, late updates, timezone handling, and partial windows.
5. Validate calculations on a small traceable sample and record whether each query is proposed, executed, passed, failed, skipped, blocked, or unrun.
6. Establish a baseline and show distributions or segments when an average conceals important variation.
7. Interpret movement alongside product change, test activity, incidents, and qualitative evidence.
8. Set targets as decision hypotheses with review dates, guardrail metrics, and anti-gaming considerations.
9. Publish refresh time, coverage of the underlying data, known limitations, and unresolved anomalies.
10. Review whether the metric still changes decisions; revise definitions with versioned effective dates.

## Output

- A versioned metric dictionary linked to decisions, owners, formulas, source queries, and limitations.
- Reproducible calculation notes with source revisions, filters, timezones, and validation samples.
- Baseline and trend interpretations segmented by meaningful product or risk dimensions.
- Data-quality exceptions and query ledger distinguishing proposed, executed, failed, skipped, blocked, and unrun work.
- Recommended actions, guardrails, target hypotheses, and a metric review or retirement schedule.

## Verification

- Recalculate a small sample independently from source records and reconcile every difference.
- Verify numerator and denominator use compatible cohorts, windows, and exclusion rules.
- Confirm percentages retain raw counts and that partial periods are visibly labeled.
- Check that an executed query and its output support every reported current value.
- Review failed queries, skipped validations, and blocked sources separately in the confidence assessment.
- Challenge each metric with a gaming scenario and a plausible alternative explanation for movement.

## References

- [guide](references/guide.md)

## Related Skills

- quality-dashboards
- coverage-analysis
- test-reliability
- release-readiness
- quality-postmortem
- observability-testing

## Anti-Patterns

- DO NOT rank people or teams using raw defect or test counts without context.
- MUST NOT report a percentage when its denominator or source window is unclear.
- NEVER label a proposed query or synthetic example as an executed project measurement.
- DO NOT hide missing, late, or filtered data inside a reassuring trend line.
- MUST NOT combine failed, skipped, blocked, and unrun validation into one status.
