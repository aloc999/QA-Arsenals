# Test Environments Guide

Map these templates to existing infrastructure modules and bootstrap commands. Examples are illustrative and unrun; placeholders identify required project evidence.

## Environment Contract

```yaml
environment_id: "qa-<change>-<run>"
purpose: "<test charter>"
owner: "<team>"
lease_expires_at: "<timestamp>"
source_revision: "<application SHA>"
region_or_context: "<approved isolated context>"
services:
  web:
    image: "<approved-registry/path@digest>"
    runtime: "<version>"
    health: "<health route or command>"
  worker:
    image: "<approved-registry/path@digest>"
    health: "<queue consumption or heartbeat check>"
  database:
    engine: "<engine and version>"
    schema: "<migration version>"
dependencies:
  real_owned: ["<owned infrastructure>"]
  shared: ["<shared service and owner>"]
  virtualized: ["<dependency and contract version>"]
configuration:
  versioned_defaults: "<path>"
  secret_references: ["<secret-manager handle>"]
  feature_flags:
    checkout_v2: true
data:
  factory_version: "<version>"
  seed_set: "<synthetic set>"
  run_marker: "qa-<change>-<run>"
limits:
  cost_budget: "<approved budget>"
  readiness_deadline_seconds: 180
cleanup:
  command: "<existing teardown command>"
  preserve: ["<failure artifacts>"]
```

## Readiness Layers

| Layer | Question | Example evidence |
|---|---|---|
| Provisioned | Were owned resources created? | Applied resource inventory |
| Reachable | Does the expected interface respond? | TLS and HTTP response metadata |
| Ready | Can the service handle its intended work? | Contract-specific health response |
| Dependencies ready | Are database, queue, and required APIs usable? | Dependency-specific checks |
| Schema ready | Is the expected migration active? | Read-only migration version query |
| Data ready | Does the synthetic fixture exist and match its contract? | Factory readback |
| Testable | Does a thin public journey work on the deployed revision? | Smoke result with build ID |

## Bounded Readiness Probe

```python
#!/usr/bin/env python3
"""Illustrative stdlib-only probe; configure URLs from approved environment input."""
import json
import os
import time
import urllib.request

url = os.environ["QA_HEALTH_URL"]
deadline = time.monotonic() + int(os.environ.get("QA_DEADLINE_SECONDS", "180"))
last_error = "no attempt made"

while time.monotonic() < deadline:
    try:
        with urllib.request.urlopen(url, timeout=5) as response:
            payload = json.load(response)
            if (
                response.status == 200
                and payload.get("status") == "ready"
                and payload.get("schema") == os.environ["QA_EXPECTED_SCHEMA"]
                and payload.get("revision") == os.environ["QA_EXPECTED_REVISION"]
            ):
                print(json.dumps({"ready": True, "revision": payload["revision"]}))
                raise SystemExit(0)
            last_error = f"unexpected readiness payload: {payload}"
    except Exception as exc:
        last_error = f"{type(exc).__name__}: {exc}"
    time.sleep(2)

print(json.dumps({"ready": False, "last_error": last_error}))
raise SystemExit(1)
```

Avoid logging response bodies that may contain sensitive operational details in a real implementation; return approved diagnostic fields only.

## Provisioning and Drift Ledger

| Item | Declared | Observed | State | Outcome | Evidence / action |
|---|---|---|---|---|---|
| Web image | `<digest>` | `<digest>` | executed | passed | `<inventory>` |
| Database schema | `<version>` | `<version>` | executed | failed | `<migration evidence>` |
| Feature flag | `<value>` | `<value>` | executed | passed | `<effective config>` |
| Managed dependency | `<version>` | `<version>` | blocked | blocked | `<access reason>` |
| Cost check | `<budget>` | `<usage>` | proposed | not-applicable | `<awaiting telemetry>` |
| Reset procedure | `<command>` | `<not run>` | authored | unrun | `<next window>` |

## Thin Environment Journey

```text
1. Resolve the environment through the approved project entry point.
2. Read the deployed build and schema identifiers.
3. Create one synthetic record with the environment run marker.
4. Read it through the public interface and assert the documented contract.
5. Exercise one asynchronous dependency if it is essential to the test scope.
6. Save correlation IDs, sanitized health fields, and test reports.
7. Remove the record through the existing owned-data cleanup helper.
8. Read back the record identifier and capture the cleanup result.
```

This validates a narrow path; broader integration and end-to-end suites retain separate results.

## Safe Teardown Checklist

- [ ] Match environment ID and ownership labels before destructive operations.
- [ ] Export required test output and deployment diagnostics.
- [ ] Stop test workers that can recreate owned records.
- [ ] Remove owned application data through project helpers.
- [ ] Tear down resources in approved dependency order.
- [ ] Verify compute, storage, network, secrets, and DNS inventory for owned leftovers.
- [ ] Record shared resources intentionally retained with their owner.
- [ ] Confirm lease closure and final cost reporting where available.

## Environment Handoff

```text
Environment: <ID, purpose, owner, lease>
Revision and topology: <source SHA, services, dependency substitutions>
Entry points: <approved URLs or commands>
Configuration: <non-secret defaults, flags, secret handles>
Data: <schema, seed version, run marker>
Executed evidence: <provision, readiness, smoke, drift, cleanup outcomes>
Unrun/skipped/blocked: <items with reasons and next conditions>
Recovery: <supported reset, recreate, rollback paths>
Known limits: <performance, external contracts, platforms, shared state>
```
