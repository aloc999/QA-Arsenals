---
name: performance-testing
description: Designs measurable load, stress, and endurance checks with realistic workloads, resource telemetry, thresholds, and isolated data. Use when asked for performance testing, k6 scripts, load or soak tests, latency baselines, scalability checks, or performance regressions.
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: automation
---

# Performance Testing

## When to Use

- Activate for latency, throughput, saturation, capacity, endurance, or scalability questions.
- Use to baseline a critical API or page and compare a controlled change against that baseline.
- Use for smoke, average-load, peak-load, stress, breakpoint, and soak profiles with distinct goals.
- Use to validate service-level objectives under explicit workload and environment assumptions.
- Prefer correctness and integration verification before interpreting performance results.

## Inputs

- Performance question, target SLO, user/API workload, think time, and expected traffic shape.
- Existing load tool/version, scripts, CI runners, monitoring, and result conventions.
- Isolated environment capacity, deployment revision, dependency scaling, and approved load window.
- Synthetic accounts/data, token strategy, setup/teardown APIs, and data-volume profile.
- Client CPU/network limits, regional topology, warm-up needs, and relevant resource dashboards.

## Workflow

1. Inspect current scripts and telemetry; match the installed load tool and existing execution model.
2. Convert the question into measurable throughput, latency, error, saturation, and duration criteria.
3. Model transaction mix, arrival rate or concurrency, think time, payload size, and data cardinality from evidence.
4. Run a correctness smoke at minimal load and validate setup, response semantics, and cleanup before measurement.
5. Use unique synthetic data and scoped credentials; track setup and teardown traffic separately from measured scenarios.
6. Start with a controlled baseline, then increase load in planned stages while preserving the same workload definition.
7. Collect client metrics alongside service CPU, memory, queues, database, network, autoscaling, and dependency health.
8. Use checks for correctness and thresholds for performance; attach tags that preserve endpoint and scenario dimensions.
9. Compare runs with equivalent revision, environment, warm-up, and traffic; investigate coordinated client saturation.
10. Stop at approved safety limits, clean owned data, and archive raw results and configuration for reproducibility.

## Output

- Authored load scenarios, data setup/teardown, and explicit pass/fail thresholds.
- A workload model plus environment/revision topology and known measurement limitations.
- Raw tool output, summaries, dashboard references, saturation evidence, and cleanup status.
- A ledger distinguishing proposed, authored, executed, passed, failed, skipped, blocked, and unrun profiles.
- A comparison explaining regressions or capacity limits without extrapolating beyond measured conditions.

## Verification

- Confirm response checks reject invalid successes and exclude setup/teardown from measured latency.
- Verify load generator CPU, memory, network, and connection pools stayed below distorting saturation.
- Inspect percentile, throughput, error rate, and resource curves together across the full time window.
- Repeat a representative profile to assess variance before declaring a regression or improvement.
- Report threshold failure separately from script error, environment block, aborted run, or incomplete profile.

## References

- [k6 workload example, load profiles, metrics, and result-review checklist](references/guide.md)
- Match script APIs and CLI options to the installed load tool and local documentation.

## Related Skills

- `api-testing`
- `observability-testing`
- `test-environments`
- `test-data-management`
- `synthetic-monitoring`
- `chaos-testing`

## Anti-Patterns

- DO NOT run load against shared or production systems without explicit authorization and safety limits.
- MUST NOT treat HTTP 200 alone as a valid transaction when the body or business result is wrong.
- NEVER infer production capacity from an undersized generator or an unobserved dependency.
- DO NOT average away percentile regressions or combine warmup, setup, and measured traffic.
- MUST NOT report an unexecuted profile or an aborted run as meeting its threshold.
