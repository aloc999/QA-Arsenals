# Quality Dashboards Guide

Start with the audience's next decision. All layout values and examples below are synthetic and remain prototypes until connected to validated project sources.

## Dashboard Specification Template

```markdown
# Dashboard: [name]
Audience: [primary roles]  Decisions: [specific decisions]
Review cadence: [event/daily/weekly/release]
Owner: [content owner]  Platform owner: [technical owner]
Scope: [product/release/services and revision]
Data classification: [classification + permitted viewers]
Sources: [governed metrics, ledgers, incidents, annotations]
Freshness expectation: [per source]
Summary response: [what viewers do for each exception]
Drill-down: [source or detailed report + access rule]
Change history: [definition/layout revisions]
Retirement review: [date or usage trigger]
```

## Panel Contract

| Field | Required content |
|---|---|
| Panel ID/title | [stable ID and question-oriented title] |
| Decision | [action the panel informs] |
| Metric version | [governed card + effective date] |
| Source/query | [path, revision, refresh cadence] |
| Cohort/window | [release, event-time rule, timezone, maturity] |
| Display | [type, raw counts, units, comparison, annotation] |
| States | [normal, threshold, no data, stale, source error] |
| Drill-down | [filtered records or evidence location] |
| Owner/action | [person or role and expected response] |
| Validation | [state + artifact + reviewer] |

## Release Decision Wireframe

```text
┌ Release identity / revision / decision owner / data freshness ┐
├ Evidence completeness ─── Executed pass rate ─── Open failures ┤
│ raw counts + scope       raw counts + window    severity/age   │
├ Blocked ─── Skipped ─── Unrun ─── High residual risks           ┤
│ precondition/owner       rationale/approval     exposed scope  │
├ Trend with release annotations ──────────────────────────────────┤
│ definition changes and immature windows labeled                 │
├ Required actions / owner / due / evidence drill-down             ┤
└ Source health and metric caveats ────────────────────────────────┘
```

The layout intentionally separates execution outcomes from evidence availability. A high pass rate beside low evidence completeness signals unresolved scope rather than a simple success story.

## Audience Variations

| Audience | Lead with | Drill into | Review trigger |
|---|---|---|---|
| Delivery team | Current failures, flaky signals, blocked setup, feedback delay | Run logs, revision, owning component | During delivery and triage |
| Release owner | Evidence completeness, high residual risks, exceptions, deployment outcome | Scenario ledger and accepted exceptions | Release checkpoints |
| Product leader | User-impacting incidents, critical journey signals, trend and exposure | Segment, severity, release annotation | Product review |
| Operations | Service health, synthetic failures, detection and recovery behavior | Traces, runbooks, deployment events | Operational review |
| Governance | Required controls, evidence exceptions, overdue actions | Signed evidence and expiry | Obligation schedule |

Reuse governed metric definitions across audiences even when visual density differs.

## State Semantics

| State | Minimum presentation |
|---|---|
| Executed → passed | Count/value, run identity, build, environment, completion time |
| Executed → failed | Count/value, failure details link, triage owner, age |
| Skipped | Count, deliberate rationale, approver, revisit trigger |
| Blocked | Count, missing precondition, remediation owner, age |
| Unrun | Count, pending execution condition, exposed scope |
| No source data | “No records in selected cohort” with filter summary |
| Stale | Last successful refresh and age; previous value labeled historical |
| Source error | Plain-language source status and owner, without a fabricated zero |

Use text and icons in addition to color. Keep state definitions stable across panels.

## Synthetic Prototype Data

| Scenario scope | Executed passed | Executed failed | Skipped | Blocked | Unrun |
|---:|---:|---:|---:|---:|---:|
| 20 | 12 | 2 | 1 | 3 | 2 |

A prototype could display evidence completeness as 14/20 and executed pass rate as 12/14, each beside raw counts. The 1 skipped, 3 blocked, and 2 unrun scenarios stay visible independently. These values are interface-design fixtures only and make no claim about an actual release.

## Panel Validation Ledger

| Check | State | Evidence/reason | Required response |
|---|---|---|---|
| [summary vs source sample] | executed → passed | [reconciliation artifact + timestamp] | [publish/maintain] |
| [filter consistency] | executed → failed | [different cohort evidence] | [correct query and revalidate] |
| [small-screen review] | authored | [prototype revision] | [usability review pending] |
| [archived comparison] | blocked | [archive access missing] | [limit trend and label window] |
| [secondary segment] | skipped | [not needed for current decision] | [retain activation trigger] |
| [alert threshold] | proposed | [baseline not reviewed] | [validate before notification] |

An authored dashboard configuration is not a validated panel. A passed validation is specific to a named check, source, and revision.

## Accessibility and Comprehension Checklist

- [ ] Every color-coded state also has text, shape, or icon meaning.
- [ ] Axis labels, units, raw counts, windows, and filters are readable.
- [ ] Trends include annotations for instrumentation and definition changes.
- [ ] Empty and zero are distinct states.
- [ ] Tables and drill-downs support keyboard navigation where the platform allows.
- [ ] Sensitive details are replaced with safe identifiers and role-based links.
- [ ] A representative viewer can explain the next action without coaching.

## Operating Review

At each review, record which decision changed, which panel supported it, and which panels received no use. Investigate stale or contradictory panels before adding visual polish. Archive a dashboard when its decision disappears or another governed view fully serves the same audience.
