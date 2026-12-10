# Playwright Automation Guide

All snippets are adaptable examples authored for this guide and unrun here. Align routes, selectors, imports, and options with the repository and its installed Playwright version.

## Discovery and design checklist

- [ ] Read `package.json`, lockfile, Playwright config, fixtures, and CI test command.
- [ ] Identify the existing `testIdAttribute`, base URL, reporter, artifact, and browser-project conventions.
- [ ] Write the actor, preconditions, action, and single observable outcome in one sentence.
- [ ] Assign each worker its own user/records and define cleanup ownership.
- [ ] List the few API or UI steps that establish state; keep the asserted journey in the browser.
- [ ] Decide which lower-level tests already cover validation, permissions, and calculations.
- [ ] Record unavailable environments or credentials as blocked prerequisites, not skipped assertions.

## Adaptable configuration

```ts
// playwright.config.ts — merge into the existing file rather than replacing it.
import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: './tests/e2e',
  outputDir: 'artifacts/playwright',
  fullyParallel: true,
  forbidOnly: Boolean(process.env.CI),
  retries: 0,
  reporter: [['list'], ['html', { outputFolder: 'artifacts/report', open: 'never' }]],
  use: {
    baseURL: process.env.QA_BASE_URL ?? 'http://127.0.0.1:3000',
    testIdAttribute: 'data-testid',
    locale: 'en-US',
    timezoneId: 'UTC',
    trace: 'retain-on-failure',
    screenshot: 'only-on-failure',
    video: 'retain-on-failure',
  },
});
```

Reuse the repository's `webServer`, projects, global setup, and launch options when present. Add shards only after a focused local run; CI shard syntax must match the installed CLI.

## Adaptable page object and test

```ts
// tests/e2e/project-page.ts
import { expect, type Page } from '@playwright/test';

export class ProjectPage {
  constructor(private readonly page: Page) {}

  async open() {
    await this.page.goto('/projects');
    await expect(this.page.getByRole('heading', { name: 'Projects' })).toBeVisible();
  }

  async create(name: string) {
    await this.page.getByRole('button', { name: 'Create project' }).click();
    await this.page.getByLabel('Project name').fill(name);
    await this.page.getByRole('button', { name: 'Save project' }).click();
    await expect(this.page.getByRole('link', { name })).toBeVisible();
  }

  async removeIfPresent(name: string) {
    const link = this.page.getByRole('link', { name });
    if (await link.count() === 0) return;
    await link.click();
    await this.page.getByRole('button', { name: 'Delete project' }).click();
    await this.page.getByRole('button', { name: 'Confirm deletion' }).click();
    await expect(link).toHaveCount(0);
  }
}
```

```ts
// tests/e2e/project.spec.ts
import { randomUUID } from 'node:crypto';
import { expect, test } from '@playwright/test';
import { ProjectPage } from './project-page';

test('member creates and removes an owned project', async ({ page }) => {
  const projects = new ProjectPage(page);
  const name = `qa-${randomUUID()}`;
  let creationAttempted = false;

  await projects.open();
  try {
    creationAttempted = true;
    await projects.create(name);
    await page.getByRole('link', { name }).click();
    await expect(page.getByRole('heading', { name })).toBeVisible();
  } finally {
    if (creationAttempted) {
      await projects.open();
      await projects.removeIfPresent(name);
    }
  }
});
```

This example deliberately uses idempotent UI cleanup because it demonstrates one complete lifecycle, including cleanup after an attempted create. A project with an established fixture API can move setup and cleanup there while retaining the browser assertion.

## Selector and synchronization ladder

1. Use `getByRole` with an accessible name for controls and headings.
2. Use `getByLabel` for form inputs and `getByText` for meaningful visible copy.
3. Use `getByTestId` for stable, non-semantic targets already covered by the project's convention.
4. Scope locators with `locator` or `filter` when repeated components make a match ambiguous.
5. Assert the event that unlocks the next action, such as a response-backed row becoming visible.
6. Use `expect.poll` for a value that changes outside normal locator auto-waiting.

## Fixture contract

A useful fixture names its owner and exposes teardown even when setup fails:

```ts
// Pseudocode-shaped TypeScript: adapt to the project's fixture interfaces.
// test.extend<{ ownedProject: OwnedProject }>({
//   ownedProject: async ({ request }, use) => {
//     const resource = await createViaExistingFixture(request, uniqueName());
//     try { await use(resource); }
//     finally { await removeViaExistingFixture(request, resource.id); }
//   },
// });
```

The commented block is intentionally a design template, not executable source.

## Focused execution template

```bash
# Proposed commands; verify scripts and flags locally before recording results.
npx playwright test tests/e2e/project.spec.ts --project=chromium --trace=on
npx playwright test tests/e2e/project.spec.ts --project=chromium --repeat-each=3
npx playwright show-trace artifacts/playwright/<test-run>/trace.zip
```

Save stdout, exit status, revision, base URL alias, and test-data prefix beside the reported results. Credentials belong in the existing secret mechanism rather than the ledger.

## Trace triage checklist

- [ ] Confirm the failed action, locator snapshot, and elapsed auto-wait interval in the trace.
- [ ] Compare expected and actual URL, role, and visible state at the failure point.
- [ ] Inspect relevant console errors and failed or unexpected network calls.
- [ ] Classify product defect, test defect, data collision, environment failure, or unresolved cause.
- [ ] Reproduce once with tracing, then check the focused test without tracing.
- [ ] Mark an unexecuted test unrun and an unavailable dependency blocked; reserve skipped for declared test skips.
- [ ] Keep failed, passed-on-first-attempt, and passed-on-retry outcomes separate in the final ledger.
