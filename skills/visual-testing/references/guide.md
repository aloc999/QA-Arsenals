# Visual Testing Guide

All snippets are adaptable examples authored for this guide and unrun here. They use Playwright Test screenshot assertions; align option names, snapshot paths, and update flags with the installed version and existing config.

## Deterministic rendering checklist

- [ ] Use the repository's canonical CI image or browser container for baseline generation and comparison.
- [ ] Pin browser, OS image, viewport, device scale factor, locale, timezone, theme, and font assets.
- [ ] Seed stable display values with run-owned IDs kept outside captured regions.
- [ ] Wait for route-specific content, image decoding, `document.fonts.ready`, and layout stability.
- [ ] Disable CSS animations/transitions through screenshot options and model app-specific motion separately.
- [ ] Mask timestamps, random avatars, or cursors only when unrelated to the visual requirement.
- [ ] Prefer one component/state per image and a tight threshold justified by observed rendering noise.

## Adaptable visual test

```ts
// tests/visual/project-summary.spec.ts
import { expect, test } from '@playwright/test';

test.use({
  viewport: { width: 1280, height: 720 },
  deviceScaleFactor: 1,
  colorScheme: 'light',
  reducedMotion: 'reduce',
  locale: 'en-US',
  timezoneId: 'UTC',
});

test('populated project summary keeps its desktop layout', async ({ page }) => {
  // Replace with an existing fixture that creates stable, run-owned display data.
  await page.goto('/projects/qa-visual-fixture?theme=light');

  const summary = page.getByTestId('project-summary');
  await expect(summary).toBeVisible();
  await expect(summary.getByRole('heading', { name: 'Quarterly plan' })).toBeVisible();
  await page.evaluate(async () => {
    await document.fonts.ready;
    const images = Array.from(document.images);
    await Promise.all(images.map((image) => image.decode()));
  });

  await expect(summary).toHaveScreenshot('project-summary-desktop.png', {
    animations: 'disabled',
    caret: 'hide',
    scale: 'css',
    maxDiffPixelRatio: 0.001,
  });
});
```

The fixed route and content are placeholders for a dedicated read-only visual fixture. Suites creating records per run can inject the owned project ID through the environment while preserving identical display values; keep unique cleanup identifiers in backend metadata rather than rendering them into the compared area.

## Adaptable state matrix

```ts
// Illustrative test declarations; reuse a parameterized fixture only when setup is truly shared.
const states = [
  { name: 'empty', route: '/projects/qa-visual-empty' },
  { name: 'error', route: '/projects/qa-visual-error' },
] as const;

for (const state of states) {
  test(`project summary: ${state.name}`, async ({ page }) => {
    await page.goto(state.route);
    const summary = page.getByTestId('project-summary');
    await expect(summary).toBeVisible();
    await expect(summary).toHaveScreenshot(`project-summary-${state.name}.png`, {
      animations: 'disabled',
      caret: 'hide',
    });
  });
}
```

Add viewport/theme projects only for states where the extra image has decision value. Pair the empty/error images with text and role assertions when those semantics matter.

## Readiness and stabilization ladder

1. Assert a route-specific element that represents completed data loading.
2. Await application requests through existing fixtures or response conditions when rendering depends on them.
3. Await `document.fonts.ready` and `HTMLImageElement.decode()` for captured assets.
4. Use runner animation disabling and application-supported reduced motion.
5. Freeze time through the runner's installed clock API or a fixture-provided display timestamp.
6. Mask a narrowly scoped dynamic locator and explain why its content is outside the requirement.
7. Investigate subpixel noise before changing `threshold` or `maxDiffPixelRatio`.

## Proposed execution and baseline workflow

```bash
# Proposed comparison commands; confirm project names and snapshot path conventions.
npx playwright test tests/visual/project-summary.spec.ts --project=chromium
npx playwright show-report

# A separate, reviewed baseline-generation command, not evidence of comparison success.
npx playwright test tests/visual/project-summary.spec.ts --project=chromium --update-snapshots
```

Record baseline revision, comparison revision, image path, runner/browser/OS, viewport, theme, and fixture ID for every result. Keep generated actual/diff artifacts separate from approved expected images.

## Diff triage and review checklist

- [ ] Open expected, actual, and diff images at native scale and inspect all changed regions.
- [ ] Identify whether the change reflects approved design, a product regression, data, font, platform, or test instability.
- [ ] Compare computed style and DOM only after establishing where the pixels differ.
- [ ] Check that anti-aliasing tolerance is small and does not conceal shifted or missing content.
- [ ] Obtain the project's visual/design approval for intentional baseline changes.
- [ ] Re-run comparison after the baseline update and label that as a separate executed check.
- [ ] Retain failed comparisons, declared skips, blocked rendering, and unrun matrix entries as distinct statuses.
- [ ] Confirm test-owned records are cleaned and dedicated read-only visual fixtures remain unchanged.
