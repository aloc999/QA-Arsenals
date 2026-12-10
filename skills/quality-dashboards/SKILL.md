---
name: quality-dashboards
description: Designs and validates role-focused quality dashboards that turn governed metrics and current evidence into visible decisions, exceptions, trends, and drill-downs when asked to build a QA dashboard, improve release-health reporting, visualize test status, or create stakeholder quality reporting.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: metrics
---

# Quality Dashboards

Present quality evidence for a specific audience and decision while exposing freshness, limitations, and unresolved risk.

## When to Use

- Responding to “build a quality dashboard”, “visualize test status”, or “show release health”.
- Consolidating governed metrics, execution evidence, incidents, and residual risks for stakeholders.
- Redesigning a dashboard that is noisy, stale, misleading, or disconnected from actions.
- Creating team, release, operational, or executive views with appropriate detail and access.
- Validating dashboard panels against their source records and metric definitions.

## Inputs

- Audience, decisions, review cadence, action owners, and expected drill-down path.
- Governed metric cards, source queries, execution ledgers, risks, and release scope.
- Dashboard platform, existing reports, data refresh limits, and retention windows.
- Access controls, data classification, privacy requirements, and sharing destinations.
- Threshold hypotheses, baseline trends, known source incidents, and annotation sources.
- Current panel validation results and user feedback when adapting an existing dashboard.

## Workflow

1. Identify one primary audience and the decisions the dashboard must support at each review cadence.
2. Inventory existing dashboards and reusable governed definitions before adding another reporting surface.
3. Choose a small decision-oriented panel set covering outcomes, evidence completeness, failures, and residual risk.
4. Specify each panel's metric version, source, window, dimensions, visualization, thresholds, and drill-down.
5. Prototype with clearly labeled synthetic or historical data and collect feedback on the decisions enabled.
6. Implement within existing platform conventions, with role-appropriate access and minimal sensitive detail.
7. Validate panel values against source samples, refresh behavior, timezone handling, and empty or partial states.
8. Display last successful refresh, source health, metric caveats, and distinct failed, skipped, blocked, and unrun evidence.
9. Publish ownership, operating instructions, alert or escalation paths, and revision history.
10. Review usage and decision outcomes, then revise or retire panels that no longer support action.

## Output

- A dashboard specification with audience, decisions, layout, panels, definitions, and drill-down routes.
- An implemented or prototyped dashboard labeled with its actual state and data provenance.
- A validation ledger distinguishing proposed, authored, executed, passed, failed, skipped, blocked, and unrun checks.
- A freshness and source-health model covering empty, stale, partial, and unavailable states.
- An ownership and review guide with access rules, annotations, response actions, and retirement criteria.

## Verification

- Reconcile each current panel with its governed metric card and an independent source sample.
- Verify filters, cohort, timezone, and maturity window remain consistent across summary and drill-down views.
- Test rendering for zero records, missing sources, stale data, long labels, and small screens.
- Confirm viewers can reach an owner or underlying evidence without accessing unnecessary sensitive data.
- Check failed, skipped, blocked, and unrun checks are visually and semantically distinct.
- Observe a representative user interpreting the prototype and record any incorrect decision inference.

## References

- [guide](references/guide.md)

## Related Skills

- quality-metrics
- coverage-analysis
- release-readiness
- observability-testing
- synthetic-monitoring
- test-reliability

## Anti-Patterns

- DO NOT use red, amber, and green as the only way to communicate state or severity.
- MUST NOT show a current value from an unexecuted query or synthetic prototype as project evidence.
- NEVER hide stale data, blocked sources, or unrun scope behind an overall green indicator.
- DO NOT create a separate dashboard for every audience when filtering an existing view is sufficient.
- MUST NOT expose customer data, secrets, or unrestricted defect detail through shared panels.
