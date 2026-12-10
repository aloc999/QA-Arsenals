# Test Planning Guide

These templates support planning in active projects. Replace placeholders with actual artifacts and retain revision history. The worked example is synthetic and does not report executed testing.

## Bounded Test Plan Template

```markdown
# Test plan: [feature/release]
Plan version: [version]
Requirement baseline: [links + revisions]
Code baseline: [branch/build/change-set identifier]
Decision and decision owner: [decision + role]
Strategy and risk sources: [links + versions]
## Scope
Included: [behaviors, platforms, integrations, quality attributes]
Excluded: [items + rationale + revisit trigger]
## Scenario inventory
[Use the traceability table below]
## Work and schedule
[Estimates, dependencies, owners, reviews, execution windows]
## Environments and data
[Readiness, setup, reset, cleanup, privacy, external-service controls]
## Controls
Entry: [observable conditions]
Suspend: [conditions that make further work misleading or unsafe]
Resume: [recovery evidence needed]
Exit: [evidence and residual-risk conditions]
Exceptions: [approver, rationale, expiry, follow-up]
## Status and decision log
[Execution ledger link, changes, assumptions, residual risks]
```

## Scenario Traceability Table

| Scenario ID | Requirement/risk | Existing asset | Planned response | Layer/type | Priority | Owner | State |
|---|---|---|---|---|---|---|---|
| SC-01 | [AC/RISK ID] | [test path or none] | reuse / adapt / new / explore | [unit/API/UI/etc.] | [P1/P2/P3] | [name] | proposed |
| SC-02 | [AC/RISK ID] | [path] | [specific change] | [type] | [priority] | [name] | unrun |

Use one row per observable intent rather than per scripted step. A scenario can map to several artifacts, but its purpose and owner remain singular. Add an evidence link after execution.

## Estimation Worksheet

| Work package | Design | Implementation | Setup | Execution | Triage/rework buffer | Range and assumptions |
|---|---:|---:|---:|---:|---:|---|
| [existing check adaptation] | [h] | [h] | [h] | [h] | [h] | [low–high; interface stability] |
| [new integrated scenario] | [h] | [h] | [h] | [h] | [h] | [low–high; dependency availability] |
| [exploratory charter] | [h] | — | [h] | [timebox] | [debrief/follow-up] | [fixed timebox; scope boundary] |

Use historical effort when comparable evidence exists. Show range drivers such as unclear requirements, test-data lead time, unfamiliar integration, or environment contention. Re-estimate when those assumptions change.

## Dependency and Schedule Board

| Window | Activity | Depends on | Owner | Ready signal | Decision enabled |
|---|---|---|---|---|---|
| [date/time] | [testability review] | [design revision] | [role] | [open questions resolved] | [scope baseline] |
| [date/time] | [data/environment setup] | [access approval] | [role] | [readiness check evidence] | [execution start] |
| [date/time] | [fast checks] | [build available] | [role] | [report retained] | [triage/continue] |
| [date/time] | [exploration/nonfunctional work] | [stable candidate] | [role] | [notes/report retained] | [residual-risk review] |
| [date/time] | [exit review] | [evidence reconciliation] | [role] | [decision brief] | [go/no-go/exception] |

## Readiness Checklist

### Entry

- [ ] Requirement and code baselines are identified.
- [ ] Test environment and build identity can be recorded.
- [ ] Required data, accounts, service stubs, and permissions are ready.
- [ ] Existing checks intended for reuse have known ownership and run locations.
- [ ] High-priority open questions have an explicit treatment in the plan.

### Suspension and Resumption

- [ ] Suspend when the wrong build, corrupt data, unsafe side effects, or a systemic blocker invalidate evidence.
- [ ] Record the suspension time, affected scenarios, observed symptoms, and retained artifacts.
- [ ] Resume after a targeted readiness check confirms the corrected precondition.
- [ ] Identify which earlier results remain valid and which require repetition.

### Exit

- [ ] Planned scope has an evidence state for every scenario.
- [ ] Failed checks have triage status and linked findings.
- [ ] Skipped checks have approval and a revisit trigger.
- [ ] Blocked and unrun checks appear explicitly in residual risk.
- [ ] Exceptions have an owner, rationale, expiry, and follow-up action.

## Synthetic Scenario Inventory Example

For an existing order service adding a delayed refund option:

| ID | Risk or criterion | Reuse decision | Planned activity |
|---|---|---|---|
| SC-01 | Refund cannot exceed captured amount | Adapt existing calculation checks | Add boundary cases at the current unit level |
| SC-02 | Delay expires exactly once | Reuse scheduler harness if its time controls fit | Explore boundary timing and duplicate job delivery |
| SC-03 | Provider outage leaves a recoverable state | Extend existing API integration setup | Inject timeout and verify retry/reconciliation behavior |
| SC-04 | Support sees an understandable status | Reuse current UI journey | Inspect pending, failed, and completed states |

The plan assigns priorities, owners, and environments after reviewing the real code and risk register. These rows remain proposed until reviewed, authored, and executed as applicable.

## Execution Ledger

| ID | Build/env | Procedure or artifact | State | Evidence/reason | Owner/next action |
|---|---|---|---|---|---|
| SC-01 | [revision/env] | [path + invocation] | authored | [review link] | [execution window] |
| SC-02 | [revision/env] | [charter link] | blocked | [scheduler unavailable] | [owner + readiness condition] |
| SC-03 | [revision/env] | [test path + run ID] | executed → failed | [report + finding] | [triage owner] |
| SC-04 | [revision/env] | [test path + run ID] | skipped | [approved scope rationale] | [revisit trigger] |

Add passed only after observing an executed passing result. Keep unrun for work awaiting an execution decision.

## Plan Change Log

| Version | Trigger | Scope/estimate impact | Evidence impact | Approver |
|---|---|---|---|---|
| [v] | [requirement, environment, failure, capacity] | [specific delta] | [checks retained/invalidated/added] | [role] |
