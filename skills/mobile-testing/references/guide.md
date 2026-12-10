# Mobile Testing Guide

All snippets are adaptable examples authored for this guide and unrun here. The flow uses Maestro-style YAML for readability; adapt syntax and selectors to the installed runner, app, and platform SDKs.

## Risk and device matrix

| Area | Controlled starting state | High-value check | Evidence |
|---|---|---|---|
| Install/upgrade | Fresh install; previous supported app version | Data survives supported upgrade path | App/build IDs + before/after state |
| Authentication | New synthetic user; expired session | Login, refresh, logout, account isolation | Screen state + sanitized API trace |
| Permissions | First launch; denied; previously granted | Feature fallback and settings recovery | Permission state + screenshot/log |
| Lifecycle | Cold, warm, background, process recreation | Restoration without duplicate actions | Task state + persisted record |
| Connectivity | Online, offline, high latency, reconnect | Retry/idempotency and visible recovery | Network condition + request/result |
| Deep links | Logged out/in, wrong account, invalid target | Authorization and fallback navigation | Link + final route + actor |
| Display/input | Small/large screen, font scale, rotation | Critical controls remain reachable | Device profile + screenshot |
| Platform services | Push denied/allowed, camera unavailable | App handles service result and cancellation | Platform event + app state |

Choose devices from supported versions and user risk. Simulators/emulators cover logic efficiently; hardware-specific sensors, performance, OEM behavior, and real push delivery often need physical devices.

## Selector contract

- Prefer stable accessibility resource IDs or identifiers supplied by the app team.
- Keep accessible labels meaningful for users; automation IDs supplement semantics rather than replace them.
- Scope duplicated item selectors by a unique project name or parent container.
- Model system permission and settings screens separately from app screens.
- Use visible readiness conditions such as a heading, enabled button, or completed loading indicator.
- Centralize platform differences only where the application genuinely differs.

## Adaptable Maestro lifecycle flow

```yaml
# .maestro/project-lifecycle.yaml
appId: ${APP_ID}
---
- launchApp:
    clearState: true
- assertVisible:
    id: "projects-title"
- tapOn:
    id: "create-project"
- tapOn:
    id: "project-name-input"
- inputText: "${PROJECT_NAME}"
- tapOn:
    id: "save-project"
- extendedWaitUntil:
    visible:
      text: "${PROJECT_NAME}"
    timeout: 15000
- tapOn:
    text: "${PROJECT_NAME}"
- assertVisible:
    id: "project-detail-title"
- tapOn:
    id: "delete-project"
- tapOn:
    id: "confirm-delete"
- extendedWaitUntil:
    notVisible:
      text: "${PROJECT_NAME}"
    timeout: 15000
```

The IDs and navigation are placeholders for the target app. `clearState` requires a dedicated app installation and synthetic backend account. For upgrade tests, preserve state deliberately and install the older/newer binaries through the existing runner.

## Adaptable invocation and run metadata

```bash
# Proposed commands; verify local Maestro CLI flags and an already-running target device.
export APP_ID='com.example.qa'
export RUN_ID="qa-$(date +%s)-$$"
maestro test -e PROJECT_NAME="${RUN_ID}" .maestro/project-lifecycle.yaml
maestro record -e PROJECT_NAME="${RUN_ID}-record" .maestro/project-lifecycle.yaml
```

Record `APP_ID`, app version/build, device serial, model, OS version, runner version, backend alias, and run ID beside results. Keep account secrets in the existing secret store rather than command output or YAML. The in-flow deletion tests behavior but is not guaranteed teardown; invoke the existing test-support cleanup by `RUN_ID` from an outer runner `finally` or CI cleanup step after failed flows too.

## Platform-specific probes

### Android

- Verify package/activity and build variant through the existing Android tooling.
- Capture relevant `logcat` slices around a failure and a crash/ANR artifact when present.
- Test process death/restoration using platform-supported controls rather than assuming backgrounding kills the process.
- Include back navigation, keyboard insets, and notification permission where relevant.

### iOS

- Record simulator runtime/device type or physical-device model and OS build.
- Capture simulator/device logs and crash reports through the established tooling.
- Exercise home/background, return, and relaunch states with deterministic fixture data.
- Include dynamic type, permission settings recovery, and universal-link behavior where relevant.

## Reliability and evidence checklist

- [ ] The app binary, build flavor, backend, and synthetic account match the intended test.
- [ ] The initial install/state is explicit: fresh, upgraded, warm, or restored.
- [ ] Each flow uses unique data and documents backend cleanup independently of local app reset.
- [ ] The failure artifact identifies the last stable screen and platform event.
- [ ] A denied permission, offline period, or interrupted lifecycle has a tested recovery path.
- [ ] Results remain separated by device and OS; aggregate summaries retain individual failures.
- [ ] Device provisioning/installation is blocked infrastructure, while an app assertion is an executed failure.
- [ ] Authored but unprovisioned flows remain unrun and declared runner skips remain skipped.
