# Test Data Management Guide

Use existing project factories and privacy procedures. Examples are illustrative and unrun templates with synthetic values only.

## Behavior-to-Data Worksheet

| Scenario | Required initial state | Explicit behavior fields | Incidental defaults | Owned relationships | Cleanup |
|---|---|---|---|---|---|
| Valid transition | `<entity state>` | status, actor role | generated ID, timestamps | one owned parent | factory helper |
| Lower boundary | `<minimum valid>` | quantity, currency | synthetic name | none | ephemeral DB |
| Invalid transition | `<prior state>` | status, version | generated ID | owned audit event | factory helper |
| Concurrent update | two owned workers | worker/run IDs | descriptions | isolated records | run-scoped cleanup |
| Replay defect | `<defect fixture>` | recorded seed and inputs | stable defaults | minimal graph | reset namespace |

## Dataset Manifest

```yaml
dataset_id: "td-<scenario>-<run>"
purpose: "<test or defect>"
classification: synthetic
source:
  kind: factory | seed | transformed-approved-source
  reference: "<factory path or approved pipeline>"
versions:
  application: "<SHA>"
  schema: "<migration>"
  factory: "<version or SHA>"
generation:
  seed: "<recorded seed>"
  run_id: "<unique run>"
  worker_id: "<worker>"
entities:
  - type: "<entity>"
    count: 1
    required_fields: ["<field>"]
    relationships: ["<owned parent>"]
storage:
  environment: "<approved environment>"
  namespace: "<owned schema, bucket prefix, or partition>"
retention: "<project-approved duration>"
cleanup:
  owner_marker: "td-<scenario>-<run>"
  helper: "<existing cleanup helper>"
  verification: "<readback or inventory query>"
```

## Factory Pattern

```ts
// Placeholder TypeScript: adapt persistence and types to existing project helpers.
type OrderInput = {
  runId: string;
  workerId: string;
  status: "DRAFT" | "SUBMITTED";
  subtotalMinor: number;
  currency: "USD" | "EUR";
};

export function orderKey(input: Pick<OrderInput, "runId" | "workerId">) {
  return `order-${input.runId}-${input.workerId}`;
}

export async function makeOwnedOrder(
  dataTools: DataTools,
  behavior: Pick<OrderInput, "status" | "subtotalMinor" | "currency">,
  identity: Pick<OrderInput, "runId" | "workerId">,
) {
  const order = await dataTools.orders.create({
    externalKey: orderKey(identity),
    customerEmail: `${orderKey(identity)}@example.test`,
    description: "synthetic test order",
    ...behavior,
    metadata: { owner: "test-data-management", ...identity },
  });
  dataTools.cleanup.register(order.id, identity.runId);
  return order;
}
```

`status`, `subtotalMinor`, and `currency` stay explicit because they define behavior. Descriptions and synthetic contact values remain incidental defaults.

## Replayable Random Input Record

```json
{
  "scenario": "<local-case-id>",
  "seed": "<generated-or-selected-seed>",
  "generator_version": "<factory-or-generator-SHA>",
  "locale": "<locale>",
  "timezone": "<zone>",
  "input_summary": {
    "boundary": "<documented boundary>",
    "entity_states": ["<minimal states>"]
  },
  "artifact": "<sanitized generated input path>"
}
```

Store sanitized values needed for replay. Large generated datasets can be regenerated from the seed and version when their determinism has been verified.

## Data Validation Queries

Read-only SQL templates for a project-owned test schema:

```sql
-- Referential integrity: expected zero rows.
SELECT child.id
FROM test_order_item AS child
LEFT JOIN test_order AS parent ON parent.id = child.order_id
WHERE child.run_id = '<owned-run-id>'
  AND parent.id IS NULL;

-- Worker isolation: expected one distinct run and only approved workers.
SELECT run_id, worker_id, COUNT(*) AS records
FROM test_order
WHERE run_id = '<owned-run-id>'
GROUP BY run_id, worker_id;

-- Cleanup verification: expected zero rows after owned cleanup.
SELECT id
FROM test_order
WHERE run_id = '<owned-run-id>'
  AND owner_marker = 'test-data-management';
```

Adapt table and column names to project schemas. Save query text, environment, execution result, and expected count together.

## Synthetic Transformation Review

- [ ] Source access and transformation environment have documented approval.
- [ ] Only behavior-required columns enter the transformation.
- [ ] Direct identifiers are replaced with format-appropriate synthetic tokens.
- [ ] Free text, attachments, and metadata receive separate sensitive-content handling.
- [ ] Relationships remain consistent through stable test-scoped mappings.
- [ ] Rare combinations and linkage risk receive a privacy review.
- [ ] Source-to-output row counts and rejected records are reconciled.
- [ ] Output utility is checked against required states and distributions.
- [ ] Raw source values stay out of fixtures, logs, code reviews, and reports.

## Data Evidence Ledger

| Check | State | Outcome | Evidence | Reason / next condition |
|---|---|---|---|---|
| Factory schema smoke | executed | passed | `<command and result>` | one schema version |
| Parallel uniqueness | executed | failed | `<collision key and workers>` | factory revision needed |
| Defect replay | authored | unrun | `<seed record>` | awaiting environment |
| Privacy linkage review | blocked | blocked | `<review request>` | privacy owner unavailable |
| Legacy dataset migration | skipped | skipped | `<scope note>` | dataset retired |
| Owned cleanup readback | proposed | not-applicable | `<query>` | tests still running |

Keep proposed, authored, unrun, executed, passed, failed, skipped, and blocked separate. A successful factory run supports only the entities and schema it actually exercised.

## Cleanup Handoff

```text
Dataset and run: <dataset_id / run_id>
Created inventory: <entity types and counts>
Ownership filters: <exact markers and namespace>
Cleanup actions: <helper commands in dependency order>
Verification: <readback queries and observed counts>
Retained shared records: <IDs, owner, approved reason>
Residual risks: <failed cleanup, external side effects, blocked inventory>
Next action: <owner and deadline>
```
