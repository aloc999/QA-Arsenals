# Cypress Automation Guide

All snippets are adaptable examples authored for this guide and unrun here. Match the repository's Cypress version, module format, selectors, routes, and support-file exports.

## Preflight checklist

- [ ] Read the lockfile, Cypress config, `support/e2e` file, custom commands, and CI invocation.
- [ ] Determine whether the project uses end-to-end mode, component mode, or both.
- [ ] Inventory installed accessible-query plugins before selecting locator syntax.
- [ ] Define unique test-data prefixes and cleanup ownership for every state-creating spec.
- [ ] Identify real requests that provide useful synchronization signals.
- [ ] Keep external-service stubs separate from full-stack smoke coverage.
- [ ] Note blocked credentials, services, or browser dependencies explicitly.

## Adaptable configuration

```js
// cypress.config.js — merge with existing node events and project settings.
const { defineConfig } = require('cypress');

module.exports = defineConfig({
  e2e: {
    baseUrl: process.env.QA_BASE_URL || 'http://127.0.0.1:3000',
    specPattern: 'cypress/e2e/**/*.cy.js',
    supportFile: 'cypress/support/e2e.js',
    testIsolation: true,
    retries: 0,
    screenshotsFolder: 'artifacts/cypress/screenshots',
    videosFolder: 'artifacts/cypress/videos',
    video: true,
    setupNodeEvents(on, config) {
      // Preserve existing plugin registrations here.
      return config;
    },
  },
});
```

Confirm artifact options against the installed Cypress release. Keep browser launch policy and reporter configuration in the project's established location.

## Adaptable lifecycle spec

```js
// cypress/e2e/project.cy.js
describe('owned project lifecycle', () => {
  let projectId;

  afterEach(() => {
    if (!projectId) return;
    cy.request({
      method: 'DELETE',
      url: `/api/projects/${projectId}`,
      failOnStatusCode: false,
    }).then((response) => {
      expect([200, 202, 204, 404], 'cleanup status').to.include(response.status);
    });
  });

  it('creates and views a project through the member UI', () => {
    const name = `qa-${Cypress._.uniqueId(Date.now())}-${Cypress.env('WORKER_INDEX') || 'local'}`;
    cy.intercept('POST', '**/api/projects').as('createProject');
    cy.visit('/projects');

    cy.get('[data-cy=create-project]').click();
    cy.get('[data-cy=project-name]').clear().type(name);
    cy.get('[data-cy=save-project]').click();
    cy.wait('@createProject').then((interception) => {
      expect(interception.response?.statusCode).to.equal(201);
      projectId = interception.response.body.id;
    });

    cy.contains('[data-cy=project-link]', name).should('be.visible').click();
    cy.get('[data-cy=project-heading]').should('have.text', name);
  });
});
```

The `afterEach` cleanup uses a test-owned ID and also runs after a failed assertion. In an established suite, move this lifecycle into the existing fixture layer. Replace status codes and selectors with observed application contracts.

## Deterministic custom command

```js
// cypress/support/e2e.js — adapt to the project's test-support API.
Cypress.Commands.add('createOwnedProject', (name) => {
  return cy.request({
    method: 'POST',
    url: '/api/test-support/projects',
    headers: { 'X-QA-Run': Cypress.env('QA_RUN_ID') || 'local' },
    body: { name },
  }).then((response) => {
    expect(response.status).to.equal(201);
    expect(response.body).to.have.property('id');
    return response.body;
  });
});
```

Call it with `cy.createOwnedProject(name).then((project) => { ... })`. Returning the chain makes the command queue and failures visible. Test-support routes require environment-gated authorization and cleanup policy.

## Session caching outline

```js
// Adapt cache keys to the actual user fixture and login flow.
function loginAs(member) {
  cy.session(
    ['member', member.id, member.tokenVersion],
    () => {
      cy.visit('/login');
      cy.get('[data-cy=email]').type(member.email);
      cy.get('[data-cy=password]').type(member.password, { log: false });
      cy.get('[data-cy=submit]').click();
      cy.location('pathname').should('eq', '/projects');
    },
    { validate: () => cy.request('/api/session').its('status').should('eq', 200) },
  );
}
```

Use a synthetic member supplied by the existing fixture system. Keep secrets out of command logs and cached artifacts, and vary the cache key whenever identity or authorization changes.

## Debugging and execution template

```bash
# Proposed commands; use the package manager and scripts already in the repository.
npx cypress run --spec cypress/e2e/project.cy.js --browser electron
npx cypress run --spec cypress/e2e/project.cy.js --browser chrome
npx cypress open
```

For each run, capture the exit code, Cypress/browser version, spec, base URL alias, and artifact directory. Repeatability needs separate attempt records rather than a single summary label.

## Failure triage checklist

- [ ] Locate the last successful command and the first assertion or request that diverged.
- [ ] Compare the intercepted request payload, status, and response with the expected contract.
- [ ] Check whether an element was detached, covered, duplicated, or rendered in a different origin.
- [ ] Inspect session validation and test isolation before sharing state between specs.
- [ ] Classify product, test, data, environment, or unresolved cause from the available evidence.
- [ ] Distinguish first-attempt failure, retry failure, retry pass, declared skip, blocked setup, and unrun work.
- [ ] Verify residual test records and remove only resources owned by the current run.
