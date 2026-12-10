---
name: cross-browser-testing
description: Builds evidence-based browser and device matrices and diagnoses engine-specific behavior. Use when asked about cross-browser coverage, Safari or Firefox failures, Playwright projects, BrowserStack, Sauce Labs, or compatibility testing.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: specialized
---

# Cross-Browser Testing

Choose browser coverage from product commitments and user evidence, then isolate engine-specific failures with comparable artifacts.

## When to Use

- A supported-browser matrix needs creation or rationalization.
- A defect appears only in Safari, Firefox, Chromium, or a device class.
- Critical journeys need coverage across engines, viewports, or input modes.
- A browser cloud or Playwright project matrix needs configuration.
- A compatibility fix needs before-and-after verification.

## Inputs

- Supported browsers, devices, operating systems, and `.agents/qa-context.md` when present.
- Product analytics or contractual platform commitments with their dates and sample limits.
- Existing Playwright, Cypress, WebDriver, and browser-cloud configuration.
- Critical journeys, rendering risks, input modes, authentication, and test data.
- Network, locale, timezone, viewport, and accessibility settings relevant to the behavior.
- Historical engine-specific defects and available comparison artifacts.

## Workflow

1. Define the compatibility contract from supported platforms rather than installing every available browser.
2. Use current user evidence and business criticality to rank engines, versions, devices, and input modes.
3. Inspect existing runner projects and cloud capabilities; reuse naming, secrets, and artifact conventions.
4. Select journeys that exercise navigation, forms, media, storage, downloads, rendering, and relevant integrations.
5. Pin viewport, locale, timezone, color scheme, and reduced motion where they affect comparison.
6. Run the same revision and data preconditions across the selected matrix and retain per-project results.
7. Reproduce an engine-specific failure with trace, console, network, screenshot, and exact platform details.
8. Bisect feature support, CSS, timing, policy, and application code hypotheses without masking the original behavior.
9. Add a focused regression case at the cheapest level that detects the incompatibility.
10. Verify the fixed and healthy control projects, then record unsupported or unexecuted combinations explicitly.

## Output

- A prioritized browser and device matrix with rationale and ownership.
- Reusable runner or cloud configuration following existing project conventions.
- Per-engine execution results tied to one revision and comparable data.
- Engine-specific defect evidence and a focused regression case.
- A residual coverage list for unexecuted, unsupported, or blocked combinations.

## Verification

- Confirm each matrix row ran the intended browser engine and platform.
- Compare the same application revision, journey, locale, and data state.
- Check screenshots for actual rendering rather than relying on a passed navigation.
- Inspect console and network evidence for policy or engine differences.
- Run the original failing engine and a healthy control after a fix.
- Report cloud-browser failures separately from application assertion failures.

## References

- [Practical templates and field checklist](references/guide.md)

## Related Skills

- playwright-automation
- mobile-testing
- visual-testing
- accessibility-testing
- test-reliability

## Anti-Patterns

- DO NOT claim coverage for browser versions or devices that were not executed.
- MUST NOT treat Chromium emulation as proof of behavior on a real mobile device.
- NEVER change application settings until an unexplained engine failure disappears.
- DO NOT accept a layout screenshot without checking the corresponding interactions.
- MUST NOT expand the matrix without user, contract, or risk rationale.
