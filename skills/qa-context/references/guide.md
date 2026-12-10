# QA Context Guide

Use these artifacts to make context collection reproducible. Replace bracketed placeholders with project evidence; all examples are illustrative and unrun.

## Context Brief Template

```markdown
# Context brief: [project] — [date/time and revision]
## Decision supported
[Why this context is being collected and what happens next]
## Scope
Included: [repositories, services, environments]
Excluded: [explicit boundaries]
## Product and users
- Critical actors: [roles]
- Business-critical journeys: [journeys + source]
- Availability, integrity, privacy, or regulatory constraints: [constraints]
## System map
| Surface/component | Responsibility | Owner | Dependencies | Evidence |
|---|---|---|---|---|
| [name] | [role] | [team/unknown] | [systems] | [path/URL] |
## Existing quality system
| Level/type | Framework and location | Trigger | Latest evidence state | Notes |
|---|---|---|---|---|
| [unit/API/UI] | [name + path] | [local/CI/manual] | [executed/passed/unrun/etc.] | [limits] |
## Delivery and environments
[Build, deploy, test data, observability, access constraints]
## Contradictions and unknowns
| Question or conflict | Decision affected | Priority | Proposed resolution | Owner |
|---|---|---|---|---|
## Recommended next step
[Skill or investigation + rationale]
```

## Source Register

| ID | Source and revision | Retrieved | Source type | Supports | Confidence | Freshness concern |
|---|---|---|---|---|---|---|
| S01 | [path/URL + commit if available] | [timestamp] | [config/doc/person/report] | [specific claim] | [high/medium/low] | [none or concern] |

Confidence reflects directness and corroboration, not how authoritative a document appears. A stakeholder recollection can be useful while still requiring runtime confirmation.

## Command Evidence Ledger

| Check ID | Purpose | Command or report | State | Evidence | Next action |
|---|---|---|---|---|---|
| C01 | [what it establishes] | [command + cwd + env] | proposed | [planned location] | [run/approve/discuss] |
| C02 | [what it establishes] | [exact invocation] | executed → passed | [timestamp + output path + exit code] | [decision] |
| C03 | [what it establishes] | [exact invocation] | executed → failed | [timestamp + error summary] | [triage owner] |
| C04 | [why relevant] | [candidate command] | blocked | [missing dependency/access] | [unblock condition] |
| C05 | [why relevant] | [candidate command] | skipped | [time/risk rationale] | [revisit trigger] |

“Unrun” means no execution decision has yet been made. “Skipped” records a deliberate decision; “blocked” records an external precondition. Keep those meanings stable across reports.

## Existing-Project Reconnaissance Checklist

- [ ] Read repository instructions and contribution guidance.
- [ ] Identify workspace boundaries in monorepos and nested projects.
- [ ] Record package manager, language versions, test runners, and relevant lockfiles.
- [ ] Distinguish source tests, generated tests, vendored code, and archived experiments.
- [ ] Locate shared fixtures, factories, global setup, cleanup, and custom reporters.
- [ ] Map local, CI, scheduled, pre-release, and production check triggers.
- [ ] Note retries, quarantines, ignored tests, conditional skips, and required jobs.
- [ ] Check whether reports retain environment, revision, duration, and failure artifacts.
- [ ] Identify data reset, service dependencies, feature flags, and environment-specific behavior.
- [ ] Capture current flakiness or incident signals with their original source and date.

## Thirty-Minute Collection Sequence

1. **Minutes 0–5:** Write the decision, scope, and permission boundary.
2. **Minutes 5–12:** Inventory manifests, instructions, test configuration, and CI entry points.
3. **Minutes 12–20:** Trace one business-critical journey through interfaces and existing tests.
4. **Minutes 20–25:** Review the newest available test report without treating it as a fresh execution.
5. **Minutes 25–30:** Publish the brief, evidence ledger, contradictions, and one highest-value follow-up.

If more time is available, broaden the source map before executing broad suites. Select the smallest relevant check first and preserve its result.

## Contradiction Log Example

| Observation A | Observation B | Current interpretation | Safe confirmation |
|---|---|---|---|
| Setup guide names runner X | CI invokes runner Y | Both may serve different test levels; ownership unclear | Trace each configuration to the tests it discovers, then record proposed commands separately |
| README describes one deployable | Manifest defines several packages | Documentation may describe only the customer-facing surface | Map package build outputs and deployment workflow references |

These entries are format examples, not claims about a real repository.

## Stakeholder Questions

- Which user journey creates the greatest business harm when it degrades?
- Which components have recently changed ownership or operational responsibility?
- Which test jobs are trusted for release decisions, and which are informational?
- What evidence is required before a release, rollback, or emergency fix?
- Where do teams record known limitations, quarantined tests, and accepted risks?
- Which data or environments require special handling or approval?

## Context Readiness Review

A context brief is useful when a newcomer can identify critical journeys, find test entry points, tell observed evidence from documentation, and see the next unresolved decision. Date the brief and assign a refresh trigger such as a major architecture change, framework migration, or contradictory execution result.
