# QA Router Guide

Use intent and dependencies to select a route. Keyword hints support classification; project evidence and the requested decision make the final selection. All examples below are synthetic and contain no execution claims.

## Routing Card Template

```markdown
# QA routing card
Request ID/date: [ID + timestamp]
Original objective: [preserve requester wording]
Decision owner and deadline: [role + date]
Primary intent: [understand / prioritize / design / execute / diagnose / measure / automate / report]
Current project evidence: [paths, reports, or unknown]
Primary route: [skill name]
Why this route now: [largest uncertainty removed]
Expected artifact: [brief, plan, session notes, report, etc.]
Required inputs: [available inputs + missing inputs]
Prerequisites: [ordered routes, if any]
Deferred alternatives: [skill + activation trigger]
Evidence entering route: [executed/authored/proposed/blocked summary]
Completion condition: [observable handoff condition]
```

## Intent-to-Skill Matrix

| Requester intent or evidence | Primary route | Typical prerequisite or follow-up |
|---|---|---|
| Broad new assignment with unclear starting point | qa-start | qa-context or qa-router |
| Unfamiliar architecture, suites, or conventions | qa-context | test-strategy or coverage-analysis |
| Organization-wide or product-level approach | test-strategy | risk-based-testing, then test-planning |
| Feature or release schedule and responsibilities | test-planning | Specialist execution skills |
| Limited time across uneven business risks | risk-based-testing | exploratory-testing or test-planning |
| Open investigation of behavior and unknowns | exploratory-testing | bug-reproduction for observed failures |
| KPI definitions or interpretation | quality-metrics | quality-dashboards |
| Stakeholder visibility and panel layout | quality-dashboards | quality-metrics for definitions |
| Requirement, code, risk, or test coverage gaps | coverage-analysis | test-planning for selected gaps |
| Reproducible defect needing ownership or severity | bug-triage | bug-reproduction when steps are unstable |
| Intermittent or order-dependent failures | test-reliability | defect-reporting after isolation |
| API contract compatibility between teams | contract-testing | integration-testing for remaining flows |
| Browser automation in established Playwright code | playwright-automation | test-code-review |
| Browser automation in established Cypress code | cypress-automation | test-reliability |
| Accessibility acceptance criteria | accessibility-testing | cross-browser-testing when risk requires |
| Response-time or scalability objective | performance-testing | observability-testing for diagnosis |
| Production health after deployment | production-testing | synthetic-monitoring |
| Test evidence required for a go/no-go decision | release-readiness | quality-dashboards for communication |

## Disambiguation Questions

Ask only the question whose answer changes the route:

- **Strategy or plan?** Is the desired artifact a durable set of testing principles and investments, or a dated coordination plan for a defined change?
- **Metrics or dashboards?** Is the definition or trustworthiness of a number unresolved, or is the main need presentation and action?
- **Coverage or reliability?** Is something untested, or does an existing check produce inconsistent outcomes?
- **Exploratory or reproduction?** Is the goal discovering unknown behavior, or establishing repeatability of an observed failure?
- **Automation or planning?** Does a stable, agreed scenario need implementation, or is scope and ownership still unresolved?
- **Context or router?** Is the missing piece a map of the project, or a decision among already understood activities?

## Multi-Intent Split Example

Request: “Create a release testing approach, automate the highest-risk API cases, and show leaders whether we are ready.”

| Work item | Route | Dependency | Deliverable |
|---|---|---|---|
| Prioritize release risks | risk-based-testing | Change list and business impact available | Ranked risk register |
| Coordinate release activities | test-planning | Initial risk register | Dated plan and owners |
| Implement selected API checks | api-testing | Agreed scenarios and environment | Authored checks; execution recorded separately |
| Evaluate the release decision | release-readiness | Executed evidence and residual risks | Decision brief |

The word “automate” does not make automation the first route when scenario selection remains unresolved.

## Route Scoring Aid

Use qualitative scoring to expose reasoning rather than manufacture certainty.

| Criterion | Question | Low / medium / high evidence |
|---|---|---|
| Outcome fit | Does the skill directly produce the requested artifact? | [rating + rationale] |
| Input readiness | Are its required inputs available now? | [rating + gaps] |
| Uncertainty reduction | Will it resolve the largest current unknown? | [rating + unknown] |
| Project fit | Does it use current conventions and constraints? | [rating + evidence] |
| Dependency cost | How much unrelated work must happen first? | [rating + dependencies] |

Choose the simplest route with strong outcome fit and usable inputs. Record a close alternative and its activation trigger instead of computing a pseudo-precise total.

## Evidence-Aware Re-Routing

| Observed condition | Route response |
|---|---|
| Check executed and failed | Preserve artifacts; use bug-triage or bug-reproduction according to repeatability |
| Check skipped by deliberate scope decision | Retain rationale; revisit only when its trigger or scope changes |
| Check blocked by environment | Keep the original objective; route environment remediation through test-environments |
| Test authored but unrun | Route execution planning or environment resolution rather than reporting quality |
| Result passed on a stale revision | Refresh revision-specific evidence before release-readiness |
| Requirement changes during execution | Return to test-planning and reassess affected risks |

## Handoff Review Checklist

- [ ] Original objective and decision owner remain visible.
- [ ] One primary route has a specific artifact and completion condition.
- [ ] Dependencies form a short, explainable sequence.
- [ ] Deferred routes have observable activation triggers.
- [ ] Existing project tools and conventions shape the route.
- [ ] Proposed, authored, executed, and unrun states remain distinct.
- [ ] Failed, skipped, and blocked items retain separate reasons.
- [ ] No synthetic example is presented as observed evidence.
