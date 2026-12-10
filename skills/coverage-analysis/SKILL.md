---
name: coverage-analysis
description: Analyzes requirement, risk, code, test, platform, and runtime coverage to locate decision-relevant gaps using traceability and report provenance when asked for a coverage audit, code-coverage interpretation, untested requirements, regression gap analysis, or a coverage improvement plan.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: metrics
---

# Coverage Analysis

Combine several coverage lenses to explain what current evidence exercises, what remains unknown, and which gaps deserve action.

## When to Use

- Responding to “analyze coverage”, “find untested requirements”, or “interpret this coverage report”.
- Auditing regression scope for a feature, release, migration, or changed component.
- Reconciling requirement traceability, risk treatments, test inventories, and code-coverage output.
- Investigating why apparently high coverage coexists with escaped defects or missing evidence.
- Prioritizing new tests, adaptations, exploratory sessions, or instrumentation improvements.

## Inputs

- Scope and revision for requirements, change set, build, and deployed or test environment.
- Acceptance criteria, risk register, user journeys, and platform or compatibility commitments.
- Existing test inventory with authored and execution status, owners, and result artifacts.
- Code-coverage reports with tool version, filters, source mapping, and execution provenance.
- Runtime traces, contract tests, production signals, and historical defect information where available.
- Intentional exclusions, generated code rules, and known instrumentation limitations.

## Workflow

1. Define the coverage question, scope, revision, decision, and relevant coverage lenses.
2. Normalize requirement, risk, scenario, test artifact, execution, and code identifiers into a traceable inventory.
3. Reuse existing mappings and project test conventions, documenting manual inference and ambiguous links.
4. Verify report provenance including revision, suites included, environment, tool settings, and merge behavior.
5. Separate authored scenarios from executed checks and retain passed, failed, skipped, blocked, and unrun states.
6. Map requirements and risks to current evidence, then inspect code and runtime lenses for unobserved behavior.
7. Classify gaps by missing intent, missing execution, ineffective oracle, unsupported platform, or instrumentation limitation.
8. Prioritize gaps by user impact, change relevance, uncertainty, and cost of obtaining a useful signal.
9. Propose the smallest appropriate response at the right test level, including exploration or observability where suitable.
10. Reassess after selected actions and record residual gaps rather than treating a percentage as completion.

## Output

- A revision-scoped traceability matrix linking requirements, risks, scenarios, artifacts, and execution evidence.
- A report provenance summary with included suites, filters, instrumentation limits, and freshness.
- A classified and prioritized gap register with rationale, affected users, and recommended response.
- A coverage summary showing each lens separately and preserving failed, skipped, blocked, and unrun evidence.
- Proposed follow-up actions with owners and a before-and-after verification method.

## Verification

- Sample trace links in both directions from requirement to test and from test to its stated purpose.
- Independently inspect uncovered code regions before treating them as valuable test opportunities.
- Confirm code-coverage percentages come from executed instrumentation on the stated revision.
- Check merged reports for overwritten counters, incompatible source maps, and omitted suites.
- Review failed, skipped, blocked, and unrun items separately when assessing evidence coverage.
- Validate each proposed gap response against the failure mode it should reveal and record its later result state.

## References

- [guide](references/guide.md)

## Related Skills

- quality-metrics
- risk-based-testing
- test-planning
- test-strategy
- exploratory-testing
- test-suite-curation

## Anti-Patterns

- DO NOT treat line coverage as proof of behavior correctness, requirement coverage, or test effectiveness.
- MUST NOT combine authored, executed, and passed checks into one coverage percentage.
- NEVER infer a safe release from an aggregate percentage while high-risk gaps remain.
- DO NOT chase generated or unreachable lines without assessing user risk and instrumentation purpose.
- MUST NOT merge reports from different revisions or environments without explicit provenance rules.
