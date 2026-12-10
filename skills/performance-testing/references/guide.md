# Performance Testing Guide

All snippets are adaptable examples authored for this guide and unrun here. They use k6 JavaScript APIs; align options, endpoints, thresholds, and metrics with the installed k6 version and system contract.

## Workload definition template

```text
Question / SLO:
Deployment revision and environment topology:
Transactions and relative mix:
Open arrival rate or closed concurrency model:
Think time / pacing / payload sizes:
Synthetic users, tenants, and data cardinality:
Warm-up, measurement window, ramp, and safety stop:
Latency percentile, error-rate, and throughput thresholds:
Service/database/queue/client telemetry:
Baseline run and comparison variables:
```

Choose open arrival-rate models when incoming request rate is the requirement; choose closed virtual-user models when concurrent user behavior is the requirement. Keep this choice stable during comparisons.

## Adaptable k6 scenario

```js
// performance/projects.k6.js
import http from 'k6/http';
import { check, sleep } from 'k6';

const BASE_URL = __ENV.QA_BASE_URL;
const TOKEN = __ENV.QA_API_TOKEN;
const auth = { headers: { Authorization: `Bearer ${TOKEN}` } };

export const options = {
  scenarios: {
    steady_reads: {
      executor: 'constant-vus',
      exec: 'readOwnedProject',
      vus: Number(__ENV.QA_VUS || 2),
      duration: __ENV.QA_DURATION || '2m',
      gracefulStop: '10s',
    },
  },
  thresholds: {
    'http_req_failed{scenario:steady_reads}': ['rate<0.01'],
    'http_req_duration{scenario:steady_reads}': ['p(95)<500'],
    'checks{scenario:steady_reads}': ['rate>0.99'],
  },
};

export function setup() {
  const response = http.post(
    `${BASE_URL}/projects`,
    JSON.stringify({ name: `qa-perf-${__ENV.QA_RUN_ID}` }),
    { headers: { ...auth.headers, 'Content-Type': 'application/json' } },
  );
  if (response.status !== 201) throw new Error(`setup status ${response.status}`);
  return { projectId: response.json('id') };
}

export function readOwnedProject(data) {
  const response = http.get(`${BASE_URL}/projects/${data.projectId}`, {
    ...auth,
    tags: { operation: 'read_owned_project' },
  });
  check(response, {
    'read status is 200': (r) => r.status === 200,
    'read returns requested project': (r) => r.json('id') === data.projectId,
  });
  sleep(Number(__ENV.QA_THINK_SECONDS || 1));
}

export function teardown(data) {
  const response = http.del(`${BASE_URL}/projects/${data.projectId}`, null, auth);
  if (![200, 202, 204, 404].includes(response.status)) {
    console.error(`cleanup status ${response.status} for run ${__ENV.QA_RUN_ID}`);
  }
}
```

Use a dedicated environment and adapt creation/deletion to existing fixture APIs. This closed-model example measures one read per iteration plus think time; setup and teardown are separate k6 lifecycle phases. Threshold values are placeholders, not universal SLOs.

## Load-profile ladder

| Profile | Purpose | Typical design | Primary evidence |
|---|---|---|---|
| Smoke | Validate script and environment | Minimal load for a short window | Correct responses + clean setup |
| Baseline | Establish comparison point | Representative steady load | Latency/throughput/resource curves |
| Average load | Check normal SLO behavior | Expected traffic mix and duration | Thresholds + stable utilization |
| Peak load | Check known busy period | Approved peak arrival rate | Headroom + saturation signals |
| Stress | Find failure mode/headroom | Controlled stages beyond expected load | Breakpoint + recovery + errors |
| Soak | Detect leaks/drift | Sustained representative load | Memory/connections/latency over time |
| Spike | Check abrupt traffic change | Fast ramp, hold, controlled drop | Queueing + autoscaling + recovery |

Run each profile only as far as its question requires. Record incomplete or safety-stopped profiles with their achieved load and partial evidence.

## Proposed execution template

```bash
# Proposed commands; verify CLI flags and output support in the installed k6 release.
QA_BASE_URL=https://test.example.invalid QA_API_TOKEN="$QA_API_TOKEN" \
QA_RUN_ID="qa-run-001" QA_VUS=2 QA_DURATION=2m \
  k6 run --summary-export=artifacts/k6-summary.json performance/projects.k6.js

k6 run --help
```

The `.invalid` URL is a deliberate placeholder. Capture the exact script/config, environment capacity, generator metrics, deployment revision, run timestamps, command exit code, and dashboard time range. Restrict exported artifacts to sanitized performance data.

## Result review checklist

- [ ] Achieved VUs/arrival rate and iteration count match the intended profile.
- [ ] Validity checks pass independently of HTTP status and threshold evaluation.
- [ ] p50/p90/p95/p99, throughput, errors, and dropped iterations are inspected over time.
- [ ] Client CPU, memory, network, DNS, and connection reuse are below distorting bottlenecks.
- [ ] Service CPU, memory, GC, queues, pools, database locks, dependencies, and scaling events are correlated.
- [ ] Baseline and candidate use equivalent data volume, warm-up, traffic, and environment topology.
- [ ] Repeated-run variance is visible; one run is not presented as a stable regression conclusion.
- [ ] Threshold failures, script exceptions, blocked setup, safety aborts, skipped profiles, and unrun profiles remain distinct.
- [ ] Owned records and synthetic accounts are removed or listed as residual cleanup work.
