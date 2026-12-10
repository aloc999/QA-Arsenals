---
name: mobile-testing
description: Plans and automates Android and iOS app checks across installation, lifecycle, permissions, devices, and network conditions using the existing mobile stack. Use when asked for mobile testing, Appium or Maestro flows, emulator coverage, device tests, or mobile app regression.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: automation
---

# Mobile Testing

## When to Use

- Activate for Android/iOS native, hybrid, or mobile web behavior requiring a device runtime.
- Use for installation, upgrade, login, deep links, permissions, backgrounding, and critical app journeys.
- Use to automate with the repository's Espresso, XCUITest, Appium, Maestro, or equivalent toolchain.
- Use to investigate device-, OS-, orientation-, accessibility-size-, or network-specific failures.
- Use lower-level API tests for backend rules independent of the mobile runtime.

## Inputs

- App binary/source, package or bundle ID, supported OS/device matrix, build flavor, and signing setup.
- Existing mobile runner, driver versions, device farm, simulators/emulators, and CI scripts.
- Test accounts, backend environment, push/deep-link controls, and permitted reset capabilities.
- Acceptance criteria, lifecycle transitions, permission states, offline behavior, and analytics constraints.
- Device logs, screenshots, videos, crash reports, and known flaky flows.

## Workflow

1. Inspect app configuration and current mobile tests; preserve the installed automation framework and runner conventions.
2. Select the smallest device matrix tied to risk: OS minimum/current, screen class, architecture, and real-device needs.
3. Use a clean, dedicated test build and synthetic account; define install, upgrade, reset, and data-cleanup behavior.
4. Stabilize accessibility identifiers through the app's existing semantics and confirm selectors on both platforms.
5. Drive the visible journey while asserting screen state and relevant backend or local persistence effects.
6. Control permission dialogs through platform APIs where supported and verify both granted and denied experiences.
7. Exercise foreground/background, process recreation, connectivity changes, rotation, and deep links according to risk.
8. Capture device model, OS/build IDs, app version, runner logs, screenshots, video, and crash artifacts.
9. Repeat a focused flow across launch states and target devices before expanding to the full suite.
10. Separate app defects, automation defects, device-farm infrastructure, unavailable prerequisites, and cleanup failures.

## Output

- Authored mobile flows, platform fixtures, and minimal selector or lifecycle helpers.
- A device/risk matrix with explicit real-device and simulator/emulator coverage.
- Run artifacts with app/device metadata, sanitized logs, media, and crash references.
- A ledger distinguishing proposed, authored, executed, passed, failed, skipped, blocked, and unrun checks.
- Test account/data ownership, reset results, and remaining platform-specific gaps.

## Verification

- Confirm the tested binary and backend match the reported run and that pre-existing app data is controlled.
- Verify critical behavior after a cold start and the relevant warm-start or restored-state path.
- Check denied permissions and offline transitions for recovery, not only error display.
- Repeat timing-sensitive flows and compare platform-specific artifacts before generalizing a result.
- Mark a device unavailable condition blocked rather than treating it as a passing or failing app check.

## References

- [Mobile risk matrix, adaptable Maestro flow, and device evidence checklist](references/guide.md)
- Match platform commands to locally installed SDK, driver, and runner documentation.

## Related Skills

- `api-testing`
- `cross-browser-testing`
- `accessibility-testing`
- `test-environments`
- `test-data-management`
- `test-reliability`

## Anti-Patterns

- DO NOT use screen coordinates as the primary locator strategy across devices and orientations.
- MUST NOT run reset or clear-state operations against an account or backend containing unrelated data.
- NEVER generalize one emulator result to all OS versions, manufacturers, or physical devices.
- DO NOT hide flaky waits behind longer global timeouts without identifying the rendered readiness condition.
- MUST NOT report a flow as executed when device provisioning or app installation failed.
