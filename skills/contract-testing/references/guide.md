# Contract Testing Guide

All snippets are adaptable examples authored for this guide and unrun here. They use Pact V3-style JavaScript APIs and built-in `fetch`; align imports, matcher syntax, verifier options, and broker workflows with the installed `@pact-foundation/pact` version.

## Interaction design checklist

- [ ] Name one consumer, one provider, and the actual consumer operation.
- [ ] Include the request method/path, meaningful headers, and body fields the consumer sends.
- [ ] Match required response fields and types; leave unrelated provider fields flexible.
- [ ] Use matchers for variable values and explicit examples for semantic clarity.
- [ ] Give each provider state a deterministic setup and teardown path.
- [ ] Add only errors the consumer deliberately handles, such as absent resource or validation failure.
- [ ] Version artifacts with immutable source/build metadata and retain compatibility decisions.

## Adaptable consumer test

```js
// consumer/project-contract.test.js
const assert = require('node:assert/strict');
const path = require('node:path');
const test = require('node:test');
const { PactV3, MatchersV3 } = require('@pact-foundation/pact');

const { like } = MatchersV3;
const provider = new PactV3({
  consumer: process.env.QA_CONSUMER || 'project-web',
  provider: process.env.QA_PROVIDER || 'project-api',
  dir: path.resolve(__dirname, 'pacts'),
});

test('consumer reads the fields it renders for a project', async () => {
  await provider.addInteraction({
    states: [{ description: 'project qa-contract exists' }],
    uponReceiving: 'a request for the contract project',
    withRequest: {
      method: 'GET',
      path: '/projects/qa-contract',
      headers: { Accept: 'application/json' },
    },
    willRespondWith: {
      status: 200,
      headers: { 'Content-Type': 'application/json' },
      body: like({ id: 'qa-contract', name: 'Contract example' }),
    },
  }).executeTest(async (mockServer) => {
    const response = await fetch(`${mockServer.url}/projects/qa-contract`, {
      headers: { Accept: 'application/json' },
    });
    assert.equal(response.status, 200);
    const project = await response.json();
    assert.equal(project.id, 'qa-contract');
    assert.equal(typeof project.name, 'string');
  });
});
```

Call the real consumer client instead of raw `fetch` when one exists; that verifies serialization and parsing at the consumer boundary. `like` preserves the example shape while allowing provider-specific values.

## Adaptable provider verification

```js
// provider/verify-contract.js
const path = require('node:path');
const { Verifier } = require('@pact-foundation/pact');

async function main() {
  const baseUrl = process.env.QA_PROVIDER_URL;
  const verifier = new Verifier({
    provider: process.env.QA_PROVIDER || 'project-api',
    providerBaseUrl: baseUrl,
    pactUrls: [path.resolve(__dirname, '../consumer/pacts')],
    stateHandlers: {
      'project qa-contract exists': async () => {
        const response = await fetch(`${baseUrl}/test-support/projects`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ id: 'qa-contract', name: 'Provider-owned fixture' }),
        });
        if (!response.ok) throw new Error(`provider state status ${response.status}`);
      },
    },
    publishVerificationResult: false,
  });
  await verifier.verifyProvider();
}

main().catch((error) => {
  console.error(error.message);
  process.exitCode = 1;
});
```

The `/test-support/projects` route is a placeholder for the provider's isolated fixture mechanism. Use a dedicated provider instance and clean its schema after verification. For broker workflows, replace `pactUrls` with the installed verifier's authenticated selector options and publish only intentional CI builds.

## Schema compatibility dimensions

| Change | Compatibility question | Evidence to retain |
|---|---|---|
| Optional response field added | Existing consumers ignore or handle it | Consumer verification + schema diff |
| Required response field removed | Which consumer versions still read it | Consumer list + failed compatibility check |
| Type/nullability changed | Deserializers accept every observed value | Contract tests + representative payload |
| Request field made required | Older consumers already send it | Deployed-version request verification |
| Enum value added | Consumers handle unknown values | Consumer behavior + rollout policy |
| Event renamed/rekeyed | Producers and consumers share correlation semantics | Message pact + metadata assertions |

Schema compatibility and consumer-driven contracts answer complementary questions; choose the combination that matches the boundary.

## Proposed execution and release evidence

```bash
# Proposed commands; adapt paths and package scripts to the repository.
node --test consumer/project-contract.test.js
QA_PROVIDER_URL=http://127.0.0.1:18080 node provider/verify-contract.js
```

```text
Artifact: consumer / provider / immutable version / source revision / path
Generation: authored | generated | generation-failed | unrun
Provider state: fixture ID / setup result / cleanup result
Verification: interaction ID / passed | failed | blocked | unrun / report path
Publication: published version | skipped by policy | failed | not attempted
Deployment gate: consumer version + provider version + target environment + observed decision
```

Generation does not imply verification, and local verification does not imply broker publication or deployment approval. Preserve each as a separate fact.

## Contract review checklist

- [ ] Expectations reflect actual consumer code and deliberate error handling.
- [ ] Provider verification traverses real routing, authentication test configuration, serialization, and business logic.
- [ ] Provider states create synthetic, isolated data and remove it afterward.
- [ ] Matchers tolerate benign variation without allowing missing or wrongly typed required fields.
- [ ] Pact/schema diffs receive consumer and provider owner review.
- [ ] Version selectors cover the versions currently deployed and the candidate release.
- [ ] Failed, skipped, blocked, unpublished, and unrun states are not collapsed into a single green/red label.
