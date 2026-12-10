---
name: visual-testing
description: Implements and reviews deterministic visual regression checks with controlled rendering, meaningful diffs, and governed baselines. Use when asked for visual testing, screenshot comparisons, Playwright snapshots, UI regression images, or visual-diff triage.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: automation
---

# Visual Testing

## When to Use

- Activate for layout, typography, theme, icon, responsive, or rendered-component regressions.
- Use when DOM assertions cannot detect clipping, overlap, unintended styling, or missing visual states.
- Use to add focused component/page snapshots to an existing browser framework.
- Use to triage unexpected screenshot changes and establish an auditable baseline-update process.
- Prefer semantic assertions for text, roles, and behavior that screenshots represent only indirectly.

## Inputs

- Existing browser runner, screenshot plugin/version, baseline storage, and CI image.
- Target page/component, route, viewport, browser, theme, locale, and responsive states.
- Deterministic fixture data, fonts, feature flags, authentication, and rendering readiness conditions.
- Dynamic regions, animation policy, acceptable diff tolerance, and baseline approvers.
- Current/expected/diff images, browser traces, computed styles, and prior visual failures.

## Workflow

1. Inspect existing screenshot configuration and baseline conventions; reuse the installed rendering stack.
2. Choose a small set of high-risk visual states and pair each with functional assertions where useful.
3. Fix viewport, device scale, browser, OS image, color scheme, locale, timezone, fonts, and feature flags.
4. Seed unique but display-stable synthetic data; define explicit ownership and cleanup.
5. Wait for application state, image decoding, web fonts, and layout readiness through observable conditions.
6. Disable animation through runner support and mask only genuinely irrelevant dynamic regions.
7. Capture a focused component or viewport before adding full-page snapshots; name baselines by meaningful state.
8. Review expected, actual, and diff images at full size and classify rendering product, fixture, platform, or test causes.
9. Update baselines in a separate reviewed action tied to an approved visual change.
10. Repeat changed snapshots in the canonical environment and record per-browser/viewport outcomes.

## Output

- Authored visual checks, deterministic fixtures, and minimal screenshot configuration.
- Expected/actual/diff artifacts with rendering metadata and reviewed disposition.
- Baseline changes linked to an approved reason and reviewer decision.
- A ledger distinguishing proposed, authored, executed, passed, failed, skipped, blocked, and unrun checks.
- Cleanup results and remaining untested themes, states, and responsive sizes.

## Verification

- Confirm baseline and comparison images come from the same canonical browser, OS, fonts, and viewport.
- Inspect diff clusters for semantic impact rather than relying solely on a pixel percentage.
- Check masks and tolerances cannot cover the control, text, or layout the test is meant to protect.
- Validate at least one meaningful responsive and empty/error/loading state according to risk.
- Report environment/image-generation blocks separately from actual visual differences.

## References

- [Playwright visual recipe, readiness helpers, and baseline review checklist](references/guide.md)
- Match screenshot options and update commands to the locally installed runner version.

## Related Skills

- `playwright-automation`
- `cypress-automation`
- `cross-browser-testing`
- `accessibility-testing`
- `test-reliability`
- `test-code-review`

## Anti-Patterns

- DO NOT accept new baselines without inspecting expected, actual, and diff images.
- MUST NOT use large masks or permissive thresholds to hide unexplained rendering instability.
- NEVER compare screenshots produced by unrelated OS/browser/font stacks as if they were equivalent.
- DO NOT rely on arbitrary delays as the primary font, image, or application readiness mechanism.
- MUST NOT call a visual test passed when only a baseline was regenerated.
