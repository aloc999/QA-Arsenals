---
name: cypress-automation
description: Creates and repairs Cypress browser tests using explicit aliases, isolated sessions, stable selectors, and actionable artifacts. Use when asked to write Cypress specs, debug Cypress failures, configure end-to-end tests, or reduce Cypress flakiness.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: automation
---

# Cypress Automation

## When to Use

- Activate for Cypress end-to-end specs, custom commands, fixtures, sessions, or network interception.
- Use for business-critical browser journeys with a defined user-visible result.
- Use to stabilize an existing Cypress suite while preserving its configuration and conventions.
- Use for component testing only when the repository already has that Cypress mode configured.
- Choose an API or unit check when DOM interaction is not essential to the risk.

## Inputs

- Installed Cypress version, package manager, config, support files, plugins, and test scripts.
- Application URL, browser target, user roles, authentication flow, and environment access.
- Acceptance criteria, current suite runtime, existing selectors, and known flaky behavior.
- Test-support endpoints or fixture interfaces for creating and deleting owned records.
- CI artifacts, screenshots, videos, command logs, and any pending environment restrictions.

## Workflow

1. Inspect `cypress.config`, support commands, and representative specs before choosing APIs or selector style.
2. State the actor, action, and observable result; map setup steps away from the behavior being asserted.
3. Create unique records and users per spec or worker, with cleanup tied to the creating fixture.
4. Use `cy.session` for reusable login state only when the cached user and origin are explicitly keyed.
5. Prefer accessible queries already installed in the project; otherwise use stable `data-cy`/`data-testid` contracts.
6. Stub only external boundaries that the test owns; use `cy.intercept` aliases to observe real application requests.
7. Chain Cypress commands and return them from custom commands; assert retryable DOM state for synchronization.
8. Capture the initial focused result, then repeat the spec and run a representative CI-mode command.
9. Inspect screenshots, videos, network snapshots, and command logs before changing application or test code.
10. Record data cleanup, browser/version, spec, attempt, environment, and exact outcome for each check.

## Output

- Focused specs, custom commands, fixtures, or config deltas integrated with the existing suite.
- A result ledger separating proposed, authored, executed, passed, failed, skipped, blocked, and unrun work.
- Failure bundles with command-log context, artifact paths, request aliases, and reproducible preconditions.
- A record of owned test data and cleanup or residual-resource details.
- Specific reliability findings and recommended suite placement.

## Verification

- Confirm assertions prove the requested behavior and are reached after the relevant application response.
- Run the changed spec repeatedly in both headed or local mode and the repository's CI browser mode.
- Check that test isolation and session caching produce the same result in a fresh browser context.
- Verify custom commands yield their subject and keep assertions visible to callers.
- Report retry-only success separately and attach evidence for every claimed execution.

## References

- [Cypress configuration, command, session, and debugging recipes](references/guide.md)
- Use the installed Cypress binary's help and local documentation to resolve version-specific behavior.

## Related Skills

- `test-strategy`
- `test-data-management`
- `cross-browser-testing`
- `visual-testing`
- `test-reliability`
- `ci-cd-testing`

## Anti-Patterns

- DO NOT use `cy.wait` with arbitrary milliseconds as a substitute for an aliased request or DOM assertion.
- MUST NOT share mutable fixture records or a session cache between tests with different permissions.
- NEVER add unconditional intercept stubs that make a broken backend appear healthy.
- DO NOT introduce a second selector library when the project's installed query convention already solves the problem.
- MUST NOT mark authored or unrun specs as passing without a captured command result.
