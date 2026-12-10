---
name: test-reliability
description: Diagnoses and stabilizes flaky, slow, order-dependent, and environment-sensitive tests when users say "fix this flaky test", "stabilize the suite", or "investigate intermittent CI failures".
license: MIT
metadata:
  author: aloc999
  version: "1.0.0"
  category: ai-qa
---
# Test Reliability

Convert intermittent failures into reproducible evidence, isolate their source, and make focused changes that preserve the test's ability to detect defects.

## When to Use

- A test alternates between passing and failing without a relevant code change.
- CI retries hide different outcomes across attempts.
- Tests fail only under parallelism, particular ordering, timezones, or workers.
- A suite contains arbitrary sleeps, stale selectors, shared data, or leaked state.
- Quarantined tests need ownership, expiry, and a path back to the gate.
- A reliability fix needs before-and-after repeat-run evidence.

## Inputs

- Test source, runner configuration, hooks, retries, sharding, and recent related changes.
- Failure artifacts from multiple attempts, including traces, screenshots, logs, and timings.
- Passing and failing build, runtime, worker, seed, order, and environment details.
- Recent product and infrastructure changes relevant to the failure window.
- Existing flake records, ownership rules, and merge-gate policy.
- A safe repeat-run command and available compute or service budget.

## Workflow

1. **Define the signature.** Record test ID, assertion or error, failing boundary, first seen build, and attempt correlation IDs. Separate different signatures before calculating flake rates.
2. **Preserve baseline evidence.** Collect failing and passing attempts on the same revision where possible. Keep retry attempts linked so a final green result does not erase earlier failures.
3. **Inspect repository behavior.** Read existing stabilization helpers, retry policy, test isolation conventions, and CI resource limits. Apply the project's established patterns before adding utilities.
4. **Reproduce with controlled variables.** Rerun a narrow test with explicit seed, worker count, order, timezone, and environment. Change one dimension at a time and capture counts.
5. **Classify by evidence.** Evaluate product race, incorrect assertion, synchronization, shared state, data collision, clock dependence, network dependency, resource pressure, and infrastructure failure. Keep cause unknown when comparisons are inconclusive.
6. **Select the smallest fix.** Synchronize on observable conditions, isolate owned data, freeze clocks at the appropriate boundary, repair setup, or adjust a locator to user-visible semantics. Preserve the original behavioral oracle.
7. **Handle quarantine deliberately.** When immediate gating relief is necessary, record signature, impact, owner, reason, issue, start, expiry, and required signal for restoration. Keep the defect visible in reliability reporting.
8. **Validate against a control.** Run the changed test and a relevant neighboring suite with comparable settings. For a product-race hypothesis, include a diagnostic build or focused reproduction that can distinguish product behavior from test behavior.
9. **Measure improvement.** Compare equivalent repeated runs before and after the change, including failures per attempt and distinct signatures. Treat zero failures in a small sample as limited evidence, not proof of elimination.
10. **Report operational next steps.** Document remaining low-frequency risk, quarantine status, monitoring query, and when to escalate a recurrence.

## Output

- Flake signature and classification supported by pass/fail comparisons.
- Minimal reliability diff with the behavioral assertion preserved.
- Repeat-run table showing configuration, attempts, failures, and artifacts.
- Quarantine or restoration record where applicable, with owner and expiry.
- Evidence ledger separating proposed, authored, unrun, executed, passed, failed, skipped, and blocked checks with reasons.

## Verification

- Failures from all retry attempts remain visible in the analysis.
- Before-and-after runs use comparable revision, worker, seed, and environment settings.
- The fix addresses synchronization or state rather than merely increasing timeouts.
- Behavioral assertions and defect-detection intent remain intact.
- Shared resources are uniquely owned and cleaned up by their creating test.
- Parallel and repeated-order behavior has an observed result or an explicit unrun label.
- Quarantine has an owner, expiry, linked issue, and restoration criteria.
- Small-sample improvements are described with sample size and residual uncertainty.
- Blocked diagnostics and skipped platforms retain explicit reasons.

## References

- [Guide: flake ledger, diagnostic matrix, and stabilization examples](references/guide.md)

## Related Skills

- `test-code-review`
- `ci-cd-testing`
- `test-environments`
- `test-data-management`
- `playwright-automation`
- `quality-metrics`
- `test-suite-curation`

## Anti-Patterns

- DO NOT add retries or longer sleeps as the default stabilization strategy.
- DO NOT call a test stable after one passing run.
- DO NOT combine unrelated failure signatures into one flake rate.
- DO NOT remove or weaken the assertion that exposed the intermittent behavior.
- NEVER quarantine a test without an owner, expiry, and linked issue.
- MUST NOT report a final retry pass as proof that earlier failures did not occur.
- DO NOT modify product behavior solely to accommodate an incorrect test expectation.
