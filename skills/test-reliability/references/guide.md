# Test Reliability Guide

Use the project's runner and thresholds. Examples are illustrative and unrun until supported by local output.

## Flake Investigation Ledger

```yaml
flake_id: "<local-id>"
test: "<suite > test>"
signature: "<assertion, error code, and failing boundary>"
first_seen: "<build and timestamp>"
last_seen: "<build and timestamp>"
revision_pairs:
  - revision: "<same-revision-id>"
    attempts: 20
    failed_attempts: 3
    artifacts: ["<passing-attempt>", "<failing-attempt>"]
controlled_variables:
  workers: "<number>"
  seed: "<seed>"
  order: "<order>"
  timezone: "<zone>"
  runtime: "<version>"
hypotheses:
  - cause: "<product|assertion|timing|state|data|resource|infrastructure>"
    evidence_for: "<comparison>"
    evidence_against: "<comparison>"
    next_experiment: "<one-variable change>"
change: "<minimal edit and intended mechanism>"
validation:
  before: "<attempts/failures, configuration, artifacts>"
  after: "<attempts/failures, configuration, artifacts>"
residual_risk: "<sample limits and unobserved configurations>"
```

Calculate `observed flake rate = failed initial attempts / total initial attempts` for one signature. Report retries separately, and include a confidence caveat when attempt counts are small.

## Diagnostic Experiment Matrix

| Observation | Hypothesis | One-variable experiment | Useful evidence |
|---|---|---|---|
| Fails only with workers | Shared state or resource pressure | One worker versus normal workers | Resource IDs and collisions |
| Fails at midnight boundary | Clock or timezone dependence | Fixed clock in two timezones | Input timestamps and expected instant |
| First run fails, retry passes | Slow readiness or leaked initialization | Fresh worker per attempt | Readiness event and attempt timeline |
| Fails after one specific test | Order-dependent global state | Pairwise order with fixed seed | Mock, database, and cache snapshots |
| Same assertion across revisions | Product race or invalid oracle | Diagnostic trace around action | Event ordering and contract |
| Timeout under CI only | Resource contention or remote dependency | Comparable local resource limits | CPU, IO, dependency latency |
| Locator intermittently absent | Navigation or selection race | Capture state before each action | Snapshot, URL, role, response event |

## Synchronization Example

Fragile timing template:

```ts
await page.getByRole("button", { name: "Save" }).click();
await page.waitForTimeout(2000);
await expect(page.getByText("Saved")).toBeVisible();
```

Condition-based template, using the project's established Playwright style:

```ts
const savedResponse = page.waitForResponse(
  response => response.url().includes("<orders-endpoint>") && response.ok(),
);
await page.getByRole("button", { name: "Save" }).click();
await savedResponse;
await expect(page.getByRole("status")).toHaveText("Saved");
```

The response and semantic status together connect the server effect to the UI assertion. Adapt the endpoint and role to observed application contracts.

## Isolation Example

```python
# Placeholder factory pattern: replace persistence calls with project helpers.
def make_owned_account(factory, run_id: str):
    return factory.create_account(
        email=f"reliability-{run_id}@example.test",
        metadata={"owner": "test-reliability", "run_id": run_id},
    )


def test_account_preferences(factory, run_id):
    account = make_owned_account(factory, run_id)
    try:
        # Exercise behavior using only this account.
        assert account["metadata"]["run_id"] == run_id
    finally:
        factory.delete_account_if_owned(account["id"], owner="test-reliability")
```

A run-scoped identifier and ownership check reduce cross-worker deletion and data collision risks.

## Quarantine Record

```yaml
test: "<suite > test>"
issue: "<tracker-id>"
owner: "<team>"
reason: "<signature and confirmed impact>"
started: "<date>"
expires: "<date>"
scope: "<single test or narrowly matched branch>"
gate_effect: "<exact reporting behavior>"
restoration_signal:
  command: "<repeat command>"
  configuration: "<workers, seed range, environment>"
  required_attempts: "<locally approved sample>"
  allowed_signature_failures: 0
monitoring: "<dashboard or query>"
```

Quarantine changes reporting policy; it does not change the underlying pass/fail evidence.

## Repeat-Run Result Table

| Phase | Revision | Workers | Seed / order | Attempts | Initial failures | Retried failures | Artifact set |
|---|---|---|---|---:|---:|---:|---|
| Baseline | `<rev>` | `<n>` | `<values>` | `<n>` | `<n>` | `<n>` | `<link>` |
| Changed | `<rev>` | `<n>` | `<values>` | `<n>` | `<n>` | `<n>` | `<link>` |
| Neighbor suite | `<rev>` | `<n>` | `<values>` | `<n>` | `<n>` | `<n>` | `<link>` |

Record checks as proposed, authored, unrun, executed, passed, failed, skipped, or blocked. An executed suite also needs an outcome; skipped and blocked entries need a reason and next condition.

## Restoration Review Checklist

- [ ] Failure signature matches the quarantined issue.
- [ ] Root mechanism is supported by a controlled comparison.
- [ ] Original behavioral assertions remain present.
- [ ] Repeated runs cover the originally failing configuration.
- [ ] Retry attempts are included in artifacts.
- [ ] Neighboring tests have no new related signature.
- [ ] Sample size and unobserved environments are stated.
- [ ] Owner approved quarantine removal or expiry extension.
