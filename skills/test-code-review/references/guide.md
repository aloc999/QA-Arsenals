# Test Code Review Guide

Apply this guide to the actual diff and nearby tests. Examples are illustrative, unrun snippets and should adopt the repository's runner and conventions.

## Review Severity Vocabulary

| Label | Meaning | Typical action |
|---|---|---|
| blocking | Test can give materially false confidence or creates unsafe side effects | Correct before merge |
| major | Weak oracle, likely flake, missing defect detection, broad maintenance cost | Request focused change |
| minor | Local readability or diagnostic improvement | Suggest without obscuring major findings |
| question | Behavior or test intent requires confirmation | Ask a specific contract question |
| note | Useful observation with no requested change | Keep concise |

## High-Signal Checklist

### Intent and oracle

- [ ] Test name states actor, trigger, and expected behavior.
- [ ] Requirement or defect source supports the expected value.
- [ ] Action exercises the stated branch rather than a factory default bypass.
- [ ] Assertion checks user-visible output, contract, or relevant side effect.
- [ ] Removed assertions have an explained behavioral replacement.

### Execution correctness

- [ ] Promises and asynchronous queries are awaited.
- [ ] Negative asynchronous assertions await rejection or completion.
- [ ] Setup and teardown run at the intended scope.
- [ ] Test doubles stand at external boundaries and return contract-shaped data.
- [ ] Conditional logic cannot silently skip the main assertion.

### Isolation and maintenance

- [ ] Test-owned state is unique across workers and runs.
- [ ] Clock, random, locale, and timezone controls match the behavior.
- [ ] Locators express roles, labels, or stable contracts.
- [ ] Fixture data exposes only fields relevant to the behavior.
- [ ] Failure output identifies expected and actual values clearly.

## Inline Comment Templates

### Missing independent oracle

```text
[major] This expectation is calculated by calling the same pricing function used by
the implementation, so a shared error would pass. Please use a hand-worked value from
<contract-link> for the boundary case, including currency and rounding.
```

### Floating asynchronous assertion

```text
[blocking] The rejection assertion is created without being returned or awaited, so
the test can finish before it settles. Please follow the runner's awaited-rejection
pattern used in <nearby-test:line> and capture the focused run afterward.
```

### Weak side-effect check

```text
[major] The response assertion proves the request was accepted, while this regression
concerns persisted state. Please reload the owned entity through the public API and
assert <field> as well as the response contract.
```

### Timing sensitivity

```text
[major] The fixed delay couples the test to worker speed. Please wait for <observable
condition> and retain the assertion on <behavior>. If synchronization evidence is
already available, link it in the PR; otherwise label the stabilization run as unrun.
```

## Mutation Probe Card

```yaml
probe_id: "<local-id>"
target_test: "<path:test>"
behavior: "<contract sentence>"
single_mutation: "<one controlled source edit>"
predicted_failure: "<assertion and reason>"
backup: "<clean diff or restoration command>"
run_command: "<focused existing project command>"
state: proposed | authored | unrun | executed | skipped | blocked
outcome: passed | failed | not-applicable
artifact: "<output path>"
restored: "<verified clean state or pending>"
reason: "<required for skipped or blocked>"
```

A mutant test failure supports detection only when the failure message matches the intended behavioral assertion. A compilation or setup failure offers different evidence and should be described accordingly.

## Illustrative Review of a Regression Test

Draft under review:

```ts
it("retries saving", async () => {
  const save = mockSave();
  await saveOrder("<valid-order>");
  expect(save).toHaveBeenCalled();
});
```

Review observations:

1. `toHaveBeenCalled()` accepts one attempt and therefore does not establish retry behavior.
2. A retry contract needs controlled first-attempt failure, second-attempt success, exact attempt count, and final observable state.
3. Timers or backoff should follow the project's existing fake-clock helper.
4. The order identifier should be unique to the test and cleaned up by its owner.

Possible revised structure:

```ts
it("retries one transient save failure and persists the result", async () => {
  const save = mockSaveSequence(["TRANSIENT", "SUCCESS"]);
  const order = makeOwnedOrder({ id: "<run-unique-id>" });

  await withFakeClock(clock => saveOrderWithRetry(order, { save, clock }));

  expect(save).toHaveBeenCalledTimes(2);
  expect(await readOwnedOrder(order.id)).toMatchObject({ status: "SAVED" });
});
```

This revision remains a proposal until adapted, executed, and checked against the real retry contract.

## Review Evidence Ledger

| Check | State | Outcome | Evidence | Limit / reason |
|---|---|---|---|---|
| Static async review | executed | failed | `<file:line and observation>` | finding opened |
| Focused test | executed | passed | `<command and output>` | one runtime only |
| Mutation probe | proposed | not-applicable | `<probe card>` | awaiting approval |
| Browser matrix | skipped | skipped | `<review note>` | outside requested scope |
| Integration suite | blocked | blocked | `<CI output>` | service unavailable |
| New test file | authored | unrun | `<diff>` | runner dependency missing |

Distinguish the state of an attempt from its result. Preserve failed, skipped, blocked, and unrun entries instead of collapsing them into a single incomplete label.

## Final Review Summary Template

```text
Reviewed: <test paths and related implementation>
Findings: <blocking/major/minor counts with links>
Oracle coverage: <protected behaviors and remaining gaps>
Executed: <commands, outcomes, revision, environment>
Proposed/unrun: <examples or checks without observed output>
Skipped/blocked: <items and reasons>
Recommended next step: <single highest-value action>
```
