# AI Test Generation Guide

Use these templates after inspecting the target repository. Snippets are illustrative, unrun templates; placeholders remain until connected to project evidence.

## Requirement-to-Test Matrix

| Case ID | Source sentence / diff | Risk | Level | Setup and action | Independent oracle | Status |
|---|---|---|---|---|---|---|
| RG-01 | `<requirement:line>` | Happy-path regression | unit | valid minimum input | returned domain object | proposed |
| RG-02 | `<requirement:line>` | Lower boundary | unit | value at boundary | documented acceptance | proposed |
| RG-03 | `<requirement:line>` | Just outside boundary | unit | boundary minus one step | documented error contract | proposed |
| RG-04 | `<api-contract>` | Invalid client input | integration | malformed required field | status and problem fields | proposed |
| RG-05 | `<defect-link>` | Fixed defect returns | nearest existing level | original minimal trigger | user-observable result | proposed |
| RG-06 | `<state-diagram>` | Repeated transition | integration | same action twice | idempotent persisted state | proposed |

Add a row for missing authorization, concurrency, cleanup, timezone, and accessibility only when those risks apply to the behavior.

## Generation Packet

```yaml
task_id: "<local-task-id>"
source_behavior:
  requirement: "<quoted requirement with source>"
  observed_baseline: "<artifact or manual observation; otherwise unknown>"
  open_questions: ["<behavior needing product confirmation>"]
repository_adapter:
  runner: "<discovered runner>"
  nearest_suite: "<path>"
  setup_helper: "<path:symbol>"
  factory: "<path:symbol>"
  assertion_style: "<example path>"
  execute_command: "<discovered command>"
constraints:
  test_level: "<unit|integration|api|browser>"
  network: "<allowed test doubles or test endpoints>"
  data: "<synthetic factory and cleanup rule>"
  files: ["<permitted target paths>"]
requested_cases: ["RG-01", "RG-02", "RG-03"]
completion:
  return_assumptions: true
  keep_unrun_cases_visible: true
```

The packet supplies context, while explicit user authorization controls which files and systems may change.

## Illustrative Repository-Native Test Draft

```ts
// Placeholder TypeScript draft: adapt imports to the nearest existing suite.
import { describe, expect, it } from "<project-test-runner>";
import { makeOrder } from "<existing-test-factory>";
import { applyDiscount } from "<source-module>";

describe("applyDiscount boundary", () => {
  it("keeps the documented total at the minimum eligible subtotal", async () => {
    const order = makeOrder({ subtotalMinor: 5_000, currency: "USD" });

    const result = await applyDiscount(order, { code: "WELCOME10" });

    // Expected values come from the supplied pricing contract.
    expect(result.discountMinor).toBe(500);
    expect(result.totalMinor).toBe(4_500);
    expect(result.currency).toBe("USD");
  });

  it("returns the documented rejection below the eligible subtotal", async () => {
    const order = makeOrder({ subtotalMinor: 4_999, currency: "USD" });

    await expect(applyDiscount(order, { code: "WELCOME10" }))
      .rejects.toMatchObject({ code: "MINIMUM_NOT_MET" });
  });
});
```

Review the domain meaning of every literal. If the contract is unavailable, retain one clearly labeled assumption and request confirmation rather than treating the draft as authoritative.

## Independent Oracle Patterns

| Behavior | Strong oracle | Weak signal to augment |
|---|---|---|
| Calculation | Hand-worked example from a contract | Snapshot of current output |
| API create | Status, response schema, persisted entity | HTTP 200 alone |
| Retry | Exact attempts and final externally visible state | Mock called at least once |
| UI update | Accessible state plus relevant server effect | Element exists |
| Regression | Original trigger fails before fix and passes after | New test passes after fix |
| Async completion | Awaited terminal state and emitted event | Arbitrary delay elapsed |

## Controlled Mutation Record

1. Select one statement that directly implements the expected behavior.
2. Save the original diff and identify a clean restoration method.
3. Change only that statement, such as a comparison at one boundary.
4. Run the single new test and capture its failure message.
5. Restore the statement and rerun the same test.
6. Record both results; if the mutation step is unsuitable, record it as skipped with the reason.

```text
mutation_id: M-RG-02
source_change: "<temporary controlled edit>"
expected_detection: "<case ID and assertion>"
mutant_run: "<executed: passed|failed; command and artifact>"
restored_run: "<executed: passed|failed; command and artifact>"
workspace_restored: "<verified diff or pending>"
```

## Evidence Ledger

```text
case_id: RG-02
state: proposed | authored | unrun | executed
outcome: passed | failed | skipped | blocked | not-applicable
command: "<exact command or manual action>"
revision: "<commit or working-tree description>"
environment: "<runtime, dependencies, configuration>"
artifact: "<relative result path>"
reason: "<required for skipped or blocked>"
notes: "<assumptions and unrelated failures>"
```

`executed` records an attempt, while `passed` or `failed` records its observed result. `authored` describes file creation, and `unrun` makes the absence of execution explicit.

## Generated-Diff Review Checklist

- [ ] Imports and helpers resolve within the existing project.
- [ ] Each case adds a distinct risk or contract assertion.
- [ ] Fixtures contain synthetic, minimal, readable data.
- [ ] Setup cannot leak users, orders, files, or timers across cases.
- [ ] Assertions cover the meaningful output and relevant side effect.
- [ ] Mocks model an external boundary rather than the unit's own logic.
- [ ] Floating promises, hidden retries, and real external calls are absent.
- [ ] New snapshots were inspected field by field.
- [ ] Execution output and unrun cases are reported separately.
- [ ] Final changes are limited to the requested behavior and test support.
