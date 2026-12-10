---
name: playwright-automation
description: Builds and maintains Playwright browser tests with resilient locators, isolated state, and trace-led diagnosis. Use when asked to write Playwright tests, automate a web UI, fix Playwright flakes, or add browser end-to-end coverage.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: automation
---

# Playwright Automation

## When to Use

- Activate for Playwright Test authoring, page-object refactoring, trace analysis, or selector repair.
- Use for critical browser journeys that justify end-to-end execution time.
- Use to convert an existing manual scenario into a deterministic browser check.
- Use when an existing suite needs better fixtures, artifact capture, or CI sharding.
- Prefer a lower-level check when browser rendering is outside the behavior under test.

## Inputs

- Repository test conventions, package manager, installed `@playwright/test` version, and existing config.
- Application URL, supported browser matrix, authentication method, and environment constraints.
- Risk-ranked user journey, observable acceptance criteria, and permitted test-data lifecycle.
- Existing locators, fixtures, page objects, storage-state handling, and CI resource limits.
- Available logs, traces, screenshots, videos, and historical failure evidence.

## Workflow

1. Inspect the current config and tests; extend the installed Playwright API and project style.
2. Define one behavior and its user-observable outcome; keep setup and cleanup separate from assertions.
3. Choose the narrowest useful project: desktop Chromium first, then the existing browser/device matrix.
4. Create unique records per worker through an existing fixture or test-support interface; scope permissions to the test role.
5. Navigate through real user entry points and prefer role, label, text, or configured test-id locators.
6. Use web-first assertions for readiness and outcomes; let Playwright auto-wait instead of adding delays.
7. Isolate authentication with project-specific storage state and refresh it when expiry is observed.
8. Preserve useful setup in `beforeEach` or fixtures, with idempotent cleanup in `finally` or fixture teardown.
9. Run a focused test with trace enabled, then a repeat run and the relevant shard before expanding scope.
10. Record the command, revision, environment, browser project, attempt counts, and artifact locations.

## Output

- Authored tests and only the fixtures or page objects needed to remove real duplication.
- A run ledger separating proposed, authored, executed, passed, failed, skipped, blocked, and unrun checks.
- Failure evidence with trace, screenshot, video when enabled, console/network clues, and reproduction scope.
- Test-data ownership and cleanup results, including any records left behind with their identifiers.
- A concise recommendation for suite placement, sharding, and remaining coverage gaps.

## Verification

- Check that each assertion describes the requested behavior rather than incidental markup or implementation.
- Repeat changed tests enough to expose ordering and timing assumptions; report each attempt separately.
- Exercise the intended role and at least one relevant denial or boundary path when risk requires it.
- Confirm artifacts belong to the reported run and that a failure is distinguishable from an infrastructure block.
- Treat retries as diagnostic evidence; a retry-passed test remains a reliability signal.

## References

- [Practical Playwright recipes, fixtures, and triage checklist](references/guide.md)
- Consult the locally installed Playwright documentation and `npx playwright --help` for version-specific flags.

## Related Skills

- `test-strategy`
- `test-data-management`
- `cross-browser-testing`
- `visual-testing`
- `test-reliability`
- `ci-cd-testing`

## Anti-Patterns

- DO NOT use fixed sleeps, force clicks, or brittle CSS/XPath paths to conceal synchronization problems.
- MUST NOT copy another test's credentials, storage state, or mutable records into a parallel worker.
- NEVER regenerate snapshots or accept broad locator changes merely to make an unexplained failure disappear.
- DO NOT claim a test passed because code was authored; attach observed execution evidence.
- MUST NOT replace all existing tests or config when a focused extension fits the project.
