# Service Virtualization Guide

All snippets are adaptable examples authored for this guide and unrun here. They use WireMock's HTTP admin API and Docker Compose; align image versions, admin routes, matcher features, and startup flags with the installed WireMock release.

## Virtual behavior catalogue

| Consumer need | Controlled virtual behavior | Consumer assertion | Provider compatibility evidence |
|---|---|---|---|
| Normal read | 200 JSON with required fields | Parsed model and rendered/returned result | Contract/schema verification |
| Missing resource | 404 with documented error body | Fallback/error path | Provider error interaction |
| Invalid request | 400/422 with machine-readable code | Validation propagation | Provider schema/example |
| Throttling | 429 with `Retry-After` | Bounded retry/backoff | Provider header contract |
| Dependency failure | 503 JSON or empty body | Circuit/fallback behavior | Real-provider fault observation when available |
| Slow response | Delay longer than client timeout | Timeout and cancellation | Performance/timeout configuration |
| Malformed success | 200 with invalid JSON/shape | Parser failure and safe recovery | Consumer robustness test |
| Stateful sequence | First request differs from second | State transition and retry semantics | Stateful provider contract |

Choose only behaviors the consumer needs. Keep real-provider uncertainty visible in the catalogue.

## Adaptable isolated service

```yaml
# compose.virtual.yaml
services:
  wiremock:
    image: "wiremock/wiremock:${WIREMOCK_VERSION:?set WIREMOCK_VERSION}"
    ports:
      - "127.0.0.1:${WIREMOCK_PORT:-18080}:8080"
    volumes:
      - "./wiremock:/home/wiremock:ro"
    command: ["--verbose"]
    healthcheck:
      test: ["CMD", "curl", "-fsS", "http://127.0.0.1:8080/__admin/health"]
      interval: 1s
      timeout: 2s
      retries: 30
```

Use the repository-approved `WIREMOCK_VERSION` and a unique Compose project name. The read-only mount protects source mappings; tests that create mappings through the admin API require a dedicated instance and explicit cleanup.

## Adaptable file-backed mapping

```json
{
  "request": {
    "method": "GET",
    "urlPath": "/projects/qa-virtual",
    "headers": {
      "Accept": { "contains": "application/json" }
    }
  },
  "response": {
    "status": 200,
    "headers": {
      "Content-Type": "application/json",
      "Cache-Control": "no-store"
    },
    "jsonBody": {
      "id": "qa-virtual",
      "name": "Virtual project"
    }
  }
}
```

Place this JSON under the WireMock mappings directory used by the repository, commonly `wiremock/mappings/`. Match a required authorization header's presence or test-only value when the consumer contract depends on it, without storing live credentials.

## Adaptable fault mapping

```json
{
  "request": {
    "method": "GET",
    "urlPath": "/projects/qa-slow"
  },
  "response": {
    "status": 503,
    "fixedDelayMilliseconds": 750,
    "headers": { "Content-Type": "application/json" },
    "jsonBody": { "code": "DEPENDENCY_UNAVAILABLE" }
  }
}
```

Set the consumer timeout below 750 ms for a timeout case, or above it for a delayed-error case. Record both values. Use a unique scenario name for stateful tests and restore it during teardown.

## Adaptable programmatic lifecycle and request verification

```js
// virtual-service.test.js
import assert from 'node:assert/strict';
import { randomUUID } from 'node:crypto';
import { after, before, test } from 'node:test';

const baseUrl = process.env.QA_VIRTUAL_URL;
const resourceId = `qa-${randomUUID()}`;
let mappingId;
before(async () => {
  const response = await fetch(`${baseUrl}/__admin/mappings`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      request: { method: 'GET', urlPath: `/projects/${resourceId}` },
      response: { status: 200, jsonBody: { id: resourceId, name: 'Owned virtual project' } },
    }),
  });
  assert.equal(response.status, 201);
  mappingId = (await response.json()).id;
});

test('consumer receives the stub and sends the expected request', async () => {
  const response = await fetch(`${baseUrl}/projects/${resourceId}`, {
    headers: { Accept: 'application/json' },
  });
  assert.equal(response.status, 200);
  assert.equal((await response.json()).id, resourceId);

  const journal = await fetch(`${baseUrl}/__admin/requests/find`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ method: 'GET', urlPath: `/projects/${resourceId}` }),
  });
  assert.equal(journal.status, 200);
  const requests = await journal.json();
  assert.equal(requests.requests.length, 1);
});

after(async () => {
  if (mappingId) {
    const cleanup = await fetch(`${baseUrl}/__admin/mappings/${mappingId}`, { method: 'DELETE' });
    assert.equal(cleanup.status, 200);
  }
});
```

Replace direct `fetch` with the actual consumer client to test deserialization and headers. The unique URL prevents broad matching and the mapping ID scopes teardown. Add an unmatched-request check on dedicated instances when strict matching is required.

## Proposed lifecycle commands

```bash
# Proposed commands; retain one Compose project name throughout the same shell/run.
export WIREMOCK_VERSION='<repository-approved-version>'
export COMPOSE_PROJECT_NAME="qa-virtual-${USER}-$$"
docker compose -f compose.virtual.yaml up -d --wait
docker compose -f compose.virtual.yaml logs wiremock > artifacts/wiremock.log
docker compose -f compose.virtual.yaml down -v
```

Confirm the image provides `curl` and the health route; otherwise replace the probe with its documented equivalent. `--wait` uses the bounded healthcheck, and startup status remains separate from test status.

## Verification and cleanup checklist

- [ ] The virtual service, consumer, mappings, and test run share an explicit run ID.
- [ ] Unknown methods/paths produce an observable unmatched result instead of an accidental broad success.
- [ ] Response schemas and headers match the current approved provider examples or contract.
- [ ] Latency, retry count, error body, and consumer timeout are recorded for fault scenarios.
- [ ] Request-journal assertions cover required payload/header semantics and exact call counts.
- [ ] Real-provider contract/integration checks remain separately reported.
- [ ] Dynamic mappings/scenarios are deleted by ID and owned containers/ports are released.
- [ ] Failed consumer checks, blocked virtual-service startup, cleanup failures, declared skips, and unrun cases stay distinct.
