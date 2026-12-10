# Bug Triage Guide

Adapt field names and thresholds to the tracker and product rubric. All example values are placeholders, not observed findings.

## Triage Record Template

```yaml
defect_id: "<tracker-id>"
intake_source: "<link>"
normalized_summary: "<actor> cannot <goal> when <trigger>; observes <actual>"
expected: "<behavior and source>"
actual: "<observed behavior and artifact>"
classification: product | test | environment | deployment | unknown
build: "<version, digest, or working-tree description>"
environment: "<service versions, runtime, region, feature flags>"
scope:
  users: "<reported population and source>"
  frequency: "<reproduced count, observed rate, or unknown>"
  duration: "<first and most recent observation>"
  transactions: "<critical journey or data affected>"
  recoverability: "<automatic, workaround, manual repair, unknown>"
  workaround: "<verified steps or none supplied>"
severity: "<project label>"
severity_rationale: "<impact evidence>"
priority: "<project label>"
priority_rationale: "<release and scheduling context>"
reproducibility: reproduced | intermittent | single-observation | not-attempted
owner: "<component team>"
next_action: "<one action>"
next_action_owner: "<person or team>"
review_at: "<milestone or date>"
```

## Impact Rubric Worksheet

Score dimensions separately before selecting the project's severity label. A numeric total is optional and should follow local practice.

| Dimension | Evidence to capture | Questions that change impact |
|---|---|---|
| Reach | Affected accounts, sessions, platforms | One internal tester or all active customers? |
| Criticality | Journey, data type, regulatory obligation | Does it block payment, safety, access, or reporting? |
| Persistence | Automatic recovery and repeat rate | Does a refresh recover, or is state damaged? |
| Data effect | Corruption, disclosure, loss, none observed | Is repair required and is scope measurable? |
| Workaround | Verified steps and operational cost | Can normal users complete the journey? |
| Exposure | External reachability and required privileges | Is sensitive data or control exposed? |
| Timing | First seen, release window, active campaign | Is impact currently expanding? |

Use `unknown` where evidence is absent. A high-impact possibility can drive an investigation action without being recorded as confirmed impact.

## Deduplication Comparison

| Signal | Strong relationship | Insufficient alone |
|---|---|---|
| Trigger | Same minimal state and action | Same broad feature |
| Symptom | Same user-visible incorrect result | Same generic error text |
| Component | Same implicated code path or service | Same product area |
| Version range | Same first bad and first fixed build | Both occur on latest build |
| Diagnostic | Matching causal identifiers across artifacts | Matching log severity |
| Fix verification | One change resolves both minimal reproductions | Similar proposed fix |

```text
candidate_pair: <defect-a> / <defect-b>
shared_evidence: ["<specific signal>"]
differences: ["<scope, trigger, or behavior>"]
decision: duplicate | related | split | needs-evidence
confidence: high | medium | low
validation_step: "<reproduction or fix verification that can resolve uncertainty>"
```

## Reproduction Status Rules

- `reproduced`: an executor observed the expected defect signature and recorded build, environment, and steps.
- `intermittent`: multiple attempts produced both occurrences and non-occurrences; include counts and timing.
- `single-observation`: the original evidence exists, with no independent repetition yet.
- `not-attempted`: intake analysis only; detailed steps do not change this status.
- `blocked`: an attempt could not start or finish because of a named dependency.
- `skipped`: an attempt was deliberately excluded, with rationale and revisit condition.

## Triage Comment Templates

### Actionable Intake

```text
Triage: <severity> / <priority>; component <component>; owner <team>.
Evidence: <build/environment> shows <actual> after <minimal trigger>.
Impact: <confirmed scope>; workaround <verified state>.
Reproduction: <status, attempts, artifact links>.
Next: <owner> to <specific action> by <milestone>.
Open: <single highest-value missing fact>.
```

### Duplicate Candidate

```text
Potential duplicate of <id>: both share <trigger>, <component>, and <diagnostic>.
Current difference: <meaningful difference>.
Keeping separate pending <validation step>; merge decision owner: <owner>.
```

### Routing With Uncertain Cause

```text
Current classification: unknown. The failing check implicates <boundary>, but product,
test, and environment causes remain open. Routing to <owner> for <diagnostic action>.
Evidence needed: <artifact or comparison>. This label does not assert root cause.
```

## Evidence Ledger

| Check | State | Outcome | Command / action | Environment | Artifact | Reason |
|---|---|---|---|---|---|---|
| Minimal reproduction | executed | failed | `<steps>` | `<env>` | `<trace>` | defect signature observed |
| Control on prior build | proposed | not-applicable | `<steps>` | `<env>` | pending | awaiting build access |
| Duplicate validation | blocked | blocked | `<steps>` | `<env>` | `<log>` | second account unavailable |
| Workaround check | skipped | skipped | `<steps>` | `<env>` | `<note>` | excluded platform |

Use `authored` for a written but unexecuted procedure and `unrun` for a check awaiting its first attempt. `passed` and `failed` refer to the check's observed result, not automatically to defect presence; explain the mapping in notes.

## Triage Review Checklist

- [ ] Original wording and edited summary are distinguishable.
- [ ] Expected behavior has a requirement or stakeholder source.
- [ ] Actual behavior points to a specific artifact.
- [ ] Severity and priority have independent rationales.
- [ ] Duplicate confidence and differences are visible.
- [ ] Owner and next action are specific and reviewable.
- [ ] Redaction preserves timestamps, correlation IDs, and diagnostic shape.
- [ ] Model-proposed labels were checked against source evidence.
