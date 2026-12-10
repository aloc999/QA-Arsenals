---
name: test-code-review
description: Reviews new and changed tests for oracle strength, correctness, isolation, maintainability, and execution evidence when users say "review this test PR", "check these generated tests", or "assess test quality".
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: ai-qa
---
# Test Code Review

Review tests as production-quality diagnostic code: they need an independent oracle, deterministic setup, useful failures, and evidence that they exercise the intended behavior.

## When to Use

- A pull request adds or modifies unit, integration, API, or UI tests.
- AI-generated tests need human-oriented review before adoption.
- A bug-fix test may pass without detecting the original defect.
- A suite refactor could weaken assertions or remove important coverage.
- Flaky or slow tests need focused static and diagnostic review.
- Test helpers, fixtures, mocks, and snapshots change across many suites.

## Inputs

- Test diff plus corresponding implementation, requirement, or defect context.
- Nearby suites, runner version, assertion conventions, factories, and CI commands.
- Baseline and changed execution results, including retries and skipped checks.
- Fixture lifecycle, external boundaries, clocks, network, and data ownership.
- Review severity conventions, repository ownership, and permitted local experiments.
- Generated snapshots, screenshots, traces, or coverage output when relevant.

## Workflow

1. **Read intent before diff.** Identify the behavior and risk each test claims to protect. Map changed tests to requirements, implementation branches, or a minimal defect reproduction.
2. **Use existing review norms.** Follow repository matchers, page objects, factories, test levels, and comment style. Recommend local improvements rather than replacing a coherent test architecture.
3. **Review the test body as an execution trace.** Check setup, action, await points, assertion, teardown, and error paths. Verify that the action actually reaches the boundary being mocked or asserted.
4. **Evaluate oracle independence.** Expected values should come from a contract, hand-worked example, or verified baseline. Flag assertions derived from the same function, fixture mistakes, or snapshots accepted without inspection.
5. **Check assertion reach and strength.** Confirm each test can execute its assertions, awaits asynchronous results, checks relevant state and side effects, and produces a diagnostic failure message through normal matcher output.
6. **Check isolation and determinism.** Review random seeds, clocks, timezone, ordering, parallel workers, shared accounts, global stubs, temporary files, and cleanup ownership.
7. **Review doubles and fixtures.** A mock should model an external contract, not duplicate implementation logic. Keep fixture fields minimal and verify factory defaults preserve the intended branch.
8. **Assess UI and API specifics.** Prefer role or stable contract locators and semantic state. For APIs, check status, schema, important fields, and persisted effects appropriate to the test level.
9. **Validate defect-detection ability.** When evidence is missing and local experimentation is permitted, propose or run a single controlled mutation, or compare against the pre-fix revision. Restore all temporary edits.
10. **Run proportionate checks.** Execute focused tests and nearby suites where available. Static review findings remain valid as review observations, but execution claims require captured output.
11. **Deliver actionable comments.** Use severity, file and line, observed risk, concrete example, and suggested next step. Separate required corrections from optional simplifications.

## Output

- Findings ordered by impact, with precise file and line references.
- A behavior-to-test coverage note for missing or weakened oracles.
- Focused fixes or example comments using repository conventions.
- Commands and outcomes for executed checks, with remaining unrun coverage.
- Evidence ledger distinguishing proposed, authored, unrun, executed, passed, failed, skipped, and blocked checks, including reasons for skipped or blocked work.

## Verification

- Each finding identifies a concrete false-positive, false-negative, reliability, or maintenance risk.
- Test intent and implementation behavior were both considered.
- Async assertions are reachable and awaited.
- Expected values have an independent source.
- Review suggestions preserve the original behavior under test.
- Mutation or pre-fix comparisons are labeled executed or proposed accurately.
- Generated snapshots and screenshots were inspected rather than accepted by count.
- Focused and broader suite results are reported separately.
- Comments avoid claiming that unexecuted examples pass.

## References

- [Guide: review checklist, comment templates, and mutation probe](references/guide.md)

## Related Skills

- `ai-test-generation`
- `test-reliability`
- `unit-testing`
- `integration-testing`
- `api-testing`
- `playwright-automation`
- `shift-left-testing`

## Anti-Patterns

- DO NOT approve tests solely because coverage or pass counts increase.
- DO NOT treat snapshots as independent expected behavior without inspection.
- DO NOT suggest rewriting the suite's framework during a focused test review.
- DO NOT claim a test detects a defect without mutation, pre-fix, or equivalent evidence.
- NEVER recommend deleting a failing assertion without explaining the behavioral consequence.
- MUST NOT report review examples as executed results.
- DO NOT overlook test-only changes that conceal an implementation regression.
