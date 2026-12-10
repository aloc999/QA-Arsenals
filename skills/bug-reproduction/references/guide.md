# Bug Reproduction Guide

Use synthetic data and existing project helpers. Templates and snippets below are illustrative and unrun until supported by captured evidence.

## Reproduction Record

```yaml
reproduction_id: "<local-id>"
defect: "<tracker-id>"
claim:
  actor: "<role>"
  preconditions: ["<required state>"]
  trigger: "<single action or event>"
  expected: "<behavior>"
  expected_source: "<requirement or stakeholder reference>"
  actual: "<reported result>"
target:
  build: "<application version or digest>"
  dependencies: "<service versions>"
  runtime: "<browser, OS, language runtime>"
  flags: "<relevant feature states>"
  data: "<synthetic fixture IDs>"
attempt:
  executor: "<person or automation>"
  started_at: "<timestamp>"
  action_source: report | minimized | automated
  result: reproduced | different-failure | no-observed-failure | inconclusive
  signature: "<exact assertion, error, or visible state>"
  artifacts: ["<trace>", "<screenshot>", "<log>"]
frequency:
  independent_attempts: "<count>"
  matching_occurrences: "<count>"
  configurations: "<coverage and gaps>"
controls: ["<prior build, valid input, or unaffected role>"]
cleanup: "<owned resource outcomes>"
open_questions: ["<remaining uncertainty>"]
```

## Minimization Delta Table

Start from the simplest reproduced version, then remove one candidate condition per experiment.

| Experiment | Single change from control | Target signature | Result | Keep / remove | Artifact |
|---|---|---|---|---|---|
| M0 | Original safe reproduction | `<signature>` | `<observed>` | control | `<link>` |
| M1 | Remove optional navigation step | `<same signature>` | `<observed>` | `<decision>` | `<link>` |
| M2 | Replace large file with minimum valid file | `<same signature>` | `<observed>` | `<decision>` | `<link>` |
| M3 | Remove unrelated optional field | `<same signature>` | `<observed>` | `<decision>` | `<link>` |
| M4 | Use unaffected role as control | `<same signature>` | `<observed>` | `<decision>` | `<link>` |

A changed signature starts a separate investigation branch. Restoring the prior condition helps distinguish an essential trigger from an accidental correlation.

## Numbered Handoff Template

```text
Title: <role> sees <actual> after <minimal trigger> on <affected build>

Preconditions:
1. Use synthetic <account role> with <specific state>.
2. Set feature <flag> to <value>; all unrelated flags use <baseline>.
3. Create owned record <factory/minimal fields>.

Steps:
1. Open <route or public interface>.
2. Perform <one action> with <minimal input>.
3. Observe <UI state>, <response>, and <persisted result>.

Expected: <contract-backed result> (<source>).
Actual: <specific result and diagnostic signature>.
Frequency: <matching occurrences>/<independent attempts> on <configurations>.
Controls: <comparison build/input and result>.
Artifacts: <trace, timestamps, correlation IDs, screenshots>.
Scope: <executed configurations>; other configurations remain unrun.
Cleanup: <resource, action, observed result>.
```

## Bounded Intermittency Matrix

| Attempt | Fresh state ID | Seed / worker | Start time | Outcome | Signature match | Artifact |
|---|---|---|---|---|---|---|
| 01 | `<id>` | `<value>` | `<time>` | `<observed>` | yes / no | `<link>` |
| 02 | `<id>` | `<value>` | `<time>` | `<observed>` | yes / no | `<link>` |
| 03 | `<id>` | `<value>` | `<time>` | `<observed>` | yes / no | `<link>` |

Choose attempt count with the task owner based on cost and risk. Report the raw fraction and avoid extrapolating a rare-event probability from a tiny sample.

## Regression Harness Skeleton

```python
# Placeholder structure: use the repository's actual runner and public interface.
def test_minimal_defect_regression(public_client, owned_fixture):
    record = owned_fixture.create(
        kind="<minimal-kind>",
        state="<required-state>",
        optional_field=None,
    )

    response = public_client.perform(
        action="<minimal-trigger>",
        record_id=record.id,
    )

    # Expected value comes from the linked behavior contract.
    assert response.status == "<expected-status>"
    assert response.body["code"] == "<expected-code>"
    assert public_client.read(record.id)["state"] == "<expected-state>"
```

For a pre-fix/post-fix comparison, keep this harness, fixture shape, runtime, and command stable. Archive the original failing output before applying the fix.

## Evidence and Cleanup Ledger

| Item | State | Outcome | Evidence | Reason / next condition |
|---|---|---|---|---|
| Original steps | executed | failed | `<trace>` | defect signature observed |
| Minimized steps | authored | unrun | `<draft>` | awaiting test account |
| Prior-build control | blocked | blocked | `<setup output>` | build artifact unavailable |
| Mobile configuration | skipped | skipped | `<scope note>` | outside reported platform |
| Fixed-build check | proposed | not-applicable | `<command>` | fix not yet available |
| Owned data cleanup | executed | passed | `<deletion/readback>` | no owned records remain |

`failed` describes the check outcome and needs a note explaining whether it exposed the defect or a harness problem. Keep proposed, authored, unrun, executed, passed, failed, skipped, and blocked visibly distinct.

## Final Reproduction Checklist

- [ ] Steps begin with environment health and explicit owned state.
- [ ] Every retained input changes the target signature when removed.
- [ ] Actual and expected behavior have separate sources.
- [ ] Attempt counts and control differences are visible.
- [ ] Artifacts use timestamps and correlation IDs for joining events.
- [ ] Sensitive fields are redacted with diagnostic shape preserved.
- [ ] Regression automation uses the nearest existing test level.
- [ ] Cleanup covers records, sessions, flags, and temporary files.
