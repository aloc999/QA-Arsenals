# API Testing Guide

All snippets are adaptable examples authored for this guide and unrun here. The Python examples assume a project that already uses `pytest` and `httpx`; translate them to the installed runner and client otherwise.

## Risk-to-case matrix

| Risk | Positive check | Negative/boundary check | Evidence |
|---|---|---|---|
| Resource lifecycle | Create, read, update, delete owned item | Duplicate create or read after delete | Status + resource ID + invariant |
| Authorization | Owner/member permitted action | Anonymous, other tenant, lower role | Actor + expected denial + absence of effect |
| Validation | Minimum/maximum accepted values | Empty, wrong type, oversized, unknown field | Machine-readable error code |
| Idempotency | Reused key returns one logical result | Same key with changed payload | Replay response + resource count |
| Pagination | Stable page size and ordering | Invalid cursor, final page, concurrent insert | Cursor + ordered IDs |
| GraphQL | Requested fields and nullability | Unknown field, unauthorized node, depth limit | `data`/`errors` shape + side effect |
| Webhooks | Valid signature and unique event | Invalid signature, duplicate event, reordering | Delivery ID + processed count |

Treat undocumented expected values as hypotheses until product behavior or an approved contract resolves them.

## Adaptable client and ownership fixtures

```python
# conftest.py
import os
from uuid import uuid4

import httpx
import pytest


@pytest.fixture(scope="session")
def api():
    token = os.environ.get("QA_API_TOKEN")
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    with httpx.Client(
        base_url=os.environ["QA_API_BASE_URL"],
        headers=headers,
        timeout=httpx.Timeout(10.0, connect=3.0),
    ) as client:
        yield client


@pytest.fixture
def widget_cleanup(api):
    resource_ids = []
    yield resource_ids
    for resource_id in resource_ids:
        cleanup = api.delete(f"/widgets/{resource_id}")
        assert cleanup.status_code in {200, 202, 204, 404}, cleanup.text


@pytest.fixture
def owned_widget(api, widget_cleanup):
    run_id = f"qa-{uuid4()}"
    response = api.post("/widgets", json={"name": run_id})
    response.raise_for_status()
    created = response.json()
    widget_cleanup.append(created["id"])
    return created, run_id
```

Use the application's actual resource path and creation contract. A fixture teardown failure is a distinct cleanup failure even if the test body passed.

## Adaptable behavioral tests

```python
# test_widgets.py
from uuid import uuid4

import httpx


def test_owner_reads_owned_widget(api, owned_widget):
    widget, run_id = owned_widget
    response = api.get(f"/widgets/{widget['id']}")

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("application/json")
    body = response.json()
    assert set(body) >= {"id", "name", "version"}
    assert body["id"] == widget["id"]
    assert body["name"] == run_id
    assert isinstance(body["version"], int)


def test_anonymous_cannot_read_owned_widget(api, owned_widget):
    widget, _ = owned_widget
    with httpx.Client(base_url=str(api.base_url), timeout=10.0) as anonymous:
        response = anonymous.get(f"/widgets/{widget['id']}")

    assert response.status_code in {401, 403}
    assert "id" not in response.json()
```

For an authorization check, the strongest evidence includes an unchanged resource after the denied mutation. Add a second synthetic tenant to test object-level authorization rather than treating anonymous denial as sufficient.

## Adaptable idempotency probe

```python
def test_repeated_key_does_not_duplicate(api, widget_cleanup):
    key = f"qa-{uuid4()}"
    payload = {"name": f"widget-{key}"}
    headers = {"Idempotency-Key": key}
    first = api.post("/widgets", json=payload, headers=headers)
    assert first.status_code in {200, 201}
    resource_id = first.json()["id"]
    widget_cleanup.append(resource_id)

    second = api.post("/widgets", json=payload, headers=headers)
    assert second.status_code in {200, 201}
    assert second.json()["id"] == resource_id
```

The shared teardown deletes each registered ID once and reports cleanup errors separately from test-body assertions. If creation fails before an ID is available, report cleanup as not applicable and retain the run tag for inspection.

## Schema and GraphQL notes

- Validate JSON against the locally installed schema validator, pinning formats and additional-property policy explicitly.
- Contract shape checks complement field-level assertions such as tenant ownership, totals, and state transitions.
- For GraphQL, assert selected `data` paths and stable `errors[].extensions.code`; retain the operation name and sanitized variables.
- Distinguish transport failures, HTTP errors, GraphQL errors, and assertion failures in the run ledger.
- Test server-side filtering by requesting another tenant's identifier, not by relying on hidden UI controls.

## Proposed execution and evidence template

```bash
# Proposed commands; adapt to the project's dependency runner and paths.
QA_API_BASE_URL=http://127.0.0.1:8000 QA_API_TOKEN="$QA_API_TOKEN" \
  pytest -q test_widgets.py --junitxml=artifacts/api-results.xml
```

```text
Case ID / requirement:
Status: proposed | authored | executed-passed | executed-failed | skipped | blocked | unrun
Actor / tenant / role:
Request: METHOD path (redacted body reference)
Observed: HTTP status, selected fields, side effect
Data: run tag, resource ID, cleanup result
Evidence: sanitized log/report path, revision, environment alias
```

A skipped test has an explicit runner skip; a blocked test lacks a prerequisite and has no behavioral verdict. Preserve raw output separately from redacted evidence.
