# Quality Metrics Guide

Start with a decision and retain raw records behind every summary. All values in this guide are synthetic arithmetic examples, not measurements from a real project or claims of executed queries.

## Metric Card Template

```markdown
# Metric: [name]
Decision supported: [decision and expected action]
Owner: [definition owner]  Consumers: [roles]
Question: [what the number can and cannot answer]
Formula: [numerator / denominator, or distribution]
Unit: [count, percentage, duration, rate]
Cohort: [release, service, team, user segment, change set]
Window: [event-time rule, duration, timezone, maturity period]
Inclusions: [records and states]
Exclusions: [records + rationale]
Dimensions: [service, severity, platform, risk, environment]
Sources: [tables/APIs/reports + schema versions]
Query/artifact: [path + revision]
Refresh and retention: [cadence + available history]
Data limitations: [missingness, lag, manual states, sampling]
Validation: [sample reconciliation + evidence state]
Guardrails: [companion measures and gaming risk]
Review/retirement trigger: [date or behavior]
```

## Candidate Measures

| Measure | Transparent definition | Interpretation boundary |
|---|---|---|
| Post-release detection share | Confirmed defects in a fixed release cohort first detected after release ÷ all confirmed defects in that cohort discovered by a fixed maturity date | A lower share can reflect detection, reporting, usage, or release composition; segment by severity |
| Executed pass rate | Executed checks with passed outcome ÷ all executed applicable checks in the same run cohort | Excludes blocked and unrun from the denominator and reports skipped separately; not a product quality score |
| Scenario evidence completeness | In-scope scenarios with an executed result ÷ all in-scope scenarios | Passed and failed both count as evidence; the companion failure count remains visible |
| Requirement evidence coverage | In-scope requirements linked to at least one current executed check ÷ all in-scope requirements | Link quality and test effectiveness require separate review |
| Repeat-outcome instability | Controlled repeated runs with inconsistent outcomes ÷ all controlled repeated runs for the same revision and conditions | Requires a deliberate repeat design; ordinary CI retries are a biased sample |
| Feedback duration | Percentiles of elapsed time from defined triggering event to usable result | Show distribution and queue time; avoid relying on a mean |
| Defect reopen share | Reopened confirmed defects ÷ resolved confirmed defects eligible for reopening in the same mature cohort | Reopen rules and observation windows must be consistent |
| Change failure incidence | Changes linked to a defined production failure class ÷ eligible deployed changes | Define failure class and attribution window before trending |

Use only measures tied to a current decision. A small, well-defined set is easier to govern than a comprehensive catalogue.

## Cohort and Window Rules

- Anchor release metrics to the release candidate actually deployed, not merely the planning label.
- Use event time consistently: creation, detection, deployment, resolution, and test completion answer different questions.
- Let cohorts mature before comparing post-release detection; show recent immature windows separately.
- Keep raw counts beside ratios so small denominators remain visible.
- Compare segments with compatible definitions and note changes in source instrumentation.
- Distinguish test case identity from execution identity; reruns add executions, not necessarily new scenarios.
- Preserve failed, skipped, blocked, and unrun as separate categories in the source query and presentation.

## Synthetic Arithmetic Example

A hypothetical release cohort has 24 in-scope scenarios. The ledger contains 16 passed, 2 failed, 1 skipped, 3 blocked, and 2 unrun scenarios.

- Executed count is 18 because passed and failed are executed outcomes.
- Executed pass rate is `16 / 18 = 88.9%`.
- Scenario evidence completeness is `18 / 24 = 75.0%`.
- Skipped share of scope is `1 / 24 = 4.2%`.
- Blocked and unrun remain 3 and 2 respectively; they are not relabeled as failures or passes.

These calculations demonstrate denominator discipline only. They do not indicate release readiness or describe actual test execution.

## Sample Reconciliation Worksheet

| Record IDs included | Expected source count | Metric input count | Difference | Explanation and correction | Validator/evidence |
|---|---:|---:|---:|---|---|
| [stable sample IDs] | [count] | [count] | [count] | [timezone, duplicate, state mapping, etc.] | [name + artifact] |

For a ratio, reconcile numerator and denominator independently. Store query revision, extraction timestamp, filters, and source snapshot alongside the result.

## Query Validation Ledger

| Validation | Purpose | State | Evidence/reason | Effect on metric |
|---|---|---|---|---|
| [schema/profile query] | [understand available data] | proposed | [planned query path] | [none yet] |
| [sample calculation] | [reconcile formula] | executed → passed | [query output + reviewer] | [supports current definition] |
| [late-arrival check] | [measure window maturity] | executed → failed | [mismatch details] | [definition/query correction] |
| [optional segment] | [compare dimensions] | skipped | [decision rationale] | [segment not reported] |
| [archive source] | [extend baseline] | blocked | [access precondition] | [shortened trend window] |
| [target validation] | [assess feasibility] | unrun | [awaiting baseline] | [target remains proposed] |

## Interpretation Canvas

```markdown
Observed movement: [value, counts, window, segment]
Concurrent changes: [release scope, usage, instrumentation, staffing, test changes]
Likely explanations: [multiple hypotheses + evidence for each]
Data-quality concerns: [freshness, missingness, maturity]
Decision impact: [action, no action, or investigation]
Guardrails checked: [companion measures]
Next observation: [what would confirm or reject each hypothesis]
```

## Metric Governance Checklist

- [ ] Each metric supports a named decision and owner.
- [ ] Formula, cohort, window, filters, and exclusions are versioned.
- [ ] Current values cite executed calculations and retained output.
- [ ] Raw counts and data coverage accompany percentages.
- [ ] Partial periods and definition changes are visible.
- [ ] Failed, skipped, blocked, and unrun validations have separate effects on confidence.
- [ ] Targets include guardrails and a review date.
- [ ] Metrics without decision value have a retirement trigger.
