# Coverage Analysis Guide

Use multiple lenses to answer a specific decision. Templates use placeholders, and the arithmetic example is synthetic rather than evidence from an executed project suite.

## Coverage Lenses

| Lens | Core question | Useful sources | Important limitation |
|---|---|---|---|
| Requirement | Which agreed behaviors have current evidence? | Acceptance criteria, scenario map, run ledger | A linked test may have a weak oracle |
| Risk | Which failure modes have effective treatments? | Risk register, incidents, exploratory notes | Treatment presence does not prove risk reduction |
| Code | Which instrumented statements, branches, functions, or paths executed? | Coverage output and source revision | Executed code can still contain unchecked outcomes |
| Interaction | Which service contracts and integration paths are exercised? | Contract results, traces, API tests | Happy-path calls miss compatibility and failure behavior |
| Platform | Which supported browsers, devices, roles, locales, or configurations have evidence? | Environment matrix and run reports | An executed scenario on one platform cannot represent all |
| Runtime | What do real or synthetic journeys actually exercise? | Traces, synthetics, production signals | Observed traffic may omit rare but critical behavior |

Keep lens results separate before creating a narrative summary. Different denominators rarely belong in one aggregate score.

## Traceability Matrix Template

| Req/risk | Scenario intent | Existing artifact | Execution identity | Result state | Platform/env | Gap classification | Response |
|---|---|---|---|---|---|---|---|
| [AC/RISK ID] | [observable behavior] | [path + revision or none] | [run ID or unrun] | [proposed/authored/passed/etc.] | [matrix cell] | [intent/execution/oracle/platform/instrumentation] | [candidate + owner] |

Add evidence links and mapping confidence. “Authored” indicates artifact existence. “Executed → passed” and “executed → failed” require observed run output. Skipped, blocked, and unrun remain distinct.

## Report Provenance Record

```markdown
Report ID and location: [path/URL]
Source revision and build: [identifiers]
Generated at: [timestamp + timezone]
Tool and version: [coverage tooling]
Included suites and commands: [exact entries]
Execution environments: [identifiers]
Included/excluded source patterns: [configuration]
Instrumentation mode: [statement/branch/function/etc.]
Merged inputs: [report IDs + revisions + merge method]
Source maps/generated code: [handling]
Validation state: [proposed/executed/passed/failed/skipped/blocked/unrun checks]
Known limitations: [partial run, dynamic code, missing mapping, stale data]
```

A coverage file discovered in a repository is historical output until its generation and source revision are verified.

## Gap Classification Guide

| Gap type | Recognition signal | Appropriate response candidate |
|---|---|---|
| Missing intent | No scenario describes an acceptance behavior or failure mode | Design a scenario at the level where the behavior is observable |
| Missing execution | Artifact exists but current revision has no run result | Schedule the smallest relevant execution and preserve output |
| Weak oracle | Code executes but assertions miss the harmful outcome | Strengthen observable assertions or add a complementary oracle |
| Missing interaction | Units are covered while interface or failure behavior is unobserved | Add contract, integration, or controlled dependency investigation |
| Platform gap | Behavior has evidence only on part of the committed matrix | Select platforms by usage and technical risk |
| Exploration gap | Unknowns cannot be enumerated cleanly in advance | Charter a focused exploratory session |
| Instrumentation limit | Report omits relevant code or maps it incorrectly | Correct tooling configuration before drawing conclusions |
| Accepted residual | Exposure is understood and deliberately deferred | Record owner, rationale, and revisit trigger |

## Synthetic Coverage Calculation

Suppose a hypothetical scope has 12 requirements:

- 5 have at least one current executed passing check.
- 2 have current executed failing checks.
- 1 has an authored but unrun check.
- 1 has a blocked check.
- 1 has a deliberately skipped check.
- 2 have no mapped scenario.

Current executed evidence reaches 7 of 12 requirements, or 58.3%, because passed and failed checks both provide evidence. Current passing evidence reaches 5 of 12, or 41.7%. The other categories remain 1 authored-unrun, 1 blocked, 1 skipped, and 2 unmapped. These figures demonstrate category discipline only and do not establish product quality.

## Code Report Triage

1. Select uncovered regions touched by the change or associated with high-impact risks.
2. Read the surrounding behavior and identify branch conditions and externally visible outcomes.
3. Check whether another uninstrumented suite already exercises the region.
4. Determine whether the gap concerns setup, assertion, interface, or unreachable/generated code.
5. Choose a focused response and describe the failure it should detect.
6. Record resulting artifact and execution states after implementation.

Branch coverage deserves inspection of which condition and outcome are missing. A branch increment alone is not the objective.

## Gap Prioritization Table

| Gap | Impact and exposure | Change relevance | Evidence uncertainty | Cost of signal | Priority rationale |
|---|---|---|---|---|---|
| [ID] | [user/business effect + segment] | [direct/nearby/unchanged] | [unknowns + source confidence] | [effort/dependencies] | [why now/later] |

Include a cheap diagnostic for high-uncertainty areas and preserve high-impact residual gaps even when remediation is expensive.

## Coverage Review Checklist

- [ ] Scope, revision, environment, and decision are explicit.
- [ ] Every lens retains its own denominator and limitations.
- [ ] Trace links have sampled validation and mapping confidence.
- [ ] Report inputs and merge behavior are reproducible.
- [ ] Authored and executed checks are not conflated.
- [ ] Failed, skipped, blocked, and unrun checks remain distinct.
- [ ] Prioritized gaps name a failure mode and intended signal.
- [ ] Residual and accepted gaps have owners and revisit triggers.
