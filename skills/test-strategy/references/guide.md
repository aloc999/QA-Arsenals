# Test Strategy Guide

Use the following building blocks to create a strategy that teams can apply and revise. Examples are synthetic, use placeholders, and make no execution claims.

## One-Page Strategy Template

```markdown
# Test strategy: [product/platform]
Version and horizon: [version, effective period, revision triggers]
Decision owners: [product, engineering, operations, quality]
Scope and boundaries: [components, user groups, excluded surfaces]
## Quality objectives
| Objective | Business rationale | Observable signal | Owner |
|---|---|---|---|
| [objective] | [harm avoided/value enabled] | [metric or evidence] | [role] |
## Risk response
| Risk group | Prevention | Detection before release | Production learning |
|---|---|---|---|
| [risk] | [design/review/control] | [levels/types/exploration] | [signal/response] |
## Test and feedback model
[Level selection, test types, cadence, ownership, realism, and feedback targets]
## Environments and data
[Environment fidelity, service dependencies, data lifecycle, privacy controls]
## Automation and human judgment
[Investment criteria, review standards, exploratory purpose, maintenance model]
## Evidence and exceptions
[Required evidence, state vocabulary, release exceptions, escalation]
## Implementation roadmap
| Proposal | Baseline | Target state | Validation | Owner/date |
|---|---|---|---|---|
## Measures and review
[Decision-oriented measures, review cadence, incident feedback]
```

## Risk-to-Response Matrix

| Risk statement | Fast feedback | Integrated behavior | Human investigation | Operational signal |
|---|---|---|---|---|
| [Cause → event → user/business impact] | [unit/static/contract candidate] | [API/integration/UI candidate] | [charter/accessibility review] | [log/metric/trace/synthetic] |
| [data integrity risk] | [invariant test] | [migration and rollback rehearsal] | [edge-case data exploration] | [reconciliation alert] |
| [third-party dependency risk] | [contract/schema validation] | [sandbox or virtualized failure case] | [recovery usability session] | [dependency health signal] |

Each cell is a candidate until assessed for feasibility and value. Record whether the response is proposed, implemented, or validated, and keep test result states in the execution ledger.

## Selecting a Test Level

| Question | Favors isolated checks | Favors integrated checks |
|---|---|---|
| Where can the behavior be specified precisely? | Rules, calculations, parsers, state transitions | Cross-service policies and workflows |
| What feedback speed is needed? | Every edit or small change | Merge, deployment, or release milestones |
| Where does the risk originate? | Logic within one component | Interfaces, configuration, infrastructure, timing |
| How costly is a false failure? | High when setup obscures the rule | High when mocks conceal real incompatibility |
| What artifact makes diagnosis easiest? | Small input/output and component trace | Request trace, environment details, integration logs |

Choose complementary depths when both logic and integration can independently cause harm. Document why each layer exists and which failures it is expected to expose.

## Automation Investment Card

```markdown
Candidate: [stable behavior or repetitive procedure]
Risk served: [risk ID and impact]
Current detection path: [manual/automated/observability + evidence]
Expected decision use: [merge gate/release signal/diagnostic aid]
Preconditions: [stable interface, deterministic data, environment]
Maintenance owner: [role]
Alternative responses: [exploration, contract, monitoring, design control]
Validation plan: [mutation, historical defect, or controlled failure]
Review trigger: [interface change, flake signal, low decision value]
State: proposed | authored | executed | validated
```

“Validated” should cite evidence that the check detects its intended failure mode; authored code alone is insufficient.

## Strategy Baseline and Roadmap

| Current practice and evidence | Keep / adapt / add / retire | Decision rationale | First measurable step |
|---|---|---|---|
| [existing runner and suites] | keep | [fast trusted signal] | [retain ownership and publish run cadence] |
| [manual release regression] | adapt | [high effort and repeated scope] | [risk-prioritize before selecting automation] |
| [unmonitored external dependency] | add | [failure discovered by users] | [propose contract and operational signal] |
| [duplicate low-value checks] | retire candidate | [same failure mode with slower feedback] | [compare historical detection evidence] |

Treat retirement as a reviewed hypothesis supported by coverage and defect evidence, not as a shortcut to a smaller suite.

## Synthetic Worked Scenario

**Existing situation:** A modular web product introduces a third-party tax calculation. It already has component tests, API integration tests, and a small release regression suite.

**Strategy fragment:**

- Protect internal rounding rules with focused component-level checks.
- Verify request and response assumptions with the provider through contract checks.
- Exercise timeout and invalid-response handling at the integration boundary.
- Explore currency, location, and rounding interactions using a risk charter.
- Define an operational alert for repeated fallback calculations with an owning team.
- Use release evidence from all relevant layers, with each result tied to revision and environment.

All practices in this fragment are proposals until implemented and separately validated. No behavior or execution result is asserted.

## Strategy Review Checklist

- [ ] Objectives describe user or business outcomes rather than test counts.
- [ ] Risks have complementary prevention, detection, and learning responses where warranted.
- [ ] Test levels have distinct purposes and manageable duplication.
- [ ] Existing tools and useful practices have an explicit place in the target state.
- [ ] Environment, data, ownership, and operational constraints are budgeted.
- [ ] Automation candidates have decision value and maintenance owners.
- [ ] Exceptions and residual risks have named decision makers.
- [ ] Roadmap items have baseline, validation method, and revision trigger.
- [ ] Proposed, implemented, executed, and validated states are clearly separated.
