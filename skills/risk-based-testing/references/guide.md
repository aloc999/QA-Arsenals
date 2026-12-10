# Risk-Based Testing Guide

Use these scales and templates to make prioritization discussable. The example is synthetic and contains proposed activities, not observed results.

## Risk Register Template

| ID | Cause → event → impact | Affected users/assets | L | I | Uncertainty | Existing controls and evidence | Treatment | Owner | Residual decision |
|---|---|---|---:|---:|---|---|---|---|---|
| R-01 | [specific cause and failure mode] | [segment/journey/data] | [1–4] | [1–4] | [low/med/high + why] | [current control + dated result] | [test/design/monitor/accept] | [role] | [open/accepted/escalated] |

Add source links, revision, review date, and activation triggers beneath the table. Preserve superseded ratings in a change log.

## Rating Scales

### Likelihood Within the Stated Horizon

| Score | Anchor | Evidence examples |
|---:|---|---|
| 1 | Unusual conditions and strong controls; no relevant recent signal | Stable interface, reliable preventive control, low exposure |
| 2 | Plausible under known conditions | Similar historical defect, moderate change, partial controls |
| 3 | Expected in some realistic uses or deployments | Repeated defects, complex interaction, weak detection |
| 4 | Frequent, already observed, or highly exposed | Current reproduction, active incident, broad uncontrolled exposure |

### Impact on Users or the Business

| Score | Anchor | Considerations |
|---:|---|---|
| 1 | Minor inconvenience with easy recovery | Limited segment, reversible cosmetic effect |
| 2 | Material workflow degradation with workaround | Support burden, temporary delay, limited data effect |
| 3 | Serious journey failure or difficult recovery | Financial discrepancy, privacy exposure, major availability loss |
| 4 | Severe or widespread harm | Safety issue, irreversible corruption, systemic outage, major obligation breach |

Use domain-specific anchors when available. Score impact independently of how easy the bug is to fix.

## Priority and Confidence

A simple discussion aid is `exposure = likelihood × impact`. Use the result as a band, not a measurement of expected loss.

| Exposure | Initial treatment posture |
|---:|---|
| 1–3 | Monitor or select a cheap diagnostic signal |
| 4–7 | Targeted testing proportional to uncertainty |
| 8–11 | Multiple complementary controls and explicit review |
| 12–16 | Immediate stakeholder attention and release-relevant evidence |

Apply modifiers visibly:

- **High uncertainty:** add an investigation to improve the rating before relying on it.
- **Weak detectability:** strengthen observability or exploratory depth.
- **Difficult recovery:** increase prevention and rollback rehearsal even when likelihood is moderate.
- **Strong current control:** record its evidence and failure modes instead of automatically reducing priority.

## Effort Allocation Canvas

| Risk group | Time allocation | Response and depth | Stop/review condition |
|---|---:|---|---|
| [highest exposure] | [hours/%] | [integrated checks + exploratory charter + monitoring] | [evidence or new question] |
| [uncertain boundary] | [hours/%] | [small diagnostic spike] | [rating confirmed/revised] |
| [lower exposure regression] | [hours/%] | [existing fast checks sampled by change relevance] | [failure or scope shift] |
| Reserve for triage | [hours/%] | [reproduction, evidence capture, re-ranking] | [reserve threshold] |

Keep a triage reserve. A schedule that consumes the entire timebox before examining unexpected behavior cannot adapt to risk.

## Treatment-to-Evidence Map

| Risk | Proposed control | Authored artifact | Executed evidence | Remaining exposure |
|---|---|---|---|---|
| [R-ID] | [candidate check/control] | [path/revision or pending] | [run/report or unrun] | [explicit behavior/segment] |

Use detailed states in the execution ledger:

- **Proposed:** a candidate treatment under review.
- **Authored:** a test or control artifact exists, with no implied execution.
- **Executed → passed/failed:** observed result with build, environment, and artifact.
- **Skipped:** deliberately deferred with approval and rationale.
- **Blocked:** a named precondition prevents execution.
- **Unrun:** execution remains pending without a skip decision.

Residual risk should mention failed, skipped, blocked, and unrun coverage separately because each changes the decision differently.

## Synthetic Prioritization Example

Change: an existing invoicing service adds asynchronous tax recalculation.

| ID | Risk statement | L | I | Initial response |
|---|---|---:|---:|---|
| R1 | Retry handling may apply recalculation twice, causing incorrect customer totals | 3 | 4 | Check idempotency at the processing boundary and rehearse reconciliation |
| R2 | New currency rounding may diverge at half-unit boundaries, causing small systematic discrepancies | 2 | 3 | Adapt current calculation checks and explore currency boundaries |
| R3 | Provider timeout may leave invoice state stale, delaying rather than losing an invoice | 3 | 2 | Inject timeout and inspect recovery and displayed status |

These ratings illustrate documentation format only. A real register would cite architecture, usage, defect history, controls, and stakeholder judgment.

## Calibration Prompts

- What actual user harm occurs, and how quickly can it be detected?
- Which population bears the impact, including administrators and support staff?
- What evidence supports likelihood beyond team familiarity?
- Can existing controls fail together with the new behavior?
- Is the proposed test capable of observing this failure mode?
- What scope is exposed if the item is deferred?
- Which new result would raise or lower the rating?

## Re-Ranking Log

| Risk | Previous rating | New rating | Trigger and evidence | Treatment change | Decision owner |
|---|---|---|---|---|---|
| [ID] | [L/I] | [L/I] | [failure, incident, control evidence, scope change] | [delta] | [role] |
