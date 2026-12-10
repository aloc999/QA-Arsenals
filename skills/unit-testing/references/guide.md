# Unit Testing Guide

All snippets are adaptable examples authored for this guide and unrun here. They use modern JavaScript ES modules and the built-in `node:test` runner to avoid assuming a third-party framework; translate them when another runner is installed.

## Behavior-first case design

| Rule dimension | Cases to consider | What the assertion proves |
|---|---|---|
| Equivalence class | Typical valid input, alternate valid representation | Output follows the public rule |
| Numeric boundary | Zero, one, maximum, just beyond maximum | Rounding and rejection are correct |
| Collection boundary | Empty, one item, duplicate items | Aggregation and identity semantics |
| Text boundary | Empty, whitespace, Unicode, maximum length | Normalization and validation semantics |
| State transition | Allowed transition, repeated event, terminal state | State machine and idempotency |
| Failure | Invalid input, dependency rejection, cancellation | Error type and cleanup/rollback |
| Time | Exact cutoff, before/after cutoff, timezone edge | Injected clock drives deterministic logic |

Select cases from requirements and risk. The table is a generation aid, not a mandate to test every Cartesian combination.

## Adaptable subject and test

```js
// money.js — illustrative production subject for the examples below.
export function discountedTotal({ unitPriceCents, quantity, discountBps = 0 }) {
  if (!Number.isInteger(unitPriceCents) || unitPriceCents < 0) {
    throw new RangeError('unitPriceCents must be a non-negative integer');
  }
  if (!Number.isInteger(quantity) || quantity < 1) {
    throw new RangeError('quantity must be a positive integer');
  }
  if (!Number.isInteger(discountBps) || discountBps < 0 || discountBps > 10_000) {
    throw new RangeError('discountBps must be between 0 and 10000');
  }
  return Math.round(unitPriceCents * quantity * (10_000 - discountBps) / 10_000);
}
```

```js
// money.test.js
import assert from 'node:assert/strict';
import test from 'node:test';
import { discountedTotal } from './money.js';

const validCases = [
  { name: 'no discount', input: { unitPriceCents: 1250, quantity: 2 }, expected: 2500 },
  { name: 'full discount', input: { unitPriceCents: 1250, quantity: 2, discountBps: 10_000 }, expected: 0 },
  { name: 'rounds final cents once', input: { unitPriceCents: 101, quantity: 1, discountBps: 5000 }, expected: 51 },
  { name: 'zero price is valid', input: { unitPriceCents: 0, quantity: 3 }, expected: 0 },
];

for (const { name, input, expected } of validCases) {
  test(name, () => assert.equal(discountedTotal(input), expected));
}

const invalidCases = [
  { unitPriceCents: -1, quantity: 1 },
  { unitPriceCents: 10.5, quantity: 1 },
  { unitPriceCents: 100, quantity: 0 },
  { unitPriceCents: 100, quantity: 1, discountBps: 10_001 },
];

for (const input of invalidCases) {
  test(`rejects ${JSON.stringify(input)}`, () => {
    assert.throws(() => discountedTotal(input), RangeError);
  });
}
```

The expected values are derived from the stated integer-cent and basis-point rule. When characterizing legacy code, label outputs as observed assumptions until a requirement confirms them.

## Controlling time through a seam

```js
// entitlement.js — dependency is explicit; no global clock patch is needed.
export function canAccess(entitlement, now) {
  return entitlement.active && now.getTime() < Date.parse(entitlement.expiresAt);
}
```

```js
// entitlement.test.js
import assert from 'node:assert/strict';
import test from 'node:test';
import { canAccess } from './entitlement.js';

test('expires exactly at the cutoff', () => {
  const now = new Date('2030-01-01T00:00:00.000Z');
  assert.equal(canAccess({ active: true, expiresAt: now.toISOString() }, now), false);
});
```

Prefer an injected value or clock at the unit boundary. Integration tests should verify that production wiring supplies the real dependency.

## Focused execution template

```bash
# Proposed commands; confirm the installed JavaScript runtime and package module type.
node --test money.test.js entitlement.test.js
node --test --test-reporter=spec
```

Use the repository's normal runner for coverage. Coverage reports need file/branch deltas and generation status; a missing or stale report is unrun evidence rather than zero coverage.

## Test-double decision list

- Use the real collaborator for deterministic value objects and pure calculations.
- Use a hand-written fake for a small interface with state that the unit contract genuinely needs.
- Use a spy when the observable contract is exactly one required outbound interaction.
- Use a stub for a narrow response or failure that cannot be induced through a pure input.
- Move network, database, filesystem, and framework wiring checks to integration tests.
- Verify mock signatures against source and retain a contract test at the real boundary.

## Review and mutation checklist

- [ ] The test name states behavior and condition rather than implementation structure.
- [ ] Setup contains only data that changes the outcome or makes the precondition valid.
- [ ] Assertions would fail if the relevant rule, rounding, boundary, or error type changed.
- [ ] Tests do not depend on wall-clock time, random seed, locale, network, or shared execution order.
- [ ] Parameterized failures identify the exact variation and preserve useful assertion diffs.
- [ ] Mocked calls match the collaborator's actual public signature.
- [ ] Focused, related, discovery, and coverage commands each have distinct recorded outcomes.
- [ ] Failed, skipped, blocked, and unrun cases remain visible in the final summary.
